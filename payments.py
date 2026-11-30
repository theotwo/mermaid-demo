"""Payments: a fake payment gateway for charging each box."""

from dataclasses import dataclass
from datetime import datetime

from subscriptions import Subscription


class PaymentError(Exception):
    pass


@dataclass
class Payment:
    subscription_id: int
    amount: float
    card_last4: str
    paid_at: datetime


def charge(subscription: Subscription, card_number: str) -> Payment:
    """Charge the subscription's box price. Cards ending in 0000 are declined."""
    if card_number.endswith("0000"):
        raise PaymentError("Card declined")
    return Payment(
        subscription_id=subscription.id,
        amount=subscription.box_price,
        card_last4=card_number[-4:],
        paid_at=datetime.now(),
    )
