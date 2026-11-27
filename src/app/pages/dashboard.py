import pandas as pd
import streamlit as st

from config.config import PERSONEN
from services.balances import all_accounts_with_balances, euros

st.title("Unsere Finanzen")
st.caption("Aktuelle manuell erfasste Kontostände · Sortierung: Person → Kontotyp → Kontoname")
accounts = all_accounts_with_balances()

if not accounts:
    st.info("Es gibt noch keine sichtbaren Konten. Bitte prüfe die Konfiguration.")
    st.stop()

total = sum(k["cent"] for k in accounts)
a, b, c, d = st.columns(4)
a.metric("Gesamtsumme", euros(total))
b.metric("Sichtbare Konten", len(accounts))
c.metric("Aktuell", sum(k["status"] == "Aktuell" for k in accounts))
d.metric("Zu prüfen", sum(k["status"] != "Aktuell" for k in accounts))

st.subheader("Alle Konten")
rows = []
for k in accounts:
    date = pd.to_datetime(k["datum"]).strftime("%d.%m.%Y %H:%M") if k["datum"] else "Noch nie"
    rows.append(
        {
            "Person": PERSONEN[k["person"]],
            "Kontotyp": k["typ"],
            "Konto": k["name"],
            "Kontostand": euros(k["cent"]),
            "Letzte Eingabe": date,
            "Ampel": f"{k['ampel']} {k['status']}",
            "Aktiv": "Ja" if k["aktiv"] else "Nein (Restbetrag)",
        }
    )
st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
st.caption(
    "🟢 Aktuell · 🟡 ab 80 % des Intervalls · 🔴 überfällig oder noch nie erfasst. "
    "Deaktivierte Konten mit 0 € bleiben verborgen."
)

st.subheader("Verteilung")
nonzero = [k for k in accounts if k["cent"] != 0]
if nonzero:
    chart_df = pd.DataFrame(
        [
            {"Konto": f"{PERSONEN[k['person']]} · {k['name']} ({k['id']})", "Betrag in €": k["cent"] / 100}
            for k in nonzero
        ]
    )
    st.bar_chart(chart_df.set_index("Konto"), horizontal=True, x_label="Euro")
    st.caption("Positive Werte sind Guthaben, negative Werte sind Schulden. Eine Balkengrafik bildet beide korrekt ab.")
else:
    st.info("Für die Verteilung sind noch keine Beträge ungleich 0 € vorhanden.")

st.divider()
st.subheader("Meine individuelle Summe")
persons = st.multiselect(
    "Nach Kontoinhaber filtern", options=list(PERSONEN), default=list(PERSONEN), format_func=lambda p: PERSONEN[p]
)
choices = [k for k in accounts if k["person"] in persons]
choice_ids = [k["id"] for k in choices]
# Auswahl je Browser-Sitzung; bei einer Änderung des Personenfilters sicher auf gültige IDs reduzieren.
if "auswahl_konten" not in st.session_state:
    st.session_state.auswahl_konten = choice_ids.copy()
st.session_state.auswahl_konten = [i for i in st.session_state.auswahl_konten if i in choice_ids]
chosen_ids = st.multiselect(
    "Konten für die Teilsumme auswählen",
    options=choice_ids,
    format_func=lambda i: next(f"{PERSONEN[k['person']]} · {k['typ']} · {k['name']}" for k in choices if k["id"] == i),
    key="auswahl_konten",
)
selected = [k for k in choices if k["id"] in chosen_ids]
st.metric("Summe der Auswahl", euros(sum(k["cent"] for k in selected)))
st.caption(f"{len(selected)} von {len(choices)} auswählbaren Konten berücksichtigt. Änderungen wirken sofort.")
if st.button("Alle aktuell auswählbaren Konten auswählen"):
    st.session_state.auswahl_konten = choice_ids.copy()
    st.rerun()
