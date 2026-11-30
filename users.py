from tinydb import Query
from database import get_db


class User:

    def __init__(self, id: str, name: str):
        self.id = id.strip().lower()
        self.name = name.strip()

    def store_data(self):
        if not self.name or not self.id:
            raise ValueError("Bitte alle Felder ausfüllen.")

        if "@" not in self.id:
            raise ValueError("Ungültige E-Mail-Adresse.")

        with get_db() as db:
            table = db.table("users")
            user_query = Query()

            if table.contains(user_query.id == self.id):
                raise ValueError("Nutzer existiert bereits.")

            table.insert({
                "id": self.id,
                "name": self.name
            })

    @classmethod
    def find_all(cls):
        with get_db() as db:
            return [
                cls(data["id"], data["name"])
                for data in db.table("users").all()
            ]

    def __str__(self):
        return f"{self.name} ({self.id})"