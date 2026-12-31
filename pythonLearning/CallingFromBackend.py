import json
import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).with_name("Persons.db")

# users = [
#     {"id": 1, "name": "Johana", "role": "Developer", "status": "Active"},
#     {"id": 2, "name": "Sameh", "role": "Designer", "status": "Offline"},
#     {"id": 3, "name": "Daddy", "role": "Manager", "status": "Active"},
#     {"id": 4, "name": "Mommy", "role": "Supporter", "status": "Angry"},
# ]



with sqlite3.connect(DATABASE_PATH) as connection:
    # connection.execute(
    #     """
    #     CREATE TABLE IF NOT EXISTS persons (
    #         id INTEGER PRIMARY KEY,
    #         name TEXT NOT NULL,
    #         role TEXT NOT NULL,
    #         status TEXT NOT NULL
    #     )
    #     """
    # )
    # connection.executemany(
    #     """
    #     INSERT INTO persons (id, name, role, status)
    #     VALUES (?, ?, ?, ?)
    #     ON CONFLICT(id) DO UPDATE SET
    #         name = excluded.name,
    #         role = excluded.role,
    #         status = excluded.status
    #     """,
    #     [(user["id"], user["name"], user["role"], user["status"]) for user in users],
    # )
    connection.row_factory = sqlite3.Row
    rows = connection.execute(
        "SELECT id, name, role, status FROM persons where id='2'"
    ).fetchall()

users_from_database = [dict(row) for row in rows]
print(json.dumps(users_from_database, indent=2))
