import streamlit as st

st.title("Temperatur-Konverter")
st.caption("Umrechnung zwischen metrischen und imperialen Temperaturen.")

# Konvertierungsrichtung
richtung = st.segmented_control(
    "Konvertierungsrichtung",
    ["°F → °C", "°C → °F"],
    default="°F → °C",
    required=True,
    label_visibility="collapsed"
)

# Eingabe, Berechnung und Ausgabe
with st.container(border=True):
    col1, col2 = st.columns(2, vertical_alignment="center")

    if richtung == "°F → °C":
        with col1:
            f = st.number_input(
                "Fahrenheit",
                value=69.0,
                step=1.0,
                format="%.1f",
                key="temperatur_fahrenheit"
            )
        with col2:
            st.metric("Celsius", f"{(f - 32) * 5 / 9:.1f} °C")

    else:
        with col1:
            c = st.number_input(
                "Celsius",
                value=21.0,
                step=1.0,
                format="%.1f",
                key="temperatur_celsius"
            )
        with col2:
            st.metric("Fahrenheit", f"{c * 9 / 5 + 32:.1f} °F")

# Angabe Umrechnungsformeln
with st.expander("Umrechnungsformeln"):
    st.caption("Fahrenheit → Celsius")
    st.latex(
        r"\mathsf{T_{°C} = (T_{°F} - 32) \cdot \frac{5}{9}}"
    )

    st.caption("Celsius → Fahrenheit")
    st.latex(
        r"\mathsf{T_{°F} = T_{°C} \cdot \frac{9}{5} + 32}"
    )