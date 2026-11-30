"""Demo: sign a dog up for a personalised food subscription."""

from delivery import schedule
from dog_profile import DogProfile
from payments import PaymentError, charge
from recipes import choose_recipe, daily_calories
from subscriptions import Subscription


def sign_up(email: str, dog: DogProfile, card_number: str) -> Subscription:
    recipe = choose_recipe(dog)
    sub = Subscription(customer_email=email, dog=dog, recipe=recipe)

    print(f"\n{dog.name} ({dog.breed}, {dog.life_stage}, {dog.weight_kg} kg)")
    print(f"  Recipe:  {recipe.name}" + (" (allergy-adjusted)" if dog.has_dietary_needs else ""))
    print(f"  Needs:   {daily_calories(dog):.0f} kcal/day -> {sub.portion_grams} g/day")
    print(f"  Box:     {sub.box_weight_kg} kg every {sub.every_days} days, £{sub.box_price:.2f}")

    try:
        payment = charge(sub, card_number)
    except PaymentError as err:
        print(f"  Payment failed: {err}")
        return sub

    sub.activate()
    print(f"  Paid:    £{payment.amount:.2f} on card ending {payment.card_last4}")
    for d in schedule(sub):
        print(f"  Ships:   {d.ship_date:%a %d %b}")
    return sub


if __name__ == "__main__":
    sign_up(
        "sam@example.com",
        DogProfile("Biscuit", "Labrador", age_years=3, weight_kg=30, activity="high"),
        "4242424242424242",
    )
    sign_up(
        "alex@example.com",
        DogProfile("Pip", "Dachshund", age_years=9, weight_kg=8, allergies=["chicken"]),
        "4000000000000000",
    )
