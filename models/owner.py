from dataclasses import dataclass
@dataclass
class Owner:
    id: int | None
    full_name: str
    phone: str
    email: str | None = None
    def __post_init__(self) -> None:
        if not self.full_name or len(self.full_name.strip()) < 2:
            raise ValueError("ФИО должно содержать минимум 2 символа")
        if not self.phone or len(self.phone.strip()) < 5:
            raise ValueError("Телефон должен содержать минимум 5 символов")