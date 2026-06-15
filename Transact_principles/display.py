"""Pretty-print tables from Transact_principles_doc."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

from .engine import TransactBooks
from .models import CommercialTerm, InventoryBalance, LedgerEntry, SalesLedgerEntry


def _fmt_date(d: date) -> str:
    return d.strftime("%d/%m/%Y")


def _fmt_money(value: Decimal) -> str:
    if value == value.to_integral_value():
        return str(int(value))
    return str(value)


def print_table(title: str, headers: list[str], rows: list[list[str]]) -> None:
    widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    def line(cells: list[str]) -> str:
        return " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(cells))

    print(f"\n{title}")
    print(line(headers))
    print("-+-".join("-" * w for w in widths))
    for row in rows:
        print(line(row))


def show_commercial_terms(terms: list[CommercialTerm]) -> None:
    print_table(
        "Commercial_terms (static data)",
        ["Buyer", "Stock", "unit", "price", "Payment terms (days)"],
        [
            [
                t.buyer,
                t.stock,
                t.unit,
                _fmt_money(t.price),
                str(t.payment_terms_days),
            ]
            for t in terms
        ],
    )


def show_inventory(rows: list[InventoryBalance]) -> None:
    print_table(
        "Available_Inventory_table",
        ["Date", "Stock", "Cartons (Closing balance)"],
        [
            [_fmt_date(r.as_at_date), r.stock, str(r.cartons_closing_balance)]
            for r in rows
        ],
    )


def show_sales_ledger(entries: list[SalesLedgerEntry]) -> None:
    if not entries:
        return
    print_table(
        "Sales_Ledger",
        [
            "Date",
            "Buyer",
            "stock",
            "unit",
            "price",
            "Payment terms (days)",
            "Quantity",
            "Value",
        ],
        [
            [
                _fmt_date(e.sale_date),
                e.buyer,
                e.stock,
                e.unit,
                _fmt_money(e.price),
                str(e.payment_terms_days),
                str(e.quantity),
                _fmt_money(e.value),
            ]
            for e in entries
        ],
    )


def show_ledger(title: str, entries: list[LedgerEntry]) -> None:
    if not entries:
        return
    print_table(
        title,
        ["Date", "Narrative", "Debit Value", "Credit Value", "Balance"],
        [
            [
                _fmt_date(e.entry_date),
                e.narrative,
                _fmt_money(e.debit_value),
                _fmt_money(e.credit_value),
                _fmt_money(e.balance),
            ]
            for e in entries
        ],
    )


def show_books(books: TransactBooks, *, heading: str | None = None) -> None:
    if heading:
        print(f"\n{'=' * 60}\n{heading}\n{'=' * 60}")
    show_commercial_terms(books.commercial_terms)
    show_inventory(books.inventory)
    show_sales_ledger(books.sales_ledger)
    show_ledger("Debtors", books.debtors_ledger)
    show_ledger("Cash", books.cash_ledger)
