"""
Worked example from Transact_principles_doc narrative.

A citrus seller holds two stock lines in Available_Inventory_table. On 01 June 2026
Woolworths buys 10 cartons of Oranges big. Commercial terms fix price at 10 per
carton with 10-day payment. The sale credits Sales_Ledger for 100 and debits
Debtors for 100. On 10 June 2026 cash is received: Cash is debited 100 and
Debtors credited 100, leaving Sales credited 100 and Cash debited 100.
"""

from __future__ import annotations

from datetime import date

from .display import show_books
from .engine import TransactBooks


def run_woolworths_scenario() -> TransactBooks:
    books = TransactBooks()

    print(
        "\nNarrative\n"
        "-------\n"
        "In this scenario we have a seller of citrus with two items in stock listed "
        "in the Available_inventory_table, which contains the stock and the number of "
        "units available for sale.\n"
        "\n"
        "On 01 June a transaction takes place where Woolworths buy 10 units of "
        "Oranges_big from the seller.\n"
        "Based on the commercial terms table, this will be settled in 10 days time "
        "in cash.\n"
        "As such the sales ledger is updated upon transaction and simultaneously the "
        "debtors ledger is updated. Credit Sales_Ledger 100, Debit Debtors 100.\n"
        "\n"
        "In 10 days time on 10 June 2026, cash is received from the buyer. This is "
        "updated by updating the cash ledger and debtors – Debit Cash 100, Credit "
        "Debtors 100.\n"
        "This leaves the closing books and records with Sales and Cash – Credit Sales "
        "100, Debit Cash 100."
    )

    show_books(books, heading="Opening position (31 May 2026)")

    sale = books.record_sale(
        sale_date=date(2026, 6, 1),
        buyer="Woolworths",
        stock="Oranges_big",
        quantity=10,
    )
    show_books(
        books,
        heading=(
            f"After sale on 01/06/2026 — {sale.quantity} cartons to {sale.buyer}, "
            f"value {_money(sale.value)}, payment terms {sale.payment_terms_days} days"
        ),
    )

    books.receive_cash(
        receipt_date=date(2026, 6, 10),
        buyer="Woolworths",
        amount=sale.value,
    )
    show_books(
        books,
        heading="After cash receipt on 10/06/2026 — Debit Cash 100, Credit Debtors 100",
    )

    print(
        f"\nClosing summary: total sales {_money(books.total_sales())}, "
        f"cash received {_money(books.total_cash_received())}, "
        f"debtors balance {_money(books.debtors_ledger[-1].balance if books.debtors_ledger else 0)}"
    )
    return books


def _money(value) -> str:
    return str(int(value)) if value == int(value) else str(value)
