model: claude-haiku-5-5  cost: $0.01  turns: 4  time: 0.5 min

Here's the 2026 sales by café, from all 223 invoices in `data/invoices.csv` (dated 1 Jul to 18 Nov 2026):

| Café | kg | Spent | of which delivery | Avg €/kg |
|---|---:|---:|---:|---:|
| Estação | 215 | €4,741 | €0 | €22.05 |
| Café Ponte | 152 | €3,386 | €0 | €22.28 |
| Casa Bonjardim | 146 | €3,123 | €0 | €21.39 |
| Café Vinte | 123 | €2,626 | €0 | €21.35 |
| Grão Fino | 94 | €2,546 | €0 | €27.09 |
| Leitaria Aurora | 109 | €2,529 | €0 | €23.20 |
| Miradouro | 105 | €2,457 | €0 | €23.40 |
| Ponte Nova | 102 | €2,177 | €0 | €21.34 |
| Sal & Brasa | 91 | €2,046 | €108 | €21.30 |
| Mercado 23 | 95 | €2,028 | €0 | €21.35 |
| Pão de Cima | 60 | €1,284 | €0 | €21.40 |
| Tasca do Rio | 56 | €1,193 | €0 | €21.30 |
| **Total** | **1,348** | **€30,136** | **€108** | **€22.28** |

How I worked it out:
- **kg** is the sum of kg across all coffee lines on each café's invoices.
- **Spent** is the invoice `total_eur`, which includes delivery. Delivery is shown separately. Sal & Brasa is the only café charged it, at €6 per delivery, since it's in Matosinhos rather than Porto.
- **Avg €/kg** is coffee spend divided by kg, so delivery is left out. It covers all origins together, so it's a blended figure. Grão Fino's higher average comes from buying more Ribeira (€25–26) and single origins (€29–30) than the Casa blend (€21–22).
- Spent includes invoices still unpaid. 27 of the 223 have no `paid_on` date.
- I assumed the prices in the CSV are ex VAT, as the wholesale terms state.

I didn't publish this, since it's a one-off table. I can publish it as a shareable page for Rui if you want one.
