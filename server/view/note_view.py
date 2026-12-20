from typing import Literal

from fastapi import APIRouter, Depends

from domain import note_domain
from helpers.authentication import Authentication
from helpers.events import send_log_event
from helpers.serializers import bool_list_serializer
from schemas import (
    NoteID,
    NoteSchema,
    EventTypes,
    MongoDelete,
    MongoInsert,
    MongoUpdate,
    UnsavedNoteSchema,
    UpdateNoteSchema,
    Username,
)

router = APIRouter(prefix="/api")
authentication = Authentication()


@router.get("/notes")
def get_notes(
    is_published__list: list[Literal[True, False]] = Depends(bool_list_serializer),
    username: Username = Depends(authentication.auth_wrapper),
) -> list[NoteSchema] | None:
    notes = note_domain.get_notes(is_published__list=is_published__list)

    send_log_event(
        event_type=EventTypes.NOTE_OPERATION,
        message=f"Fetched all ( {len(notes) if notes else 0}) notes",
        user=(username if username else None),
        context={"status": "success", "method": "GET"},
    )

    return notes


@router.get("/notes/{note_id}")
def get_note_by_id(
    note_id: NoteID,
    username: Username = Depends(authentication.auth_wrapper),
) -> NoteSchema | None:
    note = note_domain.get_note(note_id=note_id)

    send_log_event(
        event_type=EventTypes.NOTE_OPERATION,
        message=f"Fetched single note - {note.id if note else 'None'}",
        user=(username if username else None),
        context={"status": "success", "method": "GET"},
    )

    return note


@router.post("/notes")
def post_note(
    note_data: UnsavedNoteSchema,
    username: Username = Depends(authentication.auth_wrapper),
) -> MongoInsert:
    created = note_domain.create_note(note_data=note_data)

    send_log_event(
        event_type=EventTypes.NOTE_OPERATION,
        message=f"Created note - {created.id}",
        user=(username if username else None),
        context={"status": "success", "method": "POST"},
    )

    return created


@router.patch("/notes/{id}")
def patch_note(
    id: str,
    note_data: UpdateNoteSchema,
    username: Username = Depends(authentication.auth_wrapper),
) -> MongoUpdate:
    updated = note_domain.patch_note(id=id, note_data=note_data)

    send_log_event(
        event_type=EventTypes.NOTE_OPERATION,
        message=f"Updated note - {id}",
        user=(username if username else None),
        context={"status": "success", "method": "PATCH"},
    )

    return updated


@router.delete("/notes/{id}")
def delete_note(
    id: str, username: Username = Depends(authentication.auth_wrapper)
) -> MongoDelete:
    deleted = note_domain.delete_note(id=id)

    send_log_event(
        event_type=EventTypes.NOTE_OPERATION,
        message=f"deleted note - {id}",
        user=(username if username else None),
        context={"status": "success", "method": "DELETE"},
    )

    return deleted
