import pytest
import os
import jwt

from datetime import datetime, timezone
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials
from helpers.authentication import Authentication, get_username_from_token
from schemas import Password, Username


authentication = Authentication()


@pytest.fixture
def auth():
    # Use a hard‑coded secret so the test is deterministic
    os.environ["JWT_SECRET"] = "test-secret"
    os.environ["JWT_ISSUER"] = "test-issuer"
    os.environ["JWT_AUDIENCE"] = "test-audience"
    return Authentication()


@pytest.mark.parametrize(
    "password",
    [Password("uhhs6hsbja"), Password("AHg%&JNhsjkdnh&89sh"), Password("7262hskdd")],
)
def test_hash_and_verify_password(password: Password) -> None:
    hashed_password = authentication.hash_password(password)

    assert authentication.verify_password(password, hashed_password) is True


@pytest.mark.parametrize(
    "username",
    [Username("new0user"), Username("user@name.com"), Username("test56@user.com")],
)
def test_encode_and_decode_jwt(username: Username) -> None:
    jwt = authentication.encode_jwt(username)
    decoded_jwt = authentication.decode_jwt(jwt.access_token)

    assert decoded_jwt == username


@pytest.mark.parametrize(
    "expected_username",
    [Username("new0user"), Username("user@name.com"), Username("test56@user.com")],
)
def test_get_username_from_token(expected_username: Username) -> None:
    jwt = authentication.encode_jwt(expected_username)
    decoded_username = get_username_from_token(
        authentication=authentication, refresh_token=jwt.access_token
    )

    assert decoded_username == expected_username


def test_get_username_from_token_invalid(auth, caplog):
    def bad_decode(_):
        raise RuntimeError("boom")

    auth.decode_jwt = bad_decode

    with pytest.raises(HTTPException) as exc:
        get_username_from_token(auth, "irrelevant")

    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid token"


def test_decode_jwt_valid_token(auth):
    payload = {
        "iss": auth.issuer,
        "sub": "alice",
        "aud": [auth.audience],
        "exp": datetime.now(timezone.utc).timestamp() + 3600,
        "iat": datetime.now(timezone.utc).timestamp(),
    }
    token = jwt.encode(payload, auth.secret_key, algorithm=auth.algorithm)

    assert auth.decode_jwt(token) == "alice"


def test_decode_jwt_expired(auth):
    payload = {
        "iss": auth.issuer,
        "sub": "bob",
        "aud": [auth.audience],
        "exp": datetime.now(timezone.utc).timestamp() - 10,  # 10 s ago
        "iat": datetime.now(timezone.utc).timestamp() - 3600,
    }
    token = jwt.encode(payload, auth.secret_key, algorithm=auth.algorithm)

    with pytest.raises(HTTPException) as exc:
        auth.decode_jwt(token)

    assert exc.value.status_code == 401
    assert exc.value.detail == "Signature expired"


def test_decode_jwt_invalid(auth):
    token = "not.a.valid.jwt"

    with pytest.raises(HTTPException) as exc:
        auth.decode_jwt(token)

    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid token"


def test_auth_wrapper_success(auth):
    payload = {
        "iss": auth.issuer,
        "sub": "carol",
        "aud": [auth.audience],
        "exp": datetime.now(timezone.utc).timestamp() + 3600,
        "iat": datetime.now(timezone.utc).timestamp(),
    }
    token = jwt.encode(payload, auth.secret_key, algorithm=auth.algorithm)
    cred = HTTPAuthorizationCredentials(scheme="Bearer", credentials=token)

    assert auth.auth_wrapper(cred) == "carol"


def test_auth_wrapper_invalid(auth):
    cred = HTTPAuthorizationCredentials(scheme="Bearer", credentials="bad.token")

    with pytest.raises(HTTPException):
        auth.auth_wrapper(cred)


def test_optional_auth_wrapper_with_credentials(auth):
    payload = {
        "iss": auth.issuer,
        "sub": "dave",
        "aud": [auth.audience],
        "exp": datetime.now(timezone.utc).timestamp() + 3600,
        "iat": datetime.now(timezone.utc).timestamp(),
    }
    token = jwt.encode(payload, auth.secret_key, algorithm=auth.algorithm)
    cred = HTTPAuthorizationCredentials(scheme="Bearer", credentials=token)

    assert auth.optional_auth_wrapper(cred) == "dave"


def test_optional_auth_wrapper_no_credentials(auth):
    # Passing None mimics the “auto_error=False” behaviour
    assert auth.optional_auth_wrapper(None) is None

    # Passing an empty credentials string also yields None
    empty_cred = HTTPAuthorizationCredentials(scheme="Bearer", credentials="")
    assert auth.optional_auth_wrapper(empty_cred) is None
