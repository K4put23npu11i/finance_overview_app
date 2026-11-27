"""SQLite: historisierte Kontostand-Messungen, ohne automatische Buchungen."""

import os
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from typing import TypedDict

from services.accounts import account_by_id


class BalanceEntry(TypedDict):
    """Letzter oder historischer Kontostand mit Erfassungszeitpunkt."""

    cent: int
    datum: str


DB_PATH = Path(os.environ.get("FINANZ_DB_PATH", str(Path(__file__).resolve().parents[1] / "data" / "finanzen.db")))


@contextmanager
def connection() -> Iterator[sqlite3.Connection]:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH, timeout=15)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA busy_timeout = 15000")
    try:
        yield con
        con.commit()
    finally:
        con.close()


def init_db() -> None:
    with connection() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS kontostaende (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            konto_id TEXT NOT NULL,
            betrag_cent INTEGER NOT NULL,
            erfasst_am TEXT NOT NULL
        )""")
        con.execute("CREATE INDEX IF NOT EXISTS idx_konto_stand ON kontostaende(konto_id, erfasst_am DESC, id DESC)")


def save_balance(account_id: str, cents: int) -> None:
    # Zusätzliche Serverprüfung: niemals unbekannte Konten akzeptieren.
    if account_by_id(account_id) is None:
        raise ValueError("Konto ist nicht in config.py hinterlegt")
    if not isinstance(cents, int) or isinstance(cents, bool):
        raise ValueError("Betrag muss in ganzen Cent angegeben werden")
    with connection() as con:
        con.execute(
            "INSERT INTO kontostaende(konto_id, betrag_cent, erfasst_am) VALUES (?, ?, ?)",
            (account_id, cents, datetime.now().astimezone().isoformat(timespec="seconds")),
        )


def latest_balances() -> dict[str, BalanceEntry]:
    with connection() as con:
        rows = con.execute("""
            SELECT konto_id, betrag_cent, erfasst_am FROM (
                SELECT konto_id, betrag_cent, erfasst_am,
                       ROW_NUMBER() OVER (PARTITION BY konto_id ORDER BY erfasst_am DESC, id DESC) AS rn
                FROM kontostaende
            ) WHERE rn = 1
        """).fetchall()
    return {r["konto_id"]: {"cent": r["betrag_cent"], "datum": r["erfasst_am"]} for r in rows}


def balance_history(account_id: str) -> list[dict[str, int | str]]:
    if account_by_id(account_id) is None:
        return []
    with connection() as con:
        rows = con.execute(
            "SELECT betrag_cent, erfasst_am FROM kontostaende WHERE konto_id = ? ORDER BY erfasst_am, id",
            (account_id,),
        ).fetchall()
    return [dict(r) for r in rows]
