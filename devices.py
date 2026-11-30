from datetime import datetime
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

    def __str__(self):
        return f"{self.id} - {self.name}"