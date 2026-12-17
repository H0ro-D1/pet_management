from db.connection import get_connection
from models.pet import Pet
class PetRepository:
    def add(self, pet: Pet) -> int:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO pets (owner_id, name, species, sex, "
                "birth, death) VALUES (%s, %s, %s, %s, %s, %s)",
                (pet.owner_id, pet.name, pet.species,
                 pet.sex, pet.birth, pet.death),
            )
            conn.commit()
            return cur.lastrowid
        finally:
            conn.close()
    def all(self, search: str | None = None,
            species: str | None = None,
            sort_by: str = "id") -> list[dict]:
        allowed_sort = {"id", "name", "species", "birth", "death"}
        sort_by = sort_by if sort_by in allowed_sort else "id"
        conn = get_connection()
        try:
            cur = conn.cursor()
            q = (
                "SELECT p.id, p.name, o.full_name AS owner, p.species, "
                "p.sex, p.birth, p.death, p.owner_id "
                "FROM pets p "
                "JOIN owners o ON o.id = p.owner_id "
                "WHERE 1=1"
            )
            params: list = []
            if search:
                q += (
                    " AND (p.name LIKE %s OR o.full_name LIKE %s "
                    "OR p.species LIKE %s)"
                )
                like = f"%{search}%"
                params.extend([like, like, like])
            if species:
                q += " AND p.species = %s"
                params.append(species)
            q += f" ORDER BY {sort_by}"
            cur.execute(q, params)
            rows = cur.fetchall()
            return [
                {
                    "id": r[0], "name": r[1], "owner": r[2],
                    "species": r[3], "sex": r[4],
                    "birth": r[5], "death": r[6], "owner_id": r[7],
                }
                for r in rows
            ]
        finally:
            conn.close()
    def update(self, pet: Pet) -> None:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "UPDATE pets SET owner_id=%s, name=%s, species=%s, "
                "sex=%s, birth=%s, death=%s WHERE id=%s",
                (pet.owner_id, pet.name, pet.species, pet.sex,
                 pet.birth, pet.death, pet.id),
            )
            conn.commit()
        finally:
            conn.close()
    def delete(self, pet_id: int) -> None:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute("DELETE FROM pets WHERE id=%s", (pet_id,))
            conn.commit()
        finally:
            conn.close()