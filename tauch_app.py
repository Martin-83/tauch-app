import streamlit as st

page = st.navigation(
    [
        st.Page("app_pages/converter.py", title="Konverter"),
        st.Page("app_pages/ausbildung.py", title="Ausbildung"),
    ]
)
page.run()