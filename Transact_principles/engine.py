"""Core transaction engine: sales, debtors, cash, and inventory."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import Decimal

from .models import (
    CommercialTerm,
    InventoryBalance,
    LedgerEntry,
    SalesLedgerEntry,
)
from .seed_data import COMMERCIAL_TERMS, OPENING_INVENTORY


def normalize_stock(name: str) -> str:
    """Map display names (e.g. 'Oranges big') to inventory keys (e.g. 'Oranges_big')."""
    return name.strip().replace(" ", "_")


def display_stock(key: str) -> str:
    return key.replace("_", " ")


@dataclass
class TransactBooks:
    """In-memory books matching the tables in Transact_principles_doc."""

    commercial_terms: list[CommercialTerm] = field(default_factory=lambda: list(COMMERCIAL_TERMS))
    inventory: list[InventoryBalance] = field(default_factory=lambda: list(OPENING_INVENTORY))
    sales_ledger: list[SalesLedgerEntry] = field(default_factory=list)
    debtors_ledger: list[LedgerEntry] = field(default_factory=list)
    cash_ledger: list[LedgerEntry] = field(default_factory=list)

    def find_term(self, buyer: str, stock: str) -> CommercialTerm:
        stock_display = display_stock(stock) if "_" in stock else stock
        for term in self.commercial_terms:
            if term.buyer == buyer and (
                term.stock == stock_display or normalize_stock(term.stock) == normalize_stock(stock)
            ):
                return term
        raise ValueError(f"No commercial terms for buyer={buyer!r}, stock={stock!r}")

    def inventory_balance(self, stock: str) -> int:
        key = normalize_stock(stock)
        matches = [row for row in self.inventory if row.stock == key]
        if not matches:
            raise ValueError(f"No inventory row for stock={stock!r}")
        return matches[-1].cartons_closing_balance

    def _debtors_balance(self) -> Decimal:
        if not self.debtors_ledger:
            return Decimal("0")
        return self.debtors_ledger[-1].balance

    def _cash_balance(self) -> Decimal:
        if not self.cash_ledger:
            return Decimal("0")
        return self.cash_ledger[-1].balance

    def record_sale(
        self,
        sale_date: date,
        buyer: str,
        stock: str,
        quantity: int,
    ) -> SalesLedgerEntry:
        """
        Record a credit sale on the sales ledger and debit the buyer in debtors.

        Narrative: upon transaction, credit Sales_Ledger and debit Debtors for the sale value.
        """
        if quantity <= 0:
            raise ValueError("quantity must be positive")

        term = self.find_term(buyer, stock)
        stock_key = normalize_stock(term.stock)
        available = self.inventory_balance(stock_key)
        if quantity > available:
            raise ValueError(
                f"Insufficient inventory for {stock_key}: requested {quantity}, available {available}"
            )

        value = term.price * quantity
        entry = SalesLedgerEntry(
            sale_date=sale_date,
            buyer=buyer,
            stock=display_stock(stock_key),
            unit=term.unit,
            price=term.price,
            payment_terms_days=term.payment_terms_days,
            quantity=quantity,
            value=value,
        )
        self.sales_ledger.append(entry)

        new_debtors_balance = self._debtors_balance() + value
        self.debtors_ledger.append(
            LedgerEntry(
                entry_date=sale_date,
                narrative=buyer,
                debit_value=value,
                credit_value=Decimal("0"),
                balance=new_debtors_balance,
            )
        )

        new_balance = available - quantity
        self.inventory.append(
            InventoryBalance(
                as_at_date=sale_date,
                stock=stock_key,
                cartons_closing_balance=new_balance,
            )
        )
        return entry

    def due_date_for_sale(self, sale: SalesLedgerEntry) -> date:
        return sale.sale_date + timedelta(days=sale.payment_terms_days)

    def receive_cash(
        self,
        receipt_date: date,
        buyer: str,
        amount: Decimal,
    ) -> None:
        """
        Record cash received from a buyer and clear the debtors balance.

        Narrative: debit Cash and credit Debtors when payment is received.
        """
        if amount <= 0:
            raise ValueError("amount must be positive")

        opening = self._debtors_balance()
        if opening < amount:
            raise ValueError(
                f"Cannot receive {amount}: debtors balance is only {opening}"
            )

        self.debtors_ledger.append(
            LedgerEntry(
                entry_date=receipt_date,
                narrative="Opening",
                debit_value=opening,
                credit_value=Decimal("0"),
                balance=opening,
            )
        )
        new_debtors_balance = opening - amount
        self.debtors_ledger.append(
            LedgerEntry(
                entry_date=receipt_date,
                narrative="Cash Receipt",
                debit_value=Decimal("0"),
                credit_value=amount,
                balance=new_debtors_balance,
            )
        )
        self.debtors_ledger.append(
            LedgerEntry(
                entry_date=receipt_date,
                narrative="Closing",
                debit_value=Decimal("0"),
                credit_value=Decimal("0"),
                balance=new_debtors_balance,
            )
        )

        new_cash_balance = self._cash_balance() + amount
        self.cash_ledger.append(
            LedgerEntry(
                entry_date=receipt_date,
                narrative=buyer,
                debit_value=amount,
                credit_value=Decimal("0"),
                balance=new_cash_balance,
            )
        )

    def total_sales(self) -> Decimal:
        return sum((row.value for row in self.sales_ledger), Decimal("0"))

    def total_cash_received(self) -> Decimal:
        return sum((row.debit_value for row in self.cash_ledger), Decimal("0"))
