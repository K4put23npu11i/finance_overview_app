from decimal import Decimal

import streamlit as st

from config.config import PERSONEN
from services.balances import all_accounts_with_balances, euros, to_cents
from services.storage import save_balance

st.title("Kontostände erfassen")
st.caption("Jede Speicherung legt einen neuen, datierten Eintrag an, auch bei unverändertem Kontostand.")
accounts = all_accounts_with_balances()
if not accounts:
    st.info("Keine Konten verfügbar. Bitte config.py prüfen.")
    st.stop()

for person_id, person_name in PERSONEN.items():
    person_accounts = [k for k in accounts if k["person"] == person_id]
    if not person_accounts:
        continue
    st.subheader(person_name)
    for k in person_accounts:
        with st.container(border=True):
            title = f"{k['typ']} · {k['name']}"
            st.markdown(f"**{title}** · {k['ampel']} {k['status']}")
            st.caption(
                f"Letzter Wert: {euros(k['cent'])} · Letzte Eingabe: "
                f"{k['datum'][:16].replace('T', ' ') if k['datum'] else 'Noch nie'} · "
                f"Aktualisierung alle {k['intervall_tage']} Tage"
            )
            if not k["aktiv"]:
                st.warning(
                    "Deaktiviertes Konto mit Restguthaben: Kann auf 0 € gesetzt werden, danach wird es ausgeblendet."
                )
            with st.form(f"form_{k['id']}"):
                amount = st.number_input(
                    "Neuer Kontostand (€)",
                    value=float(Decimal(k["cent"]) / 100),
                    min_value=None,
                    step=0.01,
                    format="%.2f",
                    key=f"input_{k['id']}",
                )
                submitted = st.form_submit_button("Kontostand speichern")
                if submitted:
                    cents = to_cents(amount)
                    if not k["aktiv"] and cents != 0:
                        st.error(
                            "Bei einem deaktivierten Konto ist nur das Setzen auf 0 € zulässig. "
                            "Für andere Änderungen zuerst in config.py aktivieren."
                        )
                    else:
                        save_balance(k["id"], cents)
                        st.success("Kontostand mit aktuellem Datum gespeichert.")
                        st.rerun()
