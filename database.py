from pathlib import Path
from tinydb import TinyDB

DB_PATH = Path(__file__).parent / "database.json"


def get_db():
    return TinyDB(DB_PATH)