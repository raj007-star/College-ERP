import os
import sqlite3
from typing import Any, Dict, List, Tuple

import streamlit as st

from data_models import MissingPerson, dict_to_missing_person
import match_algo


DATA_DIR = os.getenv("APP_DATA_DIR", os.path.join(os.path.dirname(__file__), "data"))
DB_PATH = os.path.join(DATA_DIR, "app.db")


@st.cache_resource(show_spinner=False)
def get_connection() -> sqlite3.Connection:
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS missing_persons (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER,
            description TEXT,
            image_path TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    conn.commit()


def add_missing_person(name: str, age: int | None, description: str, image_path: str | None) -> int:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO missing_persons (name, age, description, image_path)
        VALUES (?, ?, ?, ?)
        """,
        (name, age, description, image_path),
    )
    conn.commit()
    return int(cur.lastrowid)


def get_missing_person_by_id(person_id: int) -> MissingPerson | None:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM missing_persons WHERE id = ?", (person_id,))
    row = cur.fetchone()
    if not row:
        return None
    return dict_to_missing_person(dict(row))


def count_missing_persons() -> int:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS cnt FROM missing_persons")
    row = cur.fetchone()
    return int(row[0] if row else 0)


def get_all_missing_persons(offset: int = 0, limit: int = 100) -> List[MissingPerson]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM missing_persons ORDER BY created_at DESC, id DESC LIMIT ? OFFSET ?",
        (limit, offset),
    )
    rows = cur.fetchall()
    return [dict_to_missing_person(dict(r)) for r in rows]


def get_all_missing_persons_unpaged() -> List[MissingPerson]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM missing_persons ORDER BY created_at DESC, id DESC")
    rows = cur.fetchall()
    return [dict_to_missing_person(dict(r)) for r in rows]


def search_missing_persons(keyword_query: str, limit: int = 100) -> List[Tuple[MissingPerson, int]]:
    """Return persons with a positive keyword score, sorted by score desc.

    For MVP, the score is the count of distinct keywords that appear in name or description (case-insensitive).
    """
    keywords = match_algo.normalize_and_tokenize_keywords(keyword_query)
    if not keywords:
        return []

    persons = get_all_missing_persons_unpaged()
    results: List[Tuple[MissingPerson, int]] = []
    for person in persons:
        score = match_algo.score_person_by_keywords(person, keywords)
        if score > 0:
            results.append((person, score))

    results.sort(key=lambda t: t[1], reverse=True)
    return results[:limit]