# Transact_principles

Python application modelling the tables and narrative in `Transact_principles_doc.docx`.

## Tables

| Table | Purpose |
|-------|---------|
| **Commercial_terms** | Static buyer pricing: stock, unit, price, payment terms (days) |
| **Available_Inventory_table** | Stock on hand (cartons closing balance) by date |
| **Sales_Ledger** | Recorded sales (quantity × price) |
| **Debtors** | Amounts owed by buyers (debit on sale, credit on receipt) |
| **Cash** | Cash received (debit on payment) |

## Narrative (doc scenario)

1. Opening inventory on 31 May 2026: 100 cartons Oranges_big, 200 Oranges_small.
2. On **01 June 2026**, Woolworths buys **10** cartons of Oranges big at **10** per carton (**100** total), payable in **10 days**.
3. **Sales_Ledger** is credited **100**; **Debtors** is debited **100**.
4. On **10 June 2026**, cash is received: **Cash** debited **100**, **Debtors** credited **100**.

## Run

From the repo root:

```bash
python3 -m Transact_principles
```

Or explicitly:

```bash
python3 -m Transact_principles.cli --scenario woolworths
```

No third-party dependencies — stdlib only.

## Layout

```
Transact_principles/
  models.py      # dataclasses for each table
  seed_data.py   # opening commercial terms and inventory from the doc
  engine.py      # TransactBooks — record_sale(), receive_cash()
  display.py     # print tables to the terminal
  scenario.py    # Woolworths worked example with narrative
  cli.py         # entry point
```

## Extending

Use `TransactBooks` directly to add more buyers, stock lines, or payment flows:

```python
from datetime import date
from Transact_principles import TransactBooks

books = TransactBooks()
sale = books.record_sale(date(2026, 6, 1), "Tesco", "Oranges small", quantity=5)
books.receive_cash(date(2026, 6, 11), "Tesco", sale.value)
```
