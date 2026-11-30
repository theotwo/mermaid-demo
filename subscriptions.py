"""Subscriptions: one dog, one recipe, delivered on a regular cycle."""

from dataclasses import dataclass, field
from datetime import date
from itertools import count

from dog_profile import DogProfile
from recipes import Recipe, daily_portion_grams

_ids = count(1)


@dataclass
class Subscription:
    customer_email: str
    dog: DogProfile
    recipe: Recipe
    every_days: int = 14
    start_date: date = field(default_factory=date.today)
    status: str = "pending"  # pending -> active -> paused / cancelled
    id: int = field(default_factory=lambda: next(_ids))

    @property
    def portion_grams(self) -> int:
        return daily_portion_grams(self.dog, self.recipe)

    @property
    def box_weight_kg(self) -> float:
        return round(self.portion_grams * self.every_days / 1000, 2)

    @property
    def box_price(self) -> float:
        return round(self.box_weight_kg * self.recipe.price_per_kg, 2)

    def activate(self):
        self.status = "active"

    def pause(self):
        self.status = "paused"

    def cancel(self):
        self.status = "cancelled"
