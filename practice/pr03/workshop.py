"""Рахунки навчальної майстерні з ремонту ноутбуків."""

from dataclasses import dataclass, field
from enum import IntEnum

DIAGNOSTICS_PRICE = 200.0
CLEANING_PRICE = 300.0
HOURLY_REPAIR_RATE = 350.0

PARTS_DISCOUNT_THRESHOLD = 5000.0
PARTS_DISCOUNT_RATE = 0.05

URGENCY_MARKUP_RATE = 0.25

FREE_STORAGE_DAYS = 7
DAILY_STORAGE_FEE = 20.0

FIXED_SERVICE_PRICES: dict[int, float] = {
    1: DIAGNOSTICS_PRICE,
    3: CLEANING_PRICE,
}


class ServiceKind(IntEnum):
    """Вид послуги в майстерні."""

    DIAGNOSTICS = 1
    REPAIR = 2
    CLEANING = 3


@dataclass
class Client:
    """Дані клієнта."""

    name: str
    phone: str
    email: str


@dataclass
class Part:
    """Запчастина, використана під час ремонту."""

    name: str
    price: float


@dataclass
class Order:
    """Замовлення на ремонт."""

    client: Client
    kind: ServiceKind
    hours: float
    parts: list[Part] = field(default_factory=list)
    is_urgent: bool = False
    storage_days: int = 0

    def __post_init__(self) -> None:
        """Відхиляє невідомий вид послуги винятком ValueError."""
        self.kind = ServiceKind(self.kind)

    def work_cost(self) -> float:
        """Рахує вартість роботи."""
        if self.kind == ServiceKind.REPAIR:
            return self.hours * HOURLY_REPAIR_RATE
        return FIXED_SERVICE_PRICES[int(self.kind)]

    def parts_cost(self) -> float:
        """Рахує вартість деталей з урахуванням знижки."""
        total_parts = sum(part.price for part in self.parts)
        if total_parts > PARTS_DISCOUNT_THRESHOLD:
            total_parts = total_parts - total_parts * PARTS_DISCOUNT_RATE
        return total_parts

    def storage_cost(self) -> float:
        """Рахує плату за зберігання понад безкоштовний ліміт."""
        if self.storage_days > FREE_STORAGE_DAYS:
            return (self.storage_days - FREE_STORAGE_DAYS) * DAILY_STORAGE_FEE
        return 0.0

    def total(self) -> float:
        """Рахує повну вартість замовлення (зберігання — після терміновості)."""
        subtotal = self.work_cost() + self.parts_cost()
        if self.is_urgent:
            subtotal = subtotal + subtotal * URGENCY_MARKUP_RATE
        return subtotal + self.storage_cost()


def order_total(order: Order) -> float:
    """Рахує повну вартість замовлення."""
    return order.total()


def client_invoice(order: Order) -> str:
    """Формує текст рахунку для клієнта."""
    lines = [f"Клієнт: {order.client.name}, тел. {order.client.phone}"]
    for part in order.parts:
        lines.append(f"  {part.name}: {part.price:.2f} грн")
    lines.append(f"До сплати: {order.total():.2f} грн")
    return "\n".join(lines)


def journal_line(order: Order) -> str:
    """Формує рядок журналу обліку."""
    return f"{order.client.name};{int(order.kind)};{order.total():.2f}"


def invoice(order: Order, mode: int) -> str:
    """Формує рахунок: mode = 1 — текст для клієнта, 2 — рядок журналу."""
    if mode == 1:
        return client_invoice(order)
    return journal_line(order)


def monthly_total(orders: list[Order]) -> float:
    """Рахує загальну суму за всіма замовленнями місяця."""
    return round(sum(order.total() for order in orders), 2)


def old_discount(order: Order) -> float:
    """Стара знижка постійним клієнтам."""
    if order.client.name in ["Іван", "Олена"]:
        return 0.1
    return 0.0
