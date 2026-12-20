from unittest import mock
from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from main import app
from schemas import (
    NoteContent,
    NoteSchema,
    EventTypes,
    MongoInsert,
    UnsavedNoteSchema,
    UpdateNoteSchema,
    Username,
)
from view.note_view import authentication

client = TestClient(app)


def _mock_auth_wrapper() -> Username:
    return Username("test_user")


def test_get_notes__non_authorized() -> None:
    response = client.get("/api/notes")
    assert response.status_code == 403
    # assert response.json() == expected_notes
    # mock_get_notes.assert_called_with(is_published__list=expected_filter)

    # assert mock_send_log_event.call_count == 1
    # mock_send_log_event.assert_has_calls(
    #     [
    #         mock.call(
    #             event_type=EventTypes.NOTE_OPERATION,
    #             message=f"Fetched all ( {len(notes)}) notes",
    #             user=None,
    #             context={"status": "success", "method": "GET"},
    #         ),
    #     ]
    # )


@pytest.mark.parametrize(
    "notes, expected_notes, filter, expected_filter",
    [
        pytest.param(
            [
                NoteSchema(
                    title="Second entry",
                    language="python",
                    is_published=True,
                    cards=[
                        NoteContent(subtitle="card_subtitle", content="card_content")
                    ],
                    id="62edd29215f7ccf1b7a44b87",
                ),
            ],
            [
                {
                    "title": "Second entry",
                    "language": "python",
                    "is_published": True,
                    "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
                    "id": "62edd29215f7ccf1b7a44b87",
                },
            ],
            None,
            [True],
        ),
        pytest.param(
            [
                NoteSchema(
                    title="Second entry",
                    language="python",
                    is_published=True,
                    cards=[
                        NoteContent(subtitle="card_subtitle", content="card_content")
                    ],
                    id="62edd29215f7ccf1b7a44b87",
                ),
            ],
            [
                {
                    "title": "Second entry",
                    "language": "python",
                    "is_published": True,
                    "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
                    "id": "62edd29215f7ccf1b7a44b87",
                },
            ],
            {"is_published__list": "true"},
            [True],
        ),
        pytest.param(
            [
                NoteSchema(
                    title="First entry",
                    language="typescript",
                    is_published=False,
                    cards=[
                        NoteContent(subtitle="card_subtitle", content="card_content")
                    ],
                    id="62edd29215f7ccf1b7a44b86",
                ),
            ],
            [
                {
                    "title": "First entry",
                    "language": "typescript",
                    "is_published": False,
                    "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
                    "id": "62edd29215f7ccf1b7a44b86",
                }
            ],
            {"is_published__list": "false"},
            [False],
        ),
        pytest.param(
            [
                NoteSchema(
                    title="Second entry",
                    language="python",
                    is_published=True,
                    cards=[
                        NoteContent(subtitle="card_subtitle", content="card_content")
                    ],
                    id="62edd29215f7ccf1b7a44b87",
                ),
                NoteSchema(
                    title="First entry",
                    language="typescript",
                    is_published=False,
                    cards=[
                        NoteContent(subtitle="card_subtitle", content="card_content")
                    ],
                    id="62edd29215f7ccf1b7a44b86",
                ),
            ],
            [
                {
                    "title": "Second entry",
                    "language": "python",
                    "is_published": True,
                    "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
                    "id": "62edd29215f7ccf1b7a44b87",
                },
                {
                    "title": "First entry",
                    "language": "typescript",
                    "is_published": False,
                    "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
                    "id": "62edd29215f7ccf1b7a44b86",
                },
            ],
            {"is_published__list": "false,true"},
            [False, True],
        ),
    ],
)
@mock.patch("domain.note_domain.get_notes")
@mock.patch("view.note_view.send_log_event")
def test_get_notes__authorized(
    mock_send_log_event: MagicMock,
    mock_get_notes: MagicMock,
    notes: list[NoteSchema],
    expected_notes: list[dict],
    filter: dict | None,
    expected_filter: list[bool],
) -> None:
    app.dependency_overrides[authentication.auth_wrapper] = _mock_auth_wrapper
    mock_get_notes.return_value = notes

    response = client.get("/api/notes", params=filter)
    assert response.status_code == 200
    assert response.json() == expected_notes
    mock_get_notes.assert_called_with(is_published__list=expected_filter)

    app.dependency_overrides = {}

    assert mock_send_log_event.call_count == 1
    mock_send_log_event.assert_has_calls(
        [
            mock.call(
                event_type=EventTypes.NOTE_OPERATION,
                message=f"Fetched all ( {len(notes)}) notes",
                user="test_user",
                context={"status": "success", "method": "GET"},
            ),
        ]
    )


def test_get_note_by_id__non_authorized() -> None:
    response = client.get("/api/notes/62edd29215f7ccf1b7a44b87")
    assert response.status_code == 403


@pytest.mark.parametrize(
    "note, expected_note",
    [
        pytest.param(
            NoteSchema(
                title="Second entry",
                language="python",
                is_published=True,
                cards=[NoteContent(subtitle="card_subtitle", content="card_content")],
                id="62edd29215f7ccf1b7a44b87",
            ),
            {
                "title": "Second entry",
                "language": "python",
                "is_published": True,
                "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
                "id": "62edd29215f7ccf1b7a44b87",
            },
            id="Published CS, return note for authorized user",
        ),
        pytest.param(
            NoteSchema(
                title="Second entry",
                language="python",
                is_published=False,
                cards=[NoteContent(subtitle="card_subtitle", content="card_content")],
                id="62edd29215f7ccf1b7a44b87",
            ),
            {
                "title": "Second entry",
                "language": "python",
                "is_published": False,
                "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
                "id": "62edd29215f7ccf1b7a44b87",
            },
            id="Unpublished CS, return note for authorized user",
        ),
    ],
)
@mock.patch("domain.note_domain.get_note")
@mock.patch("view.note_view.send_log_event")
def test_get_note_by_id__authorized(
    mock_send_log_event: MagicMock,
    mock_get_note: MagicMock,
    note: NoteSchema,
    expected_note: dict,
) -> None:
    app.dependency_overrides[authentication.auth_wrapper] = _mock_auth_wrapper
    mock_get_note.return_value = note
    mock_send_log_event.return_value = None

    response = client.get("/api/notes/62edd29215f7ccf1b7a44b87")
    assert response.status_code == 200
    assert response.json() == expected_note
    mock_get_note.assert_called_with(note_id="62edd29215f7ccf1b7a44b87")

    app.dependency_overrides = {}

    assert mock_send_log_event.call_count == 1
    mock_send_log_event.assert_has_calls(
        [
            mock.call(
                event_type=EventTypes.NOTE_OPERATION,
                message="Fetched single note - 62edd29215f7ccf1b7a44b87",
                user="test_user",
                context={"status": "success", "method": "GET"},
            ),
        ]
    )


def test_post_note__non_authorized() -> None:
    response = client.post(
        "/api/notes",
        json={
            "title": "Second entry",
            "language": "python",
            "is_published": True,
            "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
        },
    )
    assert response.status_code == 403
    assert response.json() == {"detail": "Not authenticated"}


@pytest.mark.parametrize(
    "unsaved_note, expected_note_id",
    [
        pytest.param(
            UnsavedNoteSchema(
                title="Second entry",
                language="python",
                is_published=True,
                cards=[NoteContent(subtitle="card_subtitle", content="card_content")],
            ),
            MongoInsert(id="62edd29215f7ccf1b7a44b87"),
            id="Create note",
        ),
    ],
)
@mock.patch("domain.note_domain.create_note")
@mock.patch("view.note_view.send_log_event")
def test_post_note__authorized(
    mock_send_log_event: MagicMock,
    mock_create_note: MagicMock,
    unsaved_note: UnsavedNoteSchema,
    expected_note_id: MongoInsert,
) -> None:
    app.dependency_overrides[authentication.auth_wrapper] = _mock_auth_wrapper
    mock_create_note.return_value = expected_note_id
    mock_send_log_event.return_value = None

    response = client.post("/api/notes", json=unsaved_note.model_dump())
    assert response.status_code == 200
    assert response.json() == expected_note_id.model_dump()
    mock_create_note.assert_called_with(note_data=unsaved_note)

    app.dependency_overrides = {}

    assert mock_send_log_event.call_count == 1
    mock_send_log_event.assert_has_calls(
        [
            mock.call(
                event_type=EventTypes.NOTE_OPERATION,
                message=f"Created note - {expected_note_id.id}",
                user="test_user",
                context={"status": "success", "method": "POST"},
            ),
        ]
    )


def test_patch_note__non_authorized() -> None:
    response = client.patch(
        "/api/notes/62edd29215f7ccf1b7a44b87",
        json={
            "title": "Second entry",
            "language": "python",
            "is_published": True,
            "cards": [{"subtitle": "card_subtitle", "content": "card_content"}],
        },
    )
    assert response.status_code == 403
    assert response.json() == {"detail": "Not authenticated"}


@pytest.mark.parametrize(
    "note_data, expected_note",
    [
        pytest.param(
            UpdateNoteSchema(
                title="Second entry",
                language="python",
                is_published=True,
                cards=[NoteContent(subtitle="card_subtitle", content="card_content")],
            ),
            {"acknowledged": True},
            id="Update note",
        ),
    ],
)
@mock.patch("domain.note_domain.patch_note")
@mock.patch("view.note_view.send_log_event")
def test_patch_note__authorized(
    mock_send_log_event: MagicMock,
    mock_patch_note: MagicMock,
    note_data: UpdateNoteSchema,
    expected_note: dict,
) -> None:
    app.dependency_overrides[authentication.auth_wrapper] = _mock_auth_wrapper
    mock_patch_note.return_value = expected_note
    mock_send_log_event.return_value = None

    response = client.patch(
        "/api/notes/62edd29215f7ccf1b7a44b87",
        json=note_data.model_dump(),
    )
    assert response.status_code == 200
    assert response.json() == expected_note
    mock_patch_note.assert_called_with(
        id="62edd29215f7ccf1b7a44b87", note_data=note_data
    )

    app.dependency_overrides = {}

    assert mock_send_log_event.call_count == 1
    mock_send_log_event.assert_has_calls(
        [
            mock.call(
                event_type=EventTypes.NOTE_OPERATION,
                message="Updated note - 62edd29215f7ccf1b7a44b87",
                user="test_user",
                context={"status": "success", "method": "PATCH"},
            ),
        ]
    )


def test_delete_note__non_authorized() -> None:
    response = client.delete("/api/notes/62edd29215f7ccf1b7a44b87")
    assert response.status_code == 403
    assert response.json() == {"detail": "Not authenticated"}


@pytest.mark.parametrize(
    "expected_result",
    [
        pytest.param({"acknowledged": True}, id="Delete note"),
    ],
)
@mock.patch("domain.note_domain.delete_note")
@mock.patch("view.note_view.send_log_event")
def test_delete_note__authorized(
    mock_send_log_event: MagicMock,
    mock_delete_note: MagicMock,
    expected_result: dict,
) -> None:
    app.dependency_overrides[authentication.auth_wrapper] = _mock_auth_wrapper
    mock_delete_note.return_value = expected_result
    mock_send_log_event.return_value = None

    response = client.delete("/api/notes/62edd29215f7ccf1b7a44b87")
    assert response.status_code == 200
    assert response.json() == expected_result
    mock_delete_note.assert_called_with(id="62edd29215f7ccf1b7a44b87")

    app.dependency_overrides = {}

    assert mock_send_log_event.call_count == 1
    mock_send_log_event.assert_has_calls(
        [
            mock.call(
                event_type=EventTypes.NOTE_OPERATION,
                message="deleted note - 62edd29215f7ccf1b7a44b87",
                user="test_user",
                context={"status": "success", "method": "DELETE"},
            ),
        ]
    )
