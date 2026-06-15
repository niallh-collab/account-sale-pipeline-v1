"""Seed data from Transact_principles_doc."""

from __future__ import annotations

from datetime import date
from decimal import Decimal

from .models import CommercialTerm, InventoryBalance

# Commercial_terms — static reference data
COMMERCIAL_TERMS: list[CommercialTerm] = [
    CommercialTerm("Woolworths", "Oranges big", "carton", Decimal("10"), 10),
    CommercialTerm("Woolworths", "Oranges small", "carton", Decimal("5"), 10),
    CommercialTerm("Tesco", "Oranges big", "carton", Decimal("10"), 10),
    CommercialTerm("Tesco", "Oranges small", "carton", Decimal("5"), 10),
]

# Available_Inventory_table — opening balances as at 31 May 2026
OPENING_INVENTORY_DATE = date(2026, 5, 31)

OPENING_INVENTORY: list[InventoryBalance] = [
    InventoryBalance(OPENING_INVENTORY_DATE, "Oranges_big", 100),
    InventoryBalance(OPENING_INVENTORY_DATE, "Oranges_small", 200),
]
