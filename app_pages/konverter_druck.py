import streamlit as st

st.title("Druck-Konverter")
st.caption("Umrechnung zwischen metrischen und imperialen Drücken.")

# Konvertierungsrichtung
richtung = st.segmented_control(
    "Konvertierungsrichtung",
    ["psi → bar", "bar → psi"],
    default="psi → bar",
    required=True,
    label_visibility="collapsed"
)

# Umrechnungsfaktor
faktor = 0.06894757293168

# Eingabe, Berechnung und Ausgabe
with st.container(border=True):
    col1, col2 = st.columns(2, vertical_alignment="center")

    if richtung == "psi → bar":
        with col1:
            psi = st.number_input(
                "psi",
                value=3000,
                step=100,
                key="druck_psi"
            )
        with col2:
            st.metric("bar", f"{psi * faktor:.0f} bar")

    else:
        with col1:
            bar = st.number_input(
                "bar",
                value=200,
                step=10,
                key="druck_bar"
            )
        with col2:
            st.metric("psi", f"{bar / faktor:.0f} psi")

# Angabe Umrechnungsformeln
with st.expander("Umrechnungsformeln"):
    st.caption("psi → bar")
    st.latex(
        r"\mathsf{p_{bar} \approx p_{psi} \cdot 0.06894757293168}"
    )

    st.caption("bar → psi")
    st.latex(
        r"\mathsf{p_{psi} \approx \frac{p_{bar}}{0.06894757293168}}"
    )