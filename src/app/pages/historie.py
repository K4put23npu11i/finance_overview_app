import pandas as pd
import streamlit as st

from config.config import PERSONEN
from services.accounts import sorted_accounts
from services.balances import euros
from services.storage import balance_history

st.title("Kontostand-Historie")
st.caption("Alle historisierten Kontenstände bleiben erhalten, auch für inzwischen deaktivierte Konten.")
accounts = sorted_accounts()
if not accounts:
    st.info("Es sind keine Konten konfiguriert.")
    st.stop()

selected_id = st.selectbox(
    "Konto wählen",
    [a["id"] for a in accounts],
    format_func=lambda i: next(f"{PERSONEN[a['person']]} · {a['typ']} · {a['name']}" for a in accounts if a["id"] == i),
)
items = balance_history(selected_id)
if not items:
    st.info("Für dieses Konto wurde noch kein Stand gespeichert.")
else:
    df = pd.DataFrame(items)
    df["Datum"] = pd.to_datetime(df["erfasst_am"])
    df["Kontostand (€)"] = df["betrag_cent"] / 100
    st.line_chart(df.set_index("Datum")[["Kontostand (€)"]])
    st.dataframe(
        pd.DataFrame(
            {
                "Erfasst am": df["Datum"].dt.strftime("%d.%m.%Y %H:%M:%S"),
                "Kontostand": [euros(c) for c in df["betrag_cent"]],
            }
        ).iloc[::-1],
        hide_index=True,
        width="stretch",
    )
