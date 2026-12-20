from enum import StrEnum
from typing import Literal, NewType, Optional

from pydantic import BaseModel

Username = NewType("Username", str)
Password = NewType("Password", str)
HashedPassword = NewType("HashedPassword", str)
NoteID = NewType("NoteID", str)
LogID = NewType("LogID", str)


class AllowedGrandTypes(StrEnum):
    PASSWORD = "password"
    REFRESH_TOKEN = "refresh_token"


class EventTypes(StrEnum):
    LOGIN_OPERATION = "login_operation"
    NOTE_OPERATION = "note_operation"
    # Deprecated
    DEPRECATED__CS_OPERATION = "cheat_sheet_operation"
    DEPRECATED__LOGIN_OPERATION = "login_attempt"


class PasswordAuthentication(BaseModel):
    grant_type: Literal[AllowedGrandTypes.PASSWORD]
    username: Username
    password: Password


class RefreshTokenAuthentication(BaseModel):
    grant_type: Literal[AllowedGrandTypes.REFRESH_TOKEN]
    refresh_token: str


AuthenticationDetails = PasswordAuthentication | RefreshTokenAuthentication


class User(BaseModel):
    username: Username
    password: HashedPassword


class AuthToken(BaseModel):
    access_token: str
    token_type: Literal["Bearer"]
    expires_in: int
    refresh_token: str


class AccessToken(BaseModel):
    iss: str
    sub: str
    aud: list[str]
    exp: float
    iat: float


class RefreshToken(BaseModel):
    iss: str
    sub: str
    aud: list[str]
    exp: float
    iat: float


class NoteContent(BaseModel):
    subtitle: str
    content: str


class UnsavedNoteSchema(BaseModel):
    title: str
    language: Optional[str] = None
    is_published: bool = False


class UpdateNoteSchema(UnsavedNoteSchema):
    cards: Optional[list[NoteContent]] = None


class NoteSchema(UpdateNoteSchema):
    id: NoteID


class MongoInsert(BaseModel):
    id: str


class MongoUpdate(BaseModel):
    acknowledged: bool


class MongoDelete(BaseModel):
    acknowledged: bool


class MongoPagination(BaseModel):
    skip: int = 0
    limit: int = 10


class LogEntry(BaseModel):
    id: LogID
    event_type: EventTypes
    message: str
    user: Optional[str] = None
    context: dict
    timestamp: str
