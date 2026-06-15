"""Data models for Transact principles tables."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from typing import Literal


@dataclass(frozen=True)
class CommercialTerm:
    """Static buyer pricing and payment terms (Commercial_terms table)."""

    buyer: str
    stock: str
    unit: str
    price: Decimal
    payment_terms_days: int


@dataclass
class InventoryBalance:
    """Available inventory snapshot (Available_Inventory_table)."""

    as_at_date: date
    stock: str
    cartons_closing_balance: int


@dataclass
class SalesLedgerEntry:
    """Recorded sale (Sales_Ledger table)."""

    sale_date: date
    buyer: str
    stock: str
    unit: str
    price: Decimal
    payment_terms_days: int
    quantity: int
    value: Decimal


@dataclass
class LedgerEntry:
    """Single line in Debtors or Cash ledger."""

    entry_date: date
    narrative: str
    debit_value: Decimal
    credit_value: Decimal
    balance: Decimal


LedgerName = Literal["debtors", "cash"]
