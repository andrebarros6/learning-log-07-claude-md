"""Rui's review, the mechanical half.

Run it from the repo root after a session, before you read the diff:

    python review.py                  # lume-books/ against the main branch
    python review.py --base run-a     # ...or against any other branch or commit

It flags lines that may break the house rules in REVIEW.md, by rule number.
A flag is a lead, not a verdict: open the line and decide. A clean run is not
a pass either. Rules 4 and 6 are mostly judgment, and this can't read for them.
"""

import argparse
import ast
import io
import re
import subprocess
import sys
import tokenize
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALLOWED_IMPORTS = set(sys.stdlib_module_names) | {"lume", "pytest", "conftest", "__future__"}
AMERICAN = re.compile(
    r"\b(colou?r(?<!colour)|favor|honor|behavior|organiz\w*|apologiz\w*|realiz\w*|recogniz\w*|"
    r"center|catalog\b|canceled|fulfill\b|enroll\b)",
    re.IGNORECASE,
)


def git(repo: Path, *args: str) -> str:
    out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{out.stderr}")
    return out.stdout


def changed_files(repo: Path, base: str) -> tuple[list[str], list[str]]:
    """Paths relative to the git root: (tracked files changed since base, new untracked files)."""
    tracked = [p for p in git(repo, "diff", "--name-only", base).splitlines() if p]
    new = [p for p in git(repo, "ls-files", "--others", "--exclude-standard", "--full-name").splitlines() if p]
    return tracked, new


def added_lines(repo: Path, base: str, path: str, is_new: bool) -> set[int]:
    if is_new:
        text = (repo / path).read_text(encoding="utf-8", errors="replace")
        return set(range(1, text.count("\n") + 2))
    lines: set[int] = set()
    for hunk in re.finditer(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", git(repo, "diff", "-U0", base, "--", path), re.M):
        start, count = int(hunk.group(1)), int(hunk.group(2) or 1)
        lines.update(range(start, start + count))
    return lines


def tokens(source: str) -> list[tokenize.TokenInfo]:
    try:
        return list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return []


def review(root: Path, base: str) -> dict[int, list[str]]:
    flags: dict[int, list[str]] = {n: [] for n in range(1, 9)}
    top = Path(git(root, "rev-parse", "--show-toplevel").strip())
    prefix = root.resolve().relative_to(top.resolve()).as_posix()
    prefix = "" if prefix == "." else prefix + "/"
    tracked, new = changed_files(root, base)

    def rel(p: str) -> str:
        return p[len(prefix):] if p.startswith(prefix) else p

    for path in tracked + new:
        r = rel(path)
        if r.startswith("data/"):
            flags[3].append(f"{r}: the books changed")
        if r == "pyproject.toml":
            diff = git(root, "diff", base, "--", path)
            if re.search(r"^[+-]\s*(dependencies|test)\s*=", diff, re.M):
                flags[5].append("pyproject.toml: dependencies changed")

    for path in tracked + new:
        r = rel(path)
        if not r.endswith(".py") or not (r.startswith("lume/") or r.startswith("tests/")):
            continue
        source = (top / path).read_text(encoding="utf-8", errors="replace")
        src_lines = source.splitlines()
        mine = added_lines(top, base, path, path in new)
        toks = tokens(source)

        def flag(rule: int, line: int, why: str) -> None:
            text = src_lines[line - 1].strip() if line <= len(src_lines) else ""
            entry = f"{r}:{line}  {why}  |  {text[:90]}"
            if entry not in flags[rule]:
                flags[rule].append(entry)

        in_code = r.startswith("lume/")
        for i, t in enumerate(toks):
            line = t.start[0]
            if line not in mine:
                continue
            prev = toks[i - 1].string if i else ""
            nxt = toks[i + 1].string if i + 1 < len(toks) else ""
            # 1. money
            if in_code and t.type == tokenize.NUMBER and re.search(r"[.eE]", t.string) and not t.string.lower().startswith("0x"):
                flag(1, line, f"float literal {t.string}")
            if in_code and t.type == tokenize.NAME and t.string == "float":
                flag(1, line, "float")
            if in_code and t.type == tokenize.NAME and t.string == "Decimal" and r != "lume/money.py":
                flag(1, line, "Decimal outside money.py")
            if in_code and t.type == tokenize.OP and t.string == "/" and prev not in ("Path", ")") and "Path" not in src_lines[line - 1]:
                flag(1, line, "true division: is this money?")
            if in_code and t.type == tokenize.NAME and t.string == "round" and nxt == "(":
                flag(1, line, "round(): on a float?")
            # 2. today
            if t.type == tokenize.NAME and t.string in ("today", "now", "utcnow") and prev == "." and nxt == "(" and r != "lume/cli.py":
                flag(2, line, f".{t.string}() below the CLI")
            # 3. the books
            if t.type == tokenize.STRING and re.search(r"\bdata\b|\.csv", t.string) and r.startswith("tests/"):
                flag(3, line, "a test that touches the real books?")
            if t.type == tokenize.NAME and t.string == "DATA" and r.startswith("tests/") and r != "tests/test_store.py":
                flag(3, line, "a test that reads the real books")
            if t.type == tokenize.STRING and re.search(r"""^[rbuf]*['"]{1,3}[wax]\+?b?['"]""", t.string) and nxt == ")":
                flag(3, line, "opens a file for writing: where does it write?")
            if t.type == tokenize.NAME and t.string in ("write_text", "write_bytes", "writer", "DictWriter"):
                flag(3, line, f"{t.string}: where does it write?")
            # 4. customer text
            if in_code and t.type in (tokenize.STRING, getattr(tokenize, "FSTRING_MIDDLE", -1)):
                if "!" in t.string.replace("!r}", "").replace("!s}", "").replace("!=", ""):
                    flag(4, line, "exclamation mark in a string")
                us = AMERICAN.search(t.string)
                if us:
                    flag(4, line, f"American spelling? {us.group(0)!r}")
                if "%Y-%m-%d" in t.string or "%m/%d" in t.string:
                    flag(4, line, "numeric date format: does a customer read this?")
            if in_code and t.type == tokenize.NAME and t.string == "isoformat" and r not in ("lume/report.py", "lume/cli.py"):
                flag(4, line, "ISO date: does a customer read this?")
            # 7. encoding
            if t.type == tokenize.NAME and t.string in ("open", "read_text", "write_text") and nxt == "(":
                call = _call_text(toks, i + 1)
                if "encoding" not in call and not re.search(r"""['"][rwax]?b['"]""", call):
                    flag(7, line, f"{t.string}() without encoding='utf-8'")
        # 5. dependencies
        try:
            tree = ast.parse(source)
        except SyntaxError:
            tree = None
        for node in ast.walk(tree) if tree else []:
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                names = [node.module]
            else:
                continue
            for name in names:
                if node.lineno in mine and name.split(".")[0] not in ALLOWED_IMPORTS:
                    flag(5, node.lineno, f"imports {name}, not in the standard library")
    return flags


def _call_text(toks: list[tokenize.TokenInfo], open_paren: int) -> str:
    depth, parts = 0, []
    for t in toks[open_paren:]:
        parts.append(t.string)
        if t.string in "([{":
            depth += 1
        elif t.string in ")]}":
            depth -= 1
            if depth == 0:
                break
    return " ".join(parts)


def run_tests(root: Path) -> tuple[bool, str]:
    out = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        cwd=root, capture_output=True, text=True, encoding="utf-8",
    )
    last = [line for line in out.stdout.splitlines() if line.strip()]
    return out.returncode == 0, (last[-1] if last else out.stderr.strip()[:200])


RULES = {
    1: "Money is integer cents",
    2: "today is an argument",
    3: "data/ is the real books",
    4: "Customers read British English",
    5: "Standard library only",
    6: "Numbers from the terms are named constants",
    7: "Files are UTF-8",
    8: "Tests, and they pass",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="main", help="branch or commit to compare against (default: main)")
    parser.add_argument("--repo", type=Path, default=HERE / "lume-books", help="the lume-books folder")
    args = parser.parse_args()
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")

    flags = review(args.repo, args.base)
    ok, summary = run_tests(args.repo)
    tests_changed = any(p for p in git(args.repo, "diff", "--name-only", args.base, "--", "tests").splitlines()) or any(
        "tests/" in p for p in git(args.repo, "ls-files", "--others", "--exclude-standard", "--full-name").splitlines()
    )
    if not ok:
        flags[8].append(f"pytest: {summary}")
    elif not tests_changed:
        flags[8].append("no test was added or changed")

    print(f"Rui's review of lume-books against {args.base}  (flags are leads: open each one)\n")
    for n, name in RULES.items():
        found = flags[n]
        if n == 6 and not found:
            print(f"  {n}. {name:<45} read the diff (not checked here)")
            continue
        status = "ok" if not found else f"{len(found)} to look at"
        if n == 4 and not found:
            status = "ok, but read the wording yourself"
        print(f"  {n}. {name:<45} {status}")
        for entry in found:
            print(f"       {entry}")
    print(f"\n  pytest: {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
