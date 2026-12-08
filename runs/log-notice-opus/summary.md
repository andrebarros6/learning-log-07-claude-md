model: claude-opus-5-5  cost: $0.51  turns: 16  time: 1.3 min

I've added `python -m lume price-notice`. It prints one notice per café for Inês to hand over with their next delivery. All 34 tests pass, including 6 new ones, and I ran the command on the real books.

Café Ponte's notice, for example:

```
Café Ponte
For João Sá

Dear João,

From 1 February 2027, Casa will be €23.00 a kg, up from €22.00.

Your usual weekly 6 kg of Casa will be €138.00 instead of €132.00. Prices are ex VAT.

Inês
Torrefação Lume
```

**Decisions you may want to change:**
- **"Usual weekly order":** the amount of Casa a café orders most often in its last 8 Casa orders. If two amounts tie, the one ordered more recently wins. Looking only at recent orders keeps it current. For example, Leitaria Aurora's recent orders swing between 2 and 4 kg, and its notice says 4 kg.
- **Grão Fino gets no notice** because they never order Casa. The command ends with a line saying so, so the gap is clear to Inês.
- **Sal & Brasa gets a notice**, since they do buy Casa even though they're a restaurant.
- **Notices go to the café name and contact.** Mercado 23 Lda is only for invoices.
- **The cost covers Casa only.** It doesn't include delivery charges, because the €30 free-delivery limit depends on the whole order.
- **Late-notice warning:** the terms promise four weeks' notice of a Casa price change, so 4 January is the last day these can go out. If the command is run after that, it warns that the notices are late. They still print.

The notices are signed Inês / Torrefação Lume, as the house rules require. The old price, new price, start date and the 28-day notice period are named constants in `lume/invoicing.py`, next to the other terms. The notice code is in the new `lume/notices.py`, and I added the command to the README.

Nothing is committed yet.
