import json
import sqlite3
from pathlib import Path

#Created Person DB
DATABASE_PATH = Path(__file__).with_name("Friends.db")

# Friends = [
#     {"id": 1, "name": "Johana", "role": "Developer", "status": "Active", "Age":13, "Salary": 1000000},
#     {"id": 2, "name": "Sameh", "role": "Designer", "status": "Offline", "Age": 9,  "Salary": 1},
#     {"id": 3, "name": "Daddy", "role": "Manager", "status": "Active", "Age": 46, "Salary": 2},
#     {"id": 4, "name": "Mommy", "role": "Supporter", "status": "Angry", "Age": 41, "Salary":3}
# ]



with sqlite3.connect(DATABASE_PATH) as connection:
    
    # connection.execute (
    # Create Table
    #     """
    #     CREATE TABLE IF NOT EXISTS friends (
    #         id INTEGER PRIMARY KEY,
    #         name TEXT NOT NULL,
    #         role TEXT NOT NULL,
    #         status TEXT NOT NULL,
    #         Age INTEGER NOT NULL,
    #         Salary INTEGER NOT NULL
    #     )
    #     """
    # )
    # Insert in table
    # connection.executemany(
    #     """
    #     INSERT INTO friends (id, name, role, status, Age, Salary)
    #     VALUES (?, ?, ?, ?, ?, ?)
    #     ON CONFLICT(id) DO UPDATE SET
    #         name = excluded.name,
    #         role = excluded.role,
    #         status = excluded.status,
    #         Age = excluded.Age,
    #         Salary = excluded.Salary
    #     """,
    #     [(friend["id"], friend["name"], friend["role"], friend["status"], friend["Age"], friend["Salary"]) for friend in Friends],
    # )
    connection.row_factory = sqlite3.Row
    rows = connection.execute(
        "SELECT id, name, role, status, Age, Salary FROM friends "
    ).fetchall()

# API call receive a request from React in here and then collect data from DB and again give back to react as a REST API call.
users_from_database = [dict(row) for row in rows]
print(json.dumps(users_from_database, indent=2))
