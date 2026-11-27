# app.py
import streamlit as st

from services.accounts import validate_config
from services.storage import init_db

st.set_page_config(page_title="Unsere Finanzen", page_icon="💶", layout="wide")
validate_config()
init_db()

navigation = st.navigation(
    [
        st.Page("app/pages/dashboard.py", title="Übersicht", icon="📊", default=True),
        st.Page("app/pages/kontostaende.py", title="Kontostände erfassen", icon="💶"),
        st.Page("app/pages/historie.py", title="Kontostand-Historie", icon="📈"),
        st.Page("app/pages/ausblick.py", title="Spätere Erweiterungen", icon="🗓️"),
    ]
)
navigation.run()
