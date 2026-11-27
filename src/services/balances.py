"""Anzeige, Frische-Ampel und Ausgabeformate."""

from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal
from typing import TypedDict

from config.config import AccountConfig
from services.accounts import sorted_accounts
from services.storage import latest_balances


class AccountBalance(AccountConfig):
    """Kontokonfiguration ergänzt um den zuletzt erfassten Kontostand."""

    cent: int
    datum: str | None
    ampel: str
    status: str
    alter_tage: int | None


class Status(TypedDict):
    """Statusangaben für eine letzte Kontostand-Erfassung."""

    ampel: str
    status: str
    alter_tage: int | None


def euros(cents: int) -> str:
    value = f"{Decimal(cents) / 100:,.2f}"
    return value.replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def to_cents(amount: int | float | Decimal) -> int:
    return int((Decimal(str(amount)) * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def status(last_date: str | None, interval_days: int) -> Status:
    if not last_date:
        return {"ampel": "🔴", "status": "Noch kein Eintrag", "alter_tage": None}
    last = datetime.fromisoformat(last_date)
    age_days = max(0, (datetime.now().astimezone().date() - last.date()).days)
    if age_days > interval_days:
        label = "Überfällig"
        icon = "🔴"
    elif age_days >= 0.8 * interval_days:
        label = "Bald fällig"
        icon = "🟡"
    else:
        label = "Aktuell"
        icon = "🟢"
    return {"ampel": icon, "status": label, "alter_tage": age_days}


def all_accounts_with_balances() -> list[AccountBalance]:
    latest = latest_balances()
    result: list[AccountBalance] = []
    for a in sorted_accounts():
        entry = latest.get(a["id"])
        cents = entry["cent"] if entry else 0
        # Deaktivierte Konten nur mit nicht-null Saldo anzeigen.
        if not a["aktiv"] and cents == 0:
            continue
        account_status = status(entry["datum"] if entry else None, a["intervall_tage"])
        result.append(
            {
                **a,
                "cent": cents,
                "datum": entry["datum"] if entry else None,
                **account_status,
            }
        )
    return result
