"""
Tests for users.py: hashing, register and login. Each test uses an in-memory database.
"""

import sqlite3

import pytest

from app_model.schema import create_user_table
from app_model.users import (
    generate_hash,
    get_user,
    is_valid_hash,
    login_user,
    register_user,
)


@pytest.fixture
def conn():
    """A throwaway in-memory database with an empty users table."""
    connection = sqlite3.connect(":memory:")
    create_user_table(connection)
    yield connection
    connection.close()


def test_hash_is_not_the_plain_password():
    assert generate_hash("password123") != "password123"


def test_same_password_gives_different_hashes_because_of_salt():
    assert generate_hash("password123") != generate_hash("password123")


def test_checkpw_accepts_right_and_rejects_wrong_password():
    hashed = generate_hash("password123")
    assert is_valid_hash("password123", hashed) is True
    assert is_valid_hash("wrongpassword", hashed) is False


def test_register_succeeds_and_stores_a_hash_not_the_password(conn):
    ok, _ = register_user(conn, "ritesh", "password123")
    assert ok is True
    stored = get_user(conn, "ritesh")[2]
    assert stored != "password123"


def test_register_short_password_is_refused(conn):
    ok, message = register_user(conn, "ritesh", "abc")
    assert ok is False
    assert "8 characters" in message


def test_register_duplicate_username_is_refused(conn):
    register_user(conn, "ritesh", "password123")
    ok, message = register_user(conn, "RITESH", "password123")   # NOCASE: same user
    assert ok is False
    assert "taken" in message


def test_register_empty_username_is_refused(conn):
    ok, _ = register_user(conn, "   ", "password123")
    assert ok is False


def test_login_with_correct_password_works(conn):
    register_user(conn, "ritesh", "password123")
    ok, _ = login_user(conn, "ritesh", "password123")
    assert ok is True


def test_login_with_wrong_password_is_refused(conn):
    register_user(conn, "ritesh", "password123")
    ok, _ = login_user(conn, "ritesh", "wrongpassword")
    assert ok is False


def test_login_unknown_user_gives_same_message_as_wrong_password(conn):
    register_user(conn, "ritesh", "password123")
    _, wrong_password_msg = login_user(conn, "ritesh", "wrongpassword")
    _, unknown_user_msg = login_user(conn, "nobody", "password123")
    assert wrong_password_msg == unknown_user_msg
