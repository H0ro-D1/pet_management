import os
import mysql.connector
from mysql.connector import errorcode
from config import DB_CONFIG
def get_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
            print("Ошибка: неверный пользователь или пароль MySQL")
        elif err.errno == errorcode.ER_BAD_DB_ERROR:
            print("Ошибка: база данных 'pet_management' не существует")
        else:
            print(f"Ошибка подключения: {err}")
        return None
def init_database() -> None:
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cur = conn.cursor()
        path = os.path.join(os.path.dirname(__file__), "schema.sql")
        with open(path, "r", encoding="utf-8") as f:
            sql = f.read()
        for statement in sql.split(";"):
            stmt = statement.strip()
            if stmt:
                cur.execute(stmt)
        conn.commit()
        cur.close()
        conn.close()
    except mysql.connector.Error as err:
        print(f"Ошибка инициализации БД: {err}")