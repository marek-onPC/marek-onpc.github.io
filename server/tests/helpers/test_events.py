import importlib
from datetime import datetime, timezone
from unittest import mock

import celery as celery_module

from helpers import events
from schemas import EventTypes


def test_send_log_event_sends_async_task(monkeypatch) -> None:
    celery = mock.Mock()
    monkeypatch.setattr(events, "FEATURE_ASYNC_LOGGING", True)
    monkeypatch.setattr(events, "celery", celery)

    context = {"method": "password"}
    events.send_log_event(
        EventTypes.LOGIN_OPERATION,
        "test_user",
        "User login successful",
        context,
    )

    celery.send_task.assert_called_once()
    call = celery.send_task.call_args
    assert call.args == (events.EVENT_LOG_EVENT,)
    event_type, message, timestamp, user, sent_context = call.kwargs["args"]
    assert event_type == EventTypes.LOGIN_OPERATION
    assert message == "User login successful"
    assert datetime.fromisoformat(timestamp).tzinfo == timezone.utc
    assert user == "test_user"
    assert sent_context == context


def test_send_log_event_does_not_send_task_when_disabled(monkeypatch, capsys) -> None:
    celery = mock.Mock()
    monkeypatch.setattr(events, "FEATURE_ASYNC_LOGGING", False)
    monkeypatch.setattr(events, "celery", celery)

    events.send_log_event(EventTypes.LOGIN_OPERATION, "test_user", "Login")

    celery.send_task.assert_not_called()
    assert (
        capsys.readouterr().out
        == "FEATURE_ASYNC_LOGGING flag is OFF, no async task enqueued.\n"
    )


def test_process_log_event_inserts_document(monkeypatch) -> None:
    original_module_state = events.__dict__.copy()
    fake_celery = mock.Mock()

    def register_task(*, name: str):
        return lambda task: task

    fake_celery.task.side_effect = register_task

    class FakeCelery(celery_module.Celery):
        def __new__(cls, *args, **kwargs):
            return fake_celery

    monkeypatch.setenv("FEATURE_ASYNC_LOGGING", "True")
    monkeypatch.setattr(celery_module, "Celery", FakeCelery)

    try:
        importlib.reload(events)
        fake_celery.task.assert_called_once_with(name=events.EVENT_LOG_EVENT)
        db_client = mock.Mock()
        events.db_client = db_client

        context = {"method": "password"}
        events.process_log_event(
            EventTypes.LOGIN_OPERATION,
            "User login successful",
            "2023-01-01T00:00:00+00:00",
            "test_user",
            context,
        )

        db_client.insert_one.assert_called_once_with(
            {
                "event_type": EventTypes.LOGIN_OPERATION,
                "message": "User login successful",
                "timestamp": "2023-01-01T00:00:00+00:00",
                "user": "test_user",
                "context": context,
            }
        )
    finally:
        events.__dict__.clear()
        events.__dict__.update(original_module_state)
