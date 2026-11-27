from datetime import datetime, timedelta
from decimal import Decimal

import pytest

from src.services import storage
from src.services.accounts import account_by_id, sorted_accounts, validate_config
from src.services.balances import euros, status, to_cents


def test_configured_accounts_are_valid_and_sorted() -> None:
    validate_config()
    accounts = sorted_accounts()

    assert [account["id"] for account in accounts] == [
        "ich_giro",
        "ich_tagesgeld",
        "alt_sparkonto",
        "frau_giro",
        "gemeinsam_giro",
    ]
    assert account_by_id(accounts[0]["id"]) == accounts[0]
    assert account_by_id("does-not-exist") is None


@pytest.mark.parametrize(
    ("amount", "expected"),
    [(Decimal("12.34"), 1234), (Decimal("1.005"), 101), (Decimal("-1.005"), -101)],
)
def test_to_cents_rounds_half_up(amount: Decimal, expected: int) -> None:
    assert to_cents(amount) == expected


@pytest.mark.parametrize(
    ("cents", "expected"),
    [(123456, "1.234,56 €"), (-123456, "-1.234,56 €"), (0, "0,00 €")],
)
def test_euros_uses_german_number_format(cents: int, expected: str) -> None:
    assert euros(cents) == expected


def test_status_boundaries() -> None:
    today = datetime.now().astimezone().date()
    assert status(None, 7)["status"] == "Noch kein Eintrag"
    assert status((today - timedelta(days=6)).isoformat(), 7)["status"] == "Bald fällig"
    assert status((today - timedelta(days=7)).isoformat(), 7)["status"] == "Bald fällig"
    assert status((today - timedelta(days=8)).isoformat(), 7)["status"] == "Überfällig"


def test_storage_round_trip_and_unknown_accounts(monkeypatch: pytest.MonkeyPatch, tmp_path) -> None:
    monkeypatch.setattr(storage, "DB_PATH", tmp_path / "balances.db")
    storage.init_db()
    account_id = sorted_accounts()[0]["id"]

    storage.save_balance(account_id, 12345)
    latest = storage.latest_balances()

    assert latest[account_id]["cent"] == 12345
    history = storage.balance_history(account_id)
    assert len(history) == 1
    assert history[0]["betrag_cent"] == 12345
    assert storage.balance_history("does-not-exist") == []

    with pytest.raises(ValueError, match="Konto ist nicht"):
        storage.save_balance("does-not-exist", 100)
    with pytest.raises(ValueError, match="ganzen Cent"):
        storage.save_balance(account_id, True)
