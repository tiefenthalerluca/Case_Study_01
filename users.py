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

    def delete(self):
        with get_db() as db:
            device_query = Query()

            if db.table("devices").contains(
                device_query.managed_by_user_id == self.id
            ):
                raise ValueError(
                    "Nutzer ist noch für ein Gerät verantwortlich."
                )

            table = db.table("users")
            table.remove(Query().id == self.id)

    @classmethod
    def find_all(cls):
        with get_db() as db:
            return [
                cls(data["id"], data["name"])
                for data in db.table("users").all()
            ]

    @classmethod
    def find_by_attribute(cls, by_attribute, attribute_value):
        if by_attribute == "id":
            attribute_value = attribute_value.strip().lower()

        with get_db() as db:
            result = db.table("users").get(
                Query()[by_attribute] == attribute_value
            )

        if result is None:
            return None

        return cls(result["id"], result["name"])

    def __str__(self):
        return f"{self.name} ({self.id})"

    def __repr__(self):
        return self.__str__()