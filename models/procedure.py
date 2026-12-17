from dataclasses import dataclass
from datetime import date
from decimal import Decimal
@dataclass
class Procedure:
    id: int | None
    pet_id: int
    title: str
    proc_date: date
    cost: Decimal = Decimal("0.00")
    notes: str | None = None
    def __post_init__(self) -> None:
        if not self.title or len(self.title.strip()) < 2:
            raise ValueError("Название процедуры слишком короткое")
        if self.cost < 0:
            raise ValueError("Стоимость не может быть отрицательной")