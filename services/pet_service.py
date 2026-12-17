from datetime import datetime
from decimal import Decimal
from models.owner import Owner
from models.pet import Pet
from models.procedure import Procedure
from repositories.owner_repo import OwnerRepository
from repositories.pet_repo import PetRepository
from repositories.procedure_repo import ProcedureRepository
def parse_date(value: str | None):
    if not value or not value.strip():
        return None
    try:
        return datetime.strptime(value.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Дата должна быть в формате ГГГГ-ММ-ДД")
class PetService:
    def __init__(self) -> None:
        self.owners = OwnerRepository()
        self.pets = PetRepository()
        self.procedures = ProcedureRepository()
    def register_owner(self, full_name: str, phone: str,
                       email: str | None = None) -> int:
        return self.owners.add(Owner(None, full_name, phone, email))
    def list_owners(self, search: str | None = None) -> list[Owner]:
        return self.owners.all(search)
    def edit_owner(self, owner_id: int, full_name: str,
                   phone: str, email: str | None = None) -> None:
        self.owners.update(Owner(owner_id, full_name, phone, email))
    def remove_owner(self, owner_id: int) -> None:
        self.owners.delete(owner_id)
    def add_pet(self, owner_id: int, name: str, species: str,
                sex: str = "м", birth: str | None = None,
                death: str | None = None) -> int:
        pet = Pet(
            None, owner_id, name.strip(), species.strip(),
            sex.strip().lower(), parse_date(birth), parse_date(death),
        )
        return self.pets.add(pet)
    def list_pets(self, search: str | None = None,
                  species: str | None = None,
                  sort_by: str = "id") -> list[dict]:
        return self.pets.all(search, species, sort_by)
    def edit_pet(self, pet_id: int, owner_id: int, name: str,
                 species: str, sex: str = "м",
                 birth: str | None = None,
                 death: str | None = None) -> None:
        pet = Pet(
            pet_id, owner_id, name.strip(), species.strip(),
            sex.strip().lower(), parse_date(birth), parse_date(death),
        )
        self.pets.update(pet)
    def remove_pet(self, pet_id: int) -> None:
        self.pets.delete(pet_id)
    def add_procedure(self, pet_id: int, title: str, proc_date: str,
                      cost: str | Decimal = "0",
                      notes: str | None = None) -> int:
        proc = Procedure(
            None, pet_id, title.strip(),
            parse_date(proc_date),
            Decimal(str(cost)),
            notes,
        )
        return self.procedures.add(proc)
    def pet_history(self, pet_id: int) -> list[Procedure]:
        return self.procedures.by_pet(pet_id)
    def remove_procedure(self, proc_id: int) -> None:
        self.procedures.delete(proc_id)
    def total_cost_by_pet(self, pet_id: int) -> Decimal:
        return sum(
            (p.cost for p in self.procedures.by_pet(pet_id)),
            Decimal("0"),
        )