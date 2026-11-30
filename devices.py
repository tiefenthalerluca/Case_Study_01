from datetime import datetime
from tinydb import Query
from database import get_db
from users import User


class Device:

    def __init__(
        self,
        id: int,
        name: str,
        responsible_person: User,
        end_of_life: datetime,
        creation_date=None,
        last_update=None
    ):
        self.id = id
        self.name = name.strip()
        self.responsible_person = responsible_person
        self.end_of_life = end_of_life
        self.__creation_date = creation_date or datetime.now()
        self.__last_update = last_update or self.__creation_date

    @property
    def creation_date(self):
        return self.__creation_date

    @property
    def last_update(self):
        return self.__last_update

    def validate(self):
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("Ungültige Inventarnummer.")

        if not self.name:
            raise ValueError("Bitte Gerätenamen eingeben.")

        if not isinstance(self.end_of_life, datetime):
            raise ValueError("Ungültiges Lebensende.")

        if not isinstance(self.responsible_person, User):
            raise ValueError("Bitte einen Nutzer zuweisen.")

        users = User.find_all()

        if not any(
            user.id == self.responsible_person.id
            for user in users
        ):
            raise ValueError("Nutzer existiert nicht.")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "responsible_person": self.responsible_person.id,
            "creation_date": self.__creation_date.isoformat(),
            "last_update": self.__last_update.isoformat(),
            "end_of_life": self.end_of_life.isoformat()
        }

    def store_data(self):
        self.validate()

        with get_db() as db:
            table = db.table("devices")
            device_query = Query()

            if table.contains(device_query.id == self.id):
                raise ValueError("Gerät existiert bereits.")

            self.__creation_date = datetime.now()
            self.__last_update = self.__creation_date

            table.insert(self.to_dict())

    def update_data(self):
        self.validate()

        with get_db() as db:
            table = db.table("devices")
            device_query = Query()

            existing = table.get(device_query.id == self.id)

            if existing is None:
                raise ValueError("Gerät existiert nicht.")

            self.__creation_date = datetime.fromisoformat(
                existing["creation_date"]
            )
            self.__last_update = datetime.now()

            table.update(
                self.to_dict(),
                device_query.id == self.id
            )

    @classmethod
    def find_all(cls):
        users = {user.id: user for user in User.find_all()}
        devices = []

        with get_db() as db:
            for data in db.table("devices").all():
                user = users.get(data["responsible_person"])

                if user is None:
                    raise ValueError(
                        "Geräteverantwortlicher existiert nicht."
                    )

                devices.append(cls(
                    id=data["id"],
                    name=data["name"],
                    responsible_person=user,
                    end_of_life=datetime.fromisoformat(
                        data["end_of_life"]
                    ),
                    creation_date=datetime.fromisoformat(
                        data["creation_date"]
                    ),
                    last_update=datetime.fromisoformat(
                        data["last_update"]
                    )
                ))

        return devices

    def __str__(self):
        return f"{self.id} - {self.name}"