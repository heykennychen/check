"""Discount rules and rounding helpers for order pricing."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_EVEN, ROUND_HALF_UP, ROUND_UP, Decimal
from typing import Iterable, List, Sequence, Tuple

from .models import Item

CENT = Decimal("0.01")
NICKEL = Decimal("0.05")
HUNDRED = Decimal("100")

OrderLine = Tuple[Item, int]


def round_money(amount: Decimal) -> Decimal:
    """Round to whole cents, with halves going up."""
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def round_bankers(amount: Decimal) -> Decimal:
    """Round to whole cents, with halves going to the even cent."""
    return amount.quantize(CENT, rounding=ROUND_HALF_EVEN)


def round_cash(amount: Decimal) -> Decimal:
    """Round to the nearest five cents for cash payments."""
    steps = (amount / NICKEL).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    return (steps * NICKEL).quantize(CENT)


def round_up_to(amount: Decimal, step: Decimal) -> Decimal:
    """Round up to the next multiple of a positive step."""
    if step <= 0:
        raise ValueError("step must be positive")
    return (amount / step).quantize(Decimal("1"), rounding=ROUND_UP) * step


def line_total(line: OrderLine) -> Decimal:
    """List price of one order line."""
    item, quantity = line
    return item.unit_price * quantity


def subtotal(lines: Iterable[OrderLine]) -> Decimal:
    """List price of a whole order."""
    return sum((line_total(line) for line in lines), Decimal("0"))


class DiscountRule:
    """Base class. A rule returns the amount to take off an order."""

    label = "no discount"

    def amount(self, lines: Sequence[OrderLine]) -> Decimal:
        return Decimal("0")


@dataclass(frozen=True)
class PercentOff(DiscountRule):
    """Take a percentage off the whole order."""

    percent: Decimal
    label: str = "percent off"

    def __post_init__(self) -> None:
        if not 0 <= self.percent <= HUNDRED:
            raise ValueError("percent must be between 0 and 100")

    def amount(self, lines: Sequence[OrderLine]) -> Decimal:
        return subtotal(lines) * self.percent / HUNDRED


@dataclass(frozen=True)
class BulkDiscount(DiscountRule):
    """Take a percentage off lines that reach a minimum quantity."""

    minimum: int
    percent: Decimal
    label: str = "bulk"

    def amount(self, lines: Sequence[OrderLine]) -> Decimal:
        eligible = [line for line in lines if line[1] >= self.minimum]
        return subtotal(eligible) * self.percent / HUNDRED


@dataclass(frozen=True)
class CategoryDiscount(DiscountRule):
    """Take a percentage off every item in one category."""

    category: str
    percent: Decimal
    label: str = "category"

    def amount(self, lines: Sequence[OrderLine]) -> Decimal:
        eligible = [line for line in lines if line[0].category == self.category]
        return subtotal(eligible) * self.percent / HUNDRED


@dataclass(frozen=True)
class SpendAndSave(DiscountRule):
    """Take a fixed amount off once the order reaches a threshold."""

    threshold: Decimal
    saving: Decimal
    label: str = "spend and save"

    def amount(self, lines: Sequence[OrderLine]) -> Decimal:
        return self.saving if subtotal(lines) >= self.threshold else Decimal("0")


@dataclass(frozen=True)
class Quote:
    """A priced order, with the discounts that were applied."""

    list_price: Decimal
    discounts: Tuple[Tuple[str, Decimal], ...]
    total: Decimal

    @property
    def saved(self) -> Decimal:
        return self.list_price - self.total


def best_rule(lines: Sequence[OrderLine], rules: Sequence[DiscountRule]) -> DiscountRule:
    """Pick the rule that saves the most. Ties go to the earlier rule."""
    if not rules:
        return DiscountRule()
    return max(rules, key=lambda rule: rule.amount(lines))


def price_order(
    lines: Sequence[OrderLine], rules: Sequence[DiscountRule], stack: bool = False
) -> Quote:
    """Price an order with the best single rule, or with all rules stacked."""
    list_price = subtotal(lines)
    chosen: List[DiscountRule] = list(rules) if stack else [best_rule(lines, rules)]
    remaining = list_price
    applied: List[Tuple[str, Decimal]] = []
    for rule in chosen:
        saving = min(remaining, round_money(rule.amount(lines)))
        if saving > 0:
            applied.append((rule.label, saving))
            remaining -= saving
    return Quote(round_money(list_price), tuple(applied), round_money(remaining))
