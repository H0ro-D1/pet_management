from db.connection import get_connection
from models.owner import Owner
class OwnerRepository:
    def add(self, owner: Owner) -> int:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO owners (full_name, phone, email) "
                "VALUES (%s, %s, %s)",
                (owner.full_name, owner.phone, owner.email),
            )
            conn.commit()
            return cur.lastrowid
        finally:
            conn.close()
    def all(self, search: str | None = None) -> list[Owner]:
        conn = get_connection()
        try:
            cur = conn.cursor()
            if search:
                cur.execute(
                    "SELECT id, full_name, phone, email FROM owners "
                    "WHERE full_name LIKE %s OR phone LIKE %s "
                    "ORDER BY full_name",
                    (f"%{search}%", f"%{search}%"),
                )
            else:
                cur.execute(
                    "SELECT id, full_name, phone, email "
                    "FROM owners ORDER BY full_name"
                )
            return [Owner(*row) for row in cur.fetchall()]
        finally:
            conn.close()
    def update(self, owner: Owner) -> None:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "UPDATE owners SET full_name=%s, phone=%s, email=%s "
                "WHERE id=%s",
                (owner.full_name, owner.phone, owner.email, owner.id),
            )
            conn.commit()
        finally:
            conn.close()
    def delete(self, owner_id: int) -> None:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute("DELETE FROM owners WHERE id=%s", (owner_id,))
            conn.commit()
        finally:
            conn.close()