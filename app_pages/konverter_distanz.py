import streamlit as st

st.title("Distanz-Konverter")
st.caption("Umrechnung zwischen metrischen und imperialen Distanzen.")

# Konvertierungsrichung
richtung = st.segmented_control(
    "Konvertierungsrichtung",
    ["ft → m", "m → ft"],
    default="ft → m",
    label_visibility="collapsed"
)

# Eingabe, Berechnung und Ausgabe
with st.container(border=True):
    col1, col2 = st.columns(2, vertical_alignment="center")

    if richtung == "ft → m":
        with col1:
            feet = st.number_input(
                "Feet (ft)", value=100.0, step=10.0, format="%.1f"
            )
        with col2:
            st.metric("Meter (m)", f"{feet * 0.3048:.1f} m")

    else:
        with col1:
            meter = st.number_input(
                "Meter (m)", value=10.0, step=1.0, format="%.1f"
            )
        with col2:
            st.metric("Feet (ft)", f"{meter / 0.3048:.1f} ft")

# Angabe Umrechnungsformeln
with st.expander("Umrechnungsformeln"):
    st.caption("Feet → Meter")
    st.latex(
        r"\mathsf{d_{m} = d_{ft} \cdot 0.3048}"
    )

    st.caption("Meter → Feet")
    st.latex(
        r"\mathsf{d_{ft} = \frac{d_{m}}{0.3048}}"
    )





