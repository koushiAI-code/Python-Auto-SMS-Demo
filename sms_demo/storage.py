import sqlite3
from pathlib import Path


class SQLiteSendStore:
    """ثبت کلیدهای ارسال برای جلوگیری از ارسال دوباره یک رویداد."""

    def __init__(self, database_path: str):
        self.database_path = database_path
        Path(database_path).parent.mkdir(parents=True, exist_ok=True) if str(Path(database_path).parent) not in {"", "."} else None
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS sms_events (
                    event_id TEXT PRIMARY KEY,
                    status TEXT NOT NULL,
                    provider_reference TEXT,
                    error_message TEXT,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def exists(self, event_id: str) -> bool:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT 1 FROM sms_events WHERE event_id = ?",
                (event_id,)
            ).fetchone()
        return row is not None

    def save(self, event_id: str, status: str, provider_reference=None, error_message=None):
        with self._connect() as conn:
            conn.execute("""
                INSERT OR IGNORE INTO sms_events
                (event_id, status, provider_reference, error_message)
                VALUES (?, ?, ?, ?)
            """, (event_id, status, provider_reference, error_message))

    def _connect(self):
        return sqlite3.connect(self.database_path)
