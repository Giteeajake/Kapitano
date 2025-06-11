import sqlite3
import os
import json
from typing import List, Dict, Optional
from datetime import datetime, timedelta
from .paths_config import LOGBOOK_DB_PATH


def __connect():
    return sqlite3.connect(LOGBOOK_DB_PATH)


def __initialize_logbook_db():
    if not os.path.exists(LOGBOOK_DB_PATH):
        with __connect() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS logbook (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    hostile_count INTEGER NOT NULL,
                    hostile_list TEXT,
                    scan_target TEXT,
                    engine TEXT,
                    db_version TEXT,
                    db_date TEXT,
                    duration REAL,
                    notes TEXT
                )
                """
            )
            conn.commit()


def _delete_logbook_db():
    if os.path.exists(LOGBOOK_DB_PATH):
        os.remove(LOGBOOK_DB_PATH)


def add_logbook_entry(
    hostile_count: int,
    hostile_list: Optional[list] = None,
    scan_target: Optional[str] = None,
    engine: Optional[str] = None,
    db_version: Optional[str] = None,
    db_date: Optional[str] = None,
    duration: Optional[float] = None,
    notes: Optional[str] = None,
):
    timestamp = datetime.now().isoformat()
    hostile_list_json = json.dumps(hostile_list) if hostile_list is not None else None

    with __connect() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO logbook (
                timestamp, hostile_count, hostile_list, scan_target,
                engine, db_version, db_date, duration, notes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                timestamp,
                hostile_count,
                hostile_list_json,
                scan_target,
                engine,
                db_version,
                db_date,
                duration,
                notes,
            ),
        )
        conn.commit()


def get_logbook_entries(limit: int = 10) -> List[Dict]:
    with __connect() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT timestamp, hostile_count, hostile_list, scan_target,
                   engine, db_version, db_date, duration, notes
            FROM logbook
            ORDER BY timestamp DESC
            LIMIT ?
            """,
            (limit,),
        )
        rows = cursor.fetchall()

    entries = []
    for row in rows:
        entries.append({
            "timestamp": datetime.fromisoformat(row[0]).strftime("%c"),
            "hostile_count": row[1],
            "hostile_list": json.loads(row[2]) if row[2] else None,
            "scan_target": row[3],  # TODO: Reserved for future implementation
            "engine": row[4],
            "db_version": row[5],
            "db_date": row[6],
            "duration": str(timedelta(seconds=row[7])),
            "notes": row[8],  # TODO: Reserved for future implementation
        })
    return entries


def clear_logbook():
    with __connect() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM logbook")
        conn.commit()


# Automatically initialize DB when imported
__initialize_logbook_db()

