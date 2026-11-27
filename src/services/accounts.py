"""Prüfung und Sortierung der konfigurierten Konten."""

from config.config import KONTEN, KONTOTYPEN, PERSONEN, AccountConfig


def validate_config() -> None:
    ids: list[str] = []
    for k in KONTEN:
        if not isinstance(k["id"], str) or not k["id"].strip():
            raise ValueError("Jedes Konto benötigt eine nicht-leere String-ID")
        ids.append(k["id"])
        if not isinstance(k["name"], str) or not k["name"].strip():
            raise ValueError(f"Konto {k['id']} benötigt einen Namen")
        if k["person"] not in PERSONEN:
            raise ValueError(f"Unbekannte Person bei Konto {k['id']}")
        if k["typ"] not in KONTOTYPEN:
            raise ValueError(f"Unbekannter Kontotyp bei Konto {k['id']}")
        if type(k["aktiv"]) is not bool:
            raise ValueError(f"aktiv muss True oder False sein: {k['id']}")
        if type(k["intervall_tage"]) is not int or k["intervall_tage"] < 1:
            raise ValueError(f"Ungültiges Aktualisierungsintervall: {k['id']}")
    if len(set(ids)) != len(ids):
        raise ValueError("Doppelte Konto-ID in config.py")


def sort_key(k: AccountConfig) -> tuple[int, int, str, str]:
    return (list(PERSONEN).index(k["person"]), KONTOTYPEN.index(k["typ"]), k["name"].casefold(), k["id"])


def sorted_accounts() -> list[AccountConfig]:
    return sorted(KONTEN, key=sort_key)


def account_by_id(account_id: str) -> AccountConfig | None:
    return next((k for k in KONTEN if k["id"] == account_id), None)
