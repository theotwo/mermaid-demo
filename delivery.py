"""Delivery scheduling: work out when each box ships."""

from dataclasses import dataclass
from datetime import date, timedelta

from subscriptions import Subscription

DISPATCH_WEEKDAYS = {0, 2, 4}  # Monday, Wednesday, Friday


@dataclass
class Delivery:
    subscription_id: int
    ship_date: date
    weight_kg: float


def next_dispatch_day(day: date) -> date:
    while day.weekday() not in DISPATCH_WEEKDAYS:
        day += timedelta(days=1)
    return day


def schedule(subscription: Subscription, boxes: int = 3) -> list[Delivery]:
    """Plan the next few boxes for an active subscription."""
    if subscription.status != "active":
        return []
    deliveries = []
    target = subscription.start_date
    for _ in range(boxes):
        deliveries.append(
            Delivery(subscription.id, next_dispatch_day(target), subscription.box_weight_kg)
        )
        target += timedelta(days=subscription.every_days)
    return deliveries
