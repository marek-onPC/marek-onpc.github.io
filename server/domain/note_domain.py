import os
from typing import Literal, Optional, Any

from bson.objectid import ObjectId
from dotenv import load_dotenv

from helpers.db_client import DatabaseClient
from schemas import (
    NoteContent,
    NoteID,
    NoteSchema,
    MongoDelete,
    MongoInsert,
    MongoUpdate,
    UnsavedNoteSchema,
    UpdateNoteSchema,
)

load_dotenv()

db_uri = os.environ["DB_URI"]
db_name = os.environ["DB_NAME"]
db_collection_name = os.environ["DB_COLL_NOTES"]
db_client = DatabaseClient(db_uri, db_name).connection()[db_collection_name]


def _serialize_cards(cards: list[NoteContent]) -> list[dict]:
    serialized = []

    for card in cards:
        serialized.append({"subtitle": card.subtitle, "content": card.content})

    return serialized


def _fiters_to_bson(
    is_published__list: Optional[list[Literal[True, False]]] = None
) -> dict[str, Any]:
    bson_filters = []

    if is_published__list:
        is_published_bson = {"is_published": {"$in": is_published__list}}
        bson_filters.append(is_published_bson)

    if bson_filters:
        return {"$and": bson_filters}
    else:
        return {}


def get_notes(
    is_published__list: Optional[list[Literal[True, False]]] = None
) -> list[NoteSchema] | None:
    filters = _fiters_to_bson(is_published__list=is_published__list)
    notes = []

    result = db_client.find(filters)

    for entry in result:
        note = NoteSchema(
            id=NoteID(str(entry.get("_id"))),
            cards=entry.get("cards", None),
            title=entry.get("title"),
            language=entry.get("language", None),
            is_published=entry.get("is_published", None),
        )

        notes.append(note)

    notes.reverse()

    return notes


def get_note(note_id: NoteID) -> NoteSchema | None:
    result = db_client.find_one({"_id": ObjectId(note_id)})

    if result is None:
        return None

    note = NoteSchema(
        id=NoteID(str(result.get("_id"))),
        cards=result.get("cards", None),
        title=result.get("title"),
        language=result.get("language", None),
        is_published=result.get("is_published", None),
    )

    return note


def create_note(note_data: UnsavedNoteSchema) -> MongoInsert:
    inserted = db_client.insert_one(
        {
            "title": note_data.title,
            "language": note_data.language,
            "is_published": note_data.is_published,
        },
    )

    return MongoInsert(id=str(inserted.inserted_id))


def patch_note(id: str, note_data: UpdateNoteSchema) -> MongoUpdate:
    result = db_client.update_one(
        {"_id": ObjectId(id)},
        {
            "$set": {
                "title": note_data.title,
                "language": note_data.language,
                "cards": (_serialize_cards(note_data.cards) if note_data.cards else []),
                "is_published": note_data.is_published,
            }
        },
    )

    return MongoUpdate(acknowledged=result.acknowledged)


def delete_note(id: str) -> MongoDelete:
    result = db_client.delete_one({"_id": ObjectId(id)})

    return MongoDelete(acknowledged=result.acknowledged)
