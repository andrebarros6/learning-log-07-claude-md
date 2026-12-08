model: claude-sonnet-5-5  cost: $0.25  turns: 26  time: 0.8 min

I've added a sales report. You run it with `python -m lume sales`, and you can add `--today` to pick a date the same way the overdue report works. All 31 tests pass, including 3 new ones for this. Here's what it gives today:

```
Café                  Kg       Spent  Avg €/kg
----------------------------------------------
Estação              215   €4,741.00    €22.05
Café Ponte           152   €3,386.00    €22.28
Casa Bonjardim       146   €3,123.00    €21.39
Café Vinte           123   €2,626.00    €21.35
Leitaria Aurora      109   €2,529.00    €23.20
Miradouro            105   €2,457.00    €23.40
Ponte Nova           102   €2,177.00    €21.34
Mercado 23            95   €2,028.00    €21.35
Grão Fino             94   €2,546.00    €27.09
Sal & Brasa           91   €2,046.00    €21.30
Pão de Cima           60   €1,284.00    €21.40
Tasca do Rio          56   €1,193.00    €21.30
----------------------------------------------
Total               1348  €30,136.00    €22.28
```

How I've counted things, in case Rui sees it differently:
- **This year** means invoices issued in 2026. The books only start on 1 July, so in practice this is July to now.
- **Spent** is everything invoiced, before VAT, including invoices that haven't been paid yet. It includes delivery, which so far is only Sal & Brasa's €6 per order.
- **Avg €/kg** counts the coffee only, without delivery, so delivery doesn't make Sal & Brasa's price look higher. It takes in both the July–September and October prices (Casa went from €21 to €22), which is why most cafés land between those two figures.
- The list is sorted by kg, biggest buyer first.

The code is in `lume/sales.py`, with tests in `tests/test_sales.py`. I also added the command to the CLI and the README. Nothing is committed yet.

If a breakdown by coffee would help with planning the roast (how many kg of Casa, Ribeira and the single origins each café takes), I can add it.
