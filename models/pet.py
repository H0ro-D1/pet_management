from dataclasses import dataclass
from datetime import date
ALLOWED_SEX = ("м", "ж", "m", "f")
@dataclass
class Pet:
    id: int | None
    owner_id: int
    name: str
    species: str
    sex: str = "м"
    birth: date | None = None
    death: date | None = None
    def __post_init__(self) -> None:
        if not self.name or len(self.name.strip()) < 1:
            raise ValueError("Кличка не может быть пустой")
        if not self.species or len(self.species.strip()) < 2:
            raise ValueError("Вид должен содержать минимум 2 символа")
        if self.sex.strip().lower() not in ALLOWED_SEX:
            raise ValueError("Пол должен быть: м / ж (или m / f)")
        if self.birth and self.death and self.death < self.birth:
            raise ValueError(
                "Дата смерти не может быть раньше даты рождения"
            )
    @property
    def age_years(self) -> int | None:
        if not self.birth:
            return None
        today = date.today()
        return today.year - self.birth.year - (
            (today.month, today.day) < (self.birth.month, self.birth.day)
        )