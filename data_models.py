from dataclasses import dataclass
from typing import Optional


@dataclass
class MissingPerson:
    id: Optional[int]
    name: str
    age: Optional[int]
    description: str
    image_path: Optional[str]
    created_at: Optional[str]


def dict_to_missing_person(row: dict) -> MissingPerson:
    return MissingPerson(
        id=row.get("id"),
        name=row.get("name", ""),
        age=row.get("age"),
        description=row.get("description", ""),
        image_path=row.get("image_path"),
        created_at=row.get("created_at"),
    )