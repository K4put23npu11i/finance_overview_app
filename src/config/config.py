"""Hier werden Personen und Konten gepflegt. IDs nach dem ersten Start nicht ändern."""

from typing import TypedDict


class AccountConfig(TypedDict):
    """Definition eines Kontos in der statischen Anwendungskonfiguration."""

    id: str
    name: str
    person: str
    typ: str
    aktiv: bool
    intervall_tage: int


PERSONEN = {
    "ich": "Ich",
    "frau": "Meine Frau",
    "gemeinsam": "Gemeinsam",
}

KONTOTYPEN = ["Girokonto", "Tagesgeld", "Sparkonto", "Bargeld", "Depot", "Sonstiges"]

# Intervall in Tagen, nach dem der Kontostand überprüft werden soll.
# inactive + Kontostand 0: wird nicht angezeigt; inactive + Restbetrag: bleibt sichtbar.
KONTEN: list[AccountConfig] = [
    {
        "id": "ich_giro",
        "name": "Mein Girokonto",
        "person": "ich",
        "typ": "Girokonto",
        "aktiv": True,
        "intervall_tage": 7,
    },
    {
        "id": "ich_tagesgeld",
        "name": "Mein Tagesgeld",
        "person": "ich",
        "typ": "Tagesgeld",
        "aktiv": True,
        "intervall_tage": 30,
    },
    {
        "id": "frau_giro",
        "name": "Girokonto meiner Frau",
        "person": "frau",
        "typ": "Girokonto",
        "aktiv": True,
        "intervall_tage": 7,
    },
    {
        "id": "gemeinsam_giro",
        "name": "Gemeinschaftskonto",
        "person": "gemeinsam",
        "typ": "Girokonto",
        "aktiv": True,
        "intervall_tage": 7,
    },
    {
        "id": "alt_sparkonto",
        "name": "Altes Sparkonto",
        "person": "ich",
        "typ": "Sparkonto",
        "aktiv": False,
        "intervall_tage": 30,
    },
]
