"""Dog profiles: the details we need to personalise a dog's food."""

from dataclasses import dataclass, field

ACTIVITY_LEVELS = ("low", "moderate", "high")


@dataclass
class DogProfile:
    name: str
    breed: str
    age_years: float
    weight_kg: float
    activity: str = "moderate"
    allergies: list[str] = field(default_factory=list)

    def __post_init__(self):
        if self.activity not in ACTIVITY_LEVELS:
            raise ValueError(f"activity must be one of {ACTIVITY_LEVELS}")
        if self.weight_kg <= 0:
            raise ValueError("weight_kg must be positive")

    @property
    def life_stage(self) -> str:
        if self.age_years < 1:
            return "puppy"
        if self.age_years >= 8:
            return "senior"
        return "adult"

    @property
    def has_dietary_needs(self) -> bool:
        return bool(self.allergies)
