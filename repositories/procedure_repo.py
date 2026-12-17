from db.connection import get_connection
from models.procedure import Procedure
class ProcedureRepository:
    def add(self, proc: Procedure) -> int:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO procedures (pet_id, title, proc_date, "
                "cost, notes) VALUES (%s, %s, %s, %s, %s)",
                (proc.pet_id, proc.title, proc.proc_date,
                 proc.cost, proc.notes),
            )
            conn.commit()
            return cur.lastrowid
        finally:
            conn.close()
    def by_pet(self, pet_id: int) -> list[Procedure]:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "SELECT id, pet_id, title, proc_date, cost, notes "
                "FROM procedures WHERE pet_id=%s "
                "ORDER BY proc_date DESC",
                (pet_id,),
            )
            return [Procedure(*row) for row in cur.fetchall()]
        finally:
            conn.close()
    def delete(self, proc_id: int) -> None:
        conn = get_connection()
        try:
            cur = conn.cursor()
            cur.execute(
                "DELETE FROM procedures WHERE id=%s", (proc_id,),
            )
            conn.commit()
        finally:
            conn.close()