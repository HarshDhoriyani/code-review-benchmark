import sqlite3
from dataclasses import dataclass, field


@dataclass
class Item:
    sku: str
    name: str
    quantity: int
    price_cents: int
    tags: list[str] = field(default_factory=list)


def paginate(items: list[Item], page: int, page_size: int) -> list[Item]:
    """Return one page of items. Pages are numbered from 1."""
    if page < 1 or page_size < 1:
        raise ValueError("page and page_size must be positive")
    start = (page - 1) * page_size
    end = start + page_size
    return items[start:end]


def reserve_stock(item: Item, amount: int) -> None:
    """Remove amount units from an item's stock."""
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > item.quantity:
        raise ValueError("not enough stock")
    item.quantity -= amount


def make_item(sku: str, name: str, quantity: int, price_cents: int, tags: list[str] | None = None) -> Item:
    """Create an item with its own tag list."""
    return Item(sku, name, quantity, price_cents, tags or [])


def total_value(items: list[Item]) -> int:
    """Total inventory value in cents."""
    return sum(item.quantity * item.price_cents for item in items)


def search_by_name(conn: sqlite3.Connection, term: str) -> list[tuple]:
    """Find items whose name contains term."""
    cur = conn.execute(
        "SELECT sku, name, quantity FROM items WHERE name LIKE ?",
        (f"%{term}%",),
    )
    return cur.fetchall()



def item_count(items: list[Item]) -> int:
    """Number of distinct SKUs."""
    return len({item.sku for item in items})