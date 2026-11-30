"""Recipe selection and daily portion calculation."""

from dataclasses import dataclass

from dog_profile import DogProfile


@dataclass(frozen=True)
class Recipe:
    name: str
    protein: str
    ingredients: tuple[str, ...]
    kcal_per_100g: int
    price_per_kg: float


RECIPES = [
    Recipe("Chicken Classic", "chicken", ("chicken", "rice", "carrot"), 150, 9.50),
    Recipe("Beef Feast", "beef", ("beef", "potato", "peas"), 165, 11.00),
    Recipe("Salmon Supper", "salmon", ("salmon", "sweet potato", "spinach"), 140, 12.50),
    Recipe("Turkey Gentle", "turkey", ("turkey", "pumpkin", "oats"), 130, 10.00),
]

# Multipliers applied to resting energy requirement (RER).
LIFE_STAGE_FACTOR = {"puppy": 2.0, "adult": 1.6, "senior": 1.4}
ACTIVITY_FACTOR = {"low": 0.9, "moderate": 1.0, "high": 1.2}


def choose_recipe(dog: DogProfile) -> Recipe:
    """Pick the first recipe that avoids all of the dog's allergies."""
    allergies = {a.lower() for a in dog.allergies}
    for recipe in RECIPES:
        if not allergies & set(recipe.ingredients):
            return recipe
    raise LookupError(f"No recipe suits {dog.name}'s allergies: {dog.allergies}")


def daily_calories(dog: DogProfile) -> float:
    rer = 70 * dog.weight_kg ** 0.75
    return rer * LIFE_STAGE_FACTOR[dog.life_stage] * ACTIVITY_FACTOR[dog.activity]


def daily_portion_grams(dog: DogProfile, recipe: Recipe) -> int:
    return round(daily_calories(dog) / recipe.kcal_per_100g * 100)
