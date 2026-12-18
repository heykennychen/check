"""Data classes for items and the warehouses that store them."""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Dict, Iterator, List, Optional


class InventoryError(Exception):
    """Base class for inventory problems."""


class OutOfStock(InventoryError):
    """Raised when a warehouse cannot supply the requested quantity."""


class UnknownItem(InventoryError):
    """Raised when a SKU has never been registered in a warehouse."""


@dataclass(frozen=True)
class Item:
    """A product that can be stored and sold."""

    sku: str
    name: str
    unit_price: Decimal
    category: str = "general"
    weight_grams: int = 0
    tags: tuple = ()

    def __post_init__(self) -> None:
        if not self.sku:
            raise ValueError("sku must not be empty")
        if self.unit_price < 0:
            raise ValueError("unit_price must not be negative")
        if self.weight_grams < 0:
            raise ValueError("weight_grams must not be negative")

    def has_tag(self, tag: str) -> bool:
        """Return True if the item carries the tag, ignoring case."""
        wanted = tag.lower()
        return any(existing.lower() == wanted for existing in self.tags)

    def is_heavy(self, limit_grams: int = 10_000) -> bool:
        """Return True if one unit weighs more than the limit."""
        return self.weight_grams > limit_grams


@dataclass
class StockLine:
    """Quantity of one item, split into free and reserved units."""

    item: Item
    on_hand: int = 0
    reserved: int = 0
    reorder_level: int = 0

    @property
    def available(self) -> int:
        """Units that are on hand and not reserved."""
        return self.on_hand - self.reserved

    @property
    def needs_reorder(self) -> bool:
        """True when available stock is at or below the reorder level."""
        return self.available <= self.reorder_level

    def value(self) -> Decimal:
        """Total value of all units on hand at list price."""
        return self.item.unit_price * self.on_hand


@dataclass
class Warehouse:
    """A named location holding stock lines keyed by SKU."""

    name: str
    capacity: Optional[int] = None
    lines: Dict[str, StockLine] = field(default_factory=dict)

    def __iter__(self) -> Iterator[StockLine]:
        return iter(sorted(self.lines.values(), key=lambda line: line.item.sku))

    def total_units(self) -> int:
        """Count every unit on hand, reserved or not."""
        return sum(line.on_hand for line in self.lines.values())

    def total_value(self) -> Decimal:
        """Value of everything on hand at list price."""
        return sum((line.value() for line in self.lines.values()), Decimal("0"))

    def register(self, item: Item, reorder_level: int = 0) -> StockLine:
        """Add an item with no stock, or return its existing line."""
        line = self.lines.get(item.sku)
        if line is None:
            line = StockLine(item=item, reorder_level=reorder_level)
            self.lines[item.sku] = line
        return line

    def line_for(self, sku: str) -> StockLine:
        """Return the stock line for a SKU or raise UnknownItem."""
        try:
            return self.lines[sku]
        except KeyError:
            raise UnknownItem(f"{sku} is not registered in {self.name}") from None

    def receive(self, item: Item, quantity: int) -> int:
        """Add units to stock and return the new quantity on hand."""
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if self.capacity is not None:
            if self.total_units() + quantity > self.capacity:
                raise InventoryError(f"{self.name} would exceed its capacity")
        line = self.register(item)
        line.on_hand += quantity
        return line.on_hand

    def reserve(self, sku: str, quantity: int) -> None:
        """Hold units for an order without removing them from stock."""
        line = self.line_for(sku)
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        if line.available < quantity:
            raise OutOfStock(f"only {line.available} of {sku} available")
        line.reserved += quantity

    def release(self, sku: str, quantity: int) -> None:
        """Cancel part or all of a reservation."""
        line = self.line_for(sku)
        if not 0 < quantity <= line.reserved:
            raise ValueError("cannot release more than is reserved")
        line.reserved -= quantity

    def ship(self, sku: str, quantity: int) -> int:
        """Remove reserved units from stock and return what is left."""
        line = self.line_for(sku)
        if not 0 < quantity <= line.reserved:
            raise OutOfStock(f"{quantity} of {sku} must be reserved before shipping")
        line.reserved -= quantity
        line.on_hand -= quantity
        return line.on_hand

    def reorder_list(self) -> List[Item]:
        """Items whose available stock has reached the reorder level."""
        return [line.item for line in self if line.needs_reorder]
