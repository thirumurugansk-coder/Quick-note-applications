from datetime import datetime, timezone
from flask import Flask, jsonify, render_template, request
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "notes.db"

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False


def get_db_connection():
    """Open a SQLite connection and return rows as dictionary-like objects."""
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create the notes table when the application starts."""
    with get_db_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        connection.commit()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/notes")
def get_notes():
    """Return all saved notes, newest first."""
    with get_db_connection() as connection:
        rows = connection.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()

    return jsonify([
        {"id": row["id"], "text": row["text"], "created_at": row["created_at"]}
        for row in rows
    ])


@app.post("/notes")
def create_note():
    """Validate and save a note. Validation is performed on the server."""
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Send a valid JSON object."}), 400

    note_text = data.get("text")
    if not isinstance(note_text, str) or not note_text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    note_text = note_text.strip()
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    with get_db_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (note_text, created_at)
        )
        connection.commit()
        note_id = cursor.lastrowid

    return jsonify({
        "id": note_id,
        "text": note_text,
        "created_at": created_at
    }), 201


@app.errorhandler(404)
def not_found(_error):
    return jsonify({"error": "The requested resource was not found."}), 404


if __name__ == "__main__":
    initialize_database()
    app.run(host="127.0.0.1", port=5000, debug=True)
