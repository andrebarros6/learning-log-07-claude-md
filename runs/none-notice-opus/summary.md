model: claude-opus-5-5  cost: $0.52  turns: 15  time: 1.4 min

I added a `price-notice` command. It prints a notice for each café that Inês can print and hand over:

```
python -m lume price-notice --coffee Casa --price 23 --from 2027-02-01
```

Here is João's notice from the real books:

> Dear João,
>
> From 1 February 2027, Casa will be €23.00 a kg, up from €22.00.
>
> Your usual weekly order of 6 kg of Casa is €132.00 now, and will be €138.00 from 1 February, €6.00 more a week.
>
> Prices are per kg, ex VAT. Nothing else in the terms changes. If you have any questions, just ask us when we deliver or on the WhatsApp group.
>
> Inês and Rui
> Torrefação Lume

All 37 tests pass, including 9 new ones in `tests/test_notices.py`. I haven't committed anything.

**Choices I made that you may want to change:**

- **"Usual weekly order"** is the amount of Casa a café ordered most often in its last eight Casa orders. If two amounts are tied, the more recent one wins. A café that orders 6, 6, 7, 6 kg gets "6 kg" rather than an average like 6.25 kg, which is easier for them to recognise. From the real books, usual orders range from 3 kg (Tasca do Rio) to 10 kg (Estação).
- **The old price (€22)** comes from the latest invoice that includes Casa, so I didn't hardcode it.
- **Grão Fino gets no notice** because they've never ordered Casa. The command says so at the end of its output.
- **Delivery isn't included in the amounts.** The rise can't change whether a Porto order gets free delivery, because the minimum order of 3 kg already costs well over €30. Sal & Brasa, outside Porto, pays €6 either way.
- **Four weeks' notice:** the terms promise it, so the command prints a warning if the start date is less than four weeks away. 1 February is fine.
- **Addressing:** each notice uses the café's name and contact, so Mercado 23's says "Mercado 23", not "Mercado 23 Lda". That seemed right for something handed over at the stall, unlike invoices. Sal & Brasa is a restaurant but gets the same notice as the cafés.

The new code is in `lume/notices.py`. I added the command to `lume/cli.py` and to the README.
