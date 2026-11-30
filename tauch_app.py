import streamlit as st

navigation = st.navigation({
    "": [
        st.Page("app_pages/hello.py", title="Begrüssung", icon="👋"),
    ],
    "Konverter": [
        st.Page("app_pages/konverter_distanz.py", title="Distanzen"),
        st.Page("app_pages/konverter_temperatur.py", title="Temperaturen"),
        st.Page("app_pages/konverter_druck.py", title="Drücke")
    ],
    "Gase": [
        st.Page("app_pages/gasdaten.py", title="Gasdaten"),
    ]
})

navigation.run()