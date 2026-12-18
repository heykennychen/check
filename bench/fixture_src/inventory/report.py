"""Plain-text stock reports."""

from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from typing import Dict, Iterable, List, Sequence

from .models import StockLine, Warehouse

COLUMNS = ("SKU", "Name", "On hand", "Reserved", "Available", "Value")


def format_money(amount: Decimal) -> str:
    """Format an amount with thousands separators and two decimals."""
    return f"{amount:,.2f}"


def truncate(text: str, width: int) -> str:
    """Shorten text to a width, marking the cut with a tilde."""
    if len(text) <= width:
        return text
    return text[: max(width - 1, 0)] + "~"


def line_cells(line: StockLine) -> List[str]:
    """Convert one stock line to table cells."""
    return [
        line.item.sku,
        truncate(line.item.name, 24),
        str(line.on_hand),
        str(line.reserved),
        str(line.available),
        format_money(line.value()),
    ]


def column_widths(rows: Sequence[Sequence[str]]) -> List[int]:
    """Widest cell in each column."""
    return [max(len(row[index]) for row in rows) for index in range(len(rows[0]))]


def render_table(rows: Sequence[Sequence[str]]) -> str:
    """Align rows into a table. The first two columns are left-aligned."""
    widths = column_widths(rows)
    rendered = []
    for row in rows:
        cells = []
        for index, cell in enumerate(row):
            if index < 2:
                cells.append(cell.ljust(widths[index]))
            else:
                cells.append(cell.rjust(widths[index]))
        rendered.append("  ".join(cells).rstrip())
    rendered.insert(1, "  ".join("-" * width for width in widths))
    return "\n".join(rendered)


def stock_report(warehouse: Warehouse) -> str:
    """Full stock table for one warehouse, with a total line."""
    rows = [list(COLUMNS)]
    rows.extend(line_cells(line) for line in warehouse)
    footer = (
        f"{warehouse.total_units()} units, "
        f"value {format_money(warehouse.total_value())}"
    )
    return f"{warehouse.name}\n\n{render_table(rows)}\n\n{footer}"


def reorder_report(warehouse: Warehouse) -> str:
    """List the items that need to be reordered."""
    items = warehouse.reorder_list()
    if not items:
        return f"{warehouse.name}: nothing to reorder"
    lines = [f"{warehouse.name}: {len(items)} to reorder"]
    lines.extend(f"- {item.sku} {item.name}" for item in items)
    return "\n".join(lines)


def value_by_category(warehouses: Iterable[Warehouse]) -> Dict[str, Decimal]:
    """Add up stock value per category across warehouses."""
    totals: Dict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    for warehouse in warehouses:
        for line in warehouse:
            totals[line.item.category] += line.value()
    return dict(totals)


def category_report(warehouses: Iterable[Warehouse]) -> str:
    """Stock value per category, largest first."""
    totals = value_by_category(warehouses)
    ordered = sorted(totals.items(), key=lambda pair: (-pair[1], pair[0]))
    rows = [["Category", "", "Value"]]
    rows.extend([name, "", format_money(value)] for name, value in ordered)
    return render_table(rows)


def compare_stock(first: Warehouse, second: Warehouse) -> str:
    """Show how units on hand differ between two warehouses."""
    skus = sorted(set(first.lines) | set(second.lines))
    rows = [["SKU", "", first.name, second.name, "Difference"]]
    for sku in skus:
        left = first.lines[sku].on_hand if sku in first.lines else 0
        right = second.lines[sku].on_hand if sku in second.lines else 0
        rows.append([sku, "", str(left), str(right), f"{right - left:+d}"])
    return render_table(rows)
