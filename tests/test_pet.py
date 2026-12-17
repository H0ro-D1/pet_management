from datetime import date
from decimal import Decimal
import pytest
from models.owner import Owner
from models.pet import Pet
from models.procedure import Procedure
def test_owner_valid():
    o = Owner(None, "Иван Иванов", "+79991234567", "i@mail.ru")
    assert o.full_name == "Иван Иванов"
def test_owner_empty_name():
    with pytest.raises(ValueError):
        Owner(None, "", "+79991234567")
def test_owner_short_phone():
    with pytest.raises(ValueError):
        Owner(None, "Пётр", "123")
def test_pet_valid():
    p = Pet(None, 1, "Мурка", "кошка", "f", date(2020, 1, 1))
    assert p.age_years >= 4
def test_pet_empty_name():
    with pytest.raises(ValueError):
        Pet(None, 1, "", "кошка")
def test_pet_bad_species():
    with pytest.raises(ValueError):
        Pet(None, 1, "Барсик", "а")
def test_pet_bad_sex():
    with pytest.raises(ValueError):
        Pet(None, 1, "Барсик", "кошка", "x")
def test_pet_death_before_birth():
    with pytest.raises(ValueError):
        Pet(
            None, 1, "Барсик", "кошка", "m",
            date(2020, 1, 1), date(2019, 1, 1),
        )
def test_procedure_negative_cost():
    with pytest.raises(ValueError):
        Procedure(
            None, 1, "Прививка", date.today(), Decimal("-10"),
        )