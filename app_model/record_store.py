"""
record_store.py - Week 12: a class that wraps the records table.
The object keeps the database connection, so methods do not need conn passed in.
"""

import pandas as pd

from app_model.db import connect_database

TABLE = "records"


class RecordStore:
    """Reads and changes rows in the records table."""

    def __init__(self, path=None):
        # the connection is created once and stored inside the object
        self.conn = connect_database(path) if path else connect_database()

    def columns(self):
        """The column names of the records table."""
        cur = self.conn.cursor()
        cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")
        return [column[0] for column in cur.description]

    def _check_column(self, column):
        """A ? can protect a value but not a column NAME, so names are checked."""
        if column not in self.columns():
            raise ValueError(f"Unknown column: {column}")

    def all(self):
        """Every row, as a table, with a row_id column at the front."""
        return pd.read_sql(f"SELECT rowid AS row_id, * FROM {TABLE}", self.conn)

    def count(self):
        cur = self.conn.cursor()
        cur.execute(f"SELECT COUNT(*) FROM {TABLE}")
        return cur.fetchone()[0]

    def search(self, column, text):
        """Rows where a column contains some text."""
        self._check_column(column)
        sql = f"SELECT rowid AS row_id, * FROM {TABLE} WHERE {column} LIKE ?"
        return pd.read_sql(sql, self.conn, params=(f"%{text}%",))

    def add(self, values):
        """INSERT one row. 'values' is a dictionary {column: value}."""
        for column in values:
            self._check_column(column)
        names = ", ".join(values)
        marks = ", ".join("?" for _ in values)
        cur = self.conn.cursor()
        cur.execute(f"INSERT INTO {TABLE} ({names}) VALUES ({marks})", tuple(values.values()))
        self.conn.commit()

    def update(self, row_id, column, value):
        """UPDATE one value in one row. Returns how many rows changed."""
        self._check_column(column)
        cur = self.conn.cursor()
        cur.execute(f"UPDATE {TABLE} SET {column} = ? WHERE rowid = ?", (value, row_id))
        self.conn.commit()
        return cur.rowcount

    def delete(self, row_id):
        """DELETE one row. Returns how many rows were deleted."""
        cur = self.conn.cursor()
        cur.execute(f"DELETE FROM {TABLE} WHERE rowid = ?", (row_id,))
        self.conn.commit()
        return cur.rowcount

    def close(self):
        self.conn.close()
