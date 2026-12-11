import os
import sqlite3
from pathlib import Path
from datetime import datetime

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "skillgap.db"


def is_public_mode():
    """Fail closed: public mode is the default; opt into local execution explicitly."""
    if os.getenv("SKILLGAP_LOCAL_MODE", "").strip().lower() in {"1", "true", "yes"}:
        return False
    try:
        return bool(st.secrets.get("app", {}).get("public_mode", True))
    except Exception:
        return True


def get_connection():
    conn = sqlite3.connect(DB_PATH, timeout=10)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    if is_public_mode():
        st.session_state.setdefault("public_assessment_results", [])
        st.session_state.setdefault("public_code_results", [])
        return
    with get_connection() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS assessment_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT, score INTEGER, total_questions INTEGER,
            accuracy REAL, weak_concepts TEXT, attempted_at TEXT
        )""")
        conn.execute("""CREATE TABLE IF NOT EXISTS code_submissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            problem_name TEXT, status TEXT, passed_tests INTEGER,
            total_tests INTEGER, error_category TEXT, submitted_at TEXT,
            problem_concepts TEXT
        )""")
        columns = {row[1] for row in conn.execute("PRAGMA table_info(code_submissions)")}
        if "problem_concepts" not in columns:
            conn.execute("ALTER TABLE code_submissions ADD COLUMN problem_concepts TEXT")


def save_result(topic, score, total, weak_concepts):
    accuracy = (score / total * 100) if total else 0
    attempted_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    weak_text = ", ".join(weak_concepts or [])
    if is_public_mode():
        records = st.session_state.setdefault("public_assessment_results", [])
        records.insert(0, (len(records) + 1, topic, score, total, accuracy, weak_text, attempted_at))
        return
    with get_connection() as conn:
        conn.execute("""INSERT INTO assessment_results
            (topic, score, total_questions, accuracy, weak_concepts, attempted_at)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (topic, score, total, accuracy, weak_text, attempted_at))


def get_results():
    if is_public_mode():
        return list(st.session_state.setdefault("public_assessment_results", []))
    with get_connection() as conn:
        return conn.execute("SELECT * FROM assessment_results ORDER BY id DESC").fetchall()


def save_code_result(problem_name, status, passed_tests, total_tests, error_category, problem_concepts=None):
    submitted_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    concepts_text = ", ".join(problem_concepts or [])
    if is_public_mode():
        records = st.session_state.setdefault("public_code_results", [])
        records.insert(0, (len(records) + 1, problem_name, status, passed_tests,
                           total_tests, error_category, submitted_at, concepts_text))
        return
    with get_connection() as conn:
        conn.execute("""INSERT INTO code_submissions
            (problem_name, status, passed_tests, total_tests, error_category, submitted_at, problem_concepts)
            VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (problem_name, status, passed_tests, total_tests, error_category,
             submitted_at, concepts_text))


def get_code_results():
    if is_public_mode():
        return list(st.session_state.setdefault("public_code_results", []))
    with get_connection() as conn:
        return conn.execute("SELECT * FROM code_submissions ORDER BY id DESC").fetchall()
