"""
Tests for RecordStore. Each test uses a temporary database, never the real one.
"""

import pandas as pd
import pytest

from app_model.record_store import RecordStore


@pytest.fixture
def store(tmp_path):
    """Make a small temporary database with 3 rows, and give a RecordStore for it."""
    db_file = tmp_path / "test.db"
    s = RecordStore(db_file)
    df = pd.DataFrame({
        "place": ["Alaska", "Chile", "Alaska coast"],
        "mag": [4.5, 3.2, 5.1],
    })
    df.to_sql("records", s.conn, if_exists="replace", index=False)
    yield s
    s.close()


def test_count_returns_number_of_rows(store):
    assert store.count() == 3


def test_columns_lists_column_names(store):
    assert store.columns() == ["place", "mag"]


def test_search_finds_matching_rows(store):
    result = store.search("place", "Alaska")
    assert len(result) == 2


def test_search_unknown_column_is_rejected(store):
    with pytest.raises(ValueError):
        store.search("nonsense", "x")


def test_add_inserts_a_row(store):
    store.add({"place": "Peru", "mag": 6.0})
    assert store.count() == 4


def test_update_changes_one_row_only(store):
    changed = store.update(1, "place", "Changed")
    assert changed == 1
    assert (store.all()["place"] == "Changed").sum() == 1


def test_update_missing_row_changes_nothing(store):
    assert store.update(999, "place", "X") == 0


def test_delete_removes_exactly_one_row(store):
    assert store.delete(1) == 1
    assert store.count() == 2
