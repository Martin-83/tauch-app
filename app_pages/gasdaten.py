import streamlit as st

st.title("Gasdaten")
st.caption("Berechnung der physikalischen Kenngrössen von Atemgasgemischen.")

# Eingaben
with st.container(border=True):
    col1, col2, col3 = st.columns(3)

    with col1:
        o2 = st.number_input(
            "Sauerstoff (%)",
            min_value=0,
            max_value=100,
            value=21,
            step=1,
            key="gas_o2"
        )

    with col2:
        he = st.number_input(
            "Helium (%)",
            min_value=0,
            max_value=100,
            value=35,
            step=1,
            key="gas_he"
        )

    with col3:
        tiefe = st.number_input(
            "Tiefe (m)",
            min_value=0,
            value=40,
            step=1,
            key="gas_tiefe"
        )

    # Überprüfung der Gaszusammensetzung
    if o2 + he > 100:
        st.error("Die Summe aus Sauerstoff und Helium darf 100 % nicht überschreiten.")
        st.stop()

    if o2 == 0:
        st.error("Das Gas enthält keinen Sauerstoff.")
        st.stop()

    # Gasanteile
    f_o2 = o2 / 100
    f_he = he / 100
    f_n2 = 1 - f_o2 - f_he

    # Absoluter Umgebungsdruck
    p_amb = 1 + tiefe / 10

    st.caption(
        f"Stickstoffanteil: {f_n2 * 100:.0f} % · "
        f"Umgebungsdruck: {p_amb:.1f} bar"
    )

# Gasdichten bei 0 °C und 1.01325 bar [g/l]
rho_o2 = 1.429
rho_he = 0.1785
rho_n2 = 1.2506
p_ref = 1.01325

# Berechnungen
ppo2 = f_o2 * p_amb

end = max(0, (p_amb * (1 - f_he) - 1) * 10)

gasdichte = (
    f_o2 * rho_o2 +
    f_he * rho_he +
    f_n2 * rho_n2
) * p_amb / p_ref

ead = max(0, (p_amb * f_n2 / 0.79 - 1) * 10)

mod_14 = (1.4 / f_o2 - 1) * 10
mod_16 = (1.6 / f_o2 - 1) * 10

# Ausgabe
col1, col2, col3 = st.columns(3)

with col1:

    # Sauerstoffpartialdruck
    with st.container(border=True):
        st.metric("ppO₂", f"{ppo2:.2f} bar")

        if ppo2 < 0.16:
            st.caption(":red[⚠ Zu tief (< 0.16 bar)]")
        elif ppo2 > 1.6:
            st.caption(":red[⚠ Zu hoch (> 1.6 bar)]")
        elif ppo2 > 1.4:
            st.caption(":orange[↑ Erhöht (> 1.4 bar), nur Deko]")
        else:
            st.caption(":green[✓ Im Zielbereich]")

    st.metric("EAD", f"{ead:.1f} m", border=True)


with col2:

    # Equivalent Narcotic Depth
    with st.container(border=True):
        st.metric("END", f"{end:.1f} m")

        if end > 30:
            st.caption(":orange[↑ Erhöht (> 30 m)]")
        else:
            st.caption(":green[✓ Im Zielbereich (≤ 30 m)]")

    st.metric("MOD 1.4", f"{mod_14:.1f} m", border=True)


with col3:

    # Gasdichte
    with st.container(border=True):
        st.metric("Gasdichte", f"{gasdichte:.2f} g/l")

        if gasdichte > 6.2:
            st.caption(":red[⚠ Zu hoch (> 6.2 g/l)]")
        elif gasdichte > 5.2:
            st.caption(":orange[↑ Erhöht (> 5.2 g/l)]")
        else:
            st.caption(":green[✓ Im Zielbereich (≤ 5.2 g/l)]")

    st.metric("MOD 1.6", f"{mod_16:.1f} m", border=True)

# Berechnungsgrundlagen
with st.expander("Berechnungsgrundlagen"):

    st.caption("Stickstoffanteil")
    st.latex(
        r"\mathsf{F_{N_2} = 1 - F_{O_2} - F_{He}}"
    )

    st.caption("Umgebungsdruck")
    st.latex(
        r"\mathsf{p_{amb} = 1 + \frac{d}{10}}"
    )

    st.caption("Sauerstoffpartialdruck (ppO₂)")
    st.latex(
        r"\mathsf{ppO_2 = F_{O_2} \cdot p_{amb}}"
    )

    st.caption("Equivalent Narcotic Depth (END)")
    st.latex(
        r"\mathsf{END = (p_{amb} \cdot (1-F_{He})-1)\cdot10}"
    )

    st.caption("Gasdichte")
    st.latex(
        r"\mathsf{\rho_{Gas} = \frac{p_{amb}}{p_{ref}}"
        r"\cdot (F_{O_2}\rho_{O_2}+F_{He}\rho_{He}+F_{N_2}\rho_{N_2})}"
    )

    st.caption("Equivalent Air Depth (EAD)")
    st.latex(
        r"\mathsf{EAD = \left(\frac{p_{amb}\cdot F_{N_2}}{0.79}-1\right)\cdot10}"
    )

    st.caption("Maximum Operating Depth (MOD)")
    st.latex(
        r"\mathsf{MOD = \left(\frac{ppO_{2,max}}{F_{O_2}}-1\right)\cdot10}"
    )

# Beurteilungsgrundlagen
with st.expander("Beurteilungsgrundlagen"):

    # Sauerstoffpartialdruck
    st.markdown("**Sauerstoffpartialdruck (ppO₂)**")

    st.markdown("""
    - :red[< 0.163 bar: Hypoxiewarnung]
    - :green[0.163–1.4 bar: Innerhalb der gewählten Richtwerte]
    - :orange[> 1.4 bis 1.6 bar: Arbeitsgrenzwert überschritten]
    - :red[> 1.6 bar: Oberer Richtwert überschritten]
    """)

    st.caption(
        "Ein ppO₂ von 1.6 bar ist bestimmten Dekompressionssituationen "
        "vorbehalten. Die Sauerstofftoxizität ist zusätzlich von der "
        "Expositionsdauer abhängig."
    )

    st.caption(
        "Quellen: Thalmann, E. – "
        "[Oxygen Toxicity (DAN)]"
        "(https://dan.org/health-medicine/health-resources/diseases-conditions/oxygen-toxicity/); "
        "[Physiological Monitoring to Prevent Diving Disorders (2024)]"
        "(https://doi.org/10.3389/fphys.2024.1517361)"
    )

    st.divider()

    # Equivalent Narcotic Depth
    st.markdown("**Equivalent Narcotic Depth (END)**")

    st.markdown("""
    - :green[≤ 30 m: Im Zielbereich]
    - :orange[> 30 m: Erhöhtes Narkosepotenzial]
    """)

    st.caption(
        "Sauerstoff und Stickstoff werden im Berechnungsmodell "
        "als gleichermassen narkotisch betrachtet. "
        "Die Warnschwelle von 30 m END ist ein gewählter "
        "Planungsrichtwert und keine physiologische Grenztiefe."
    )

    st.caption(
        "Medizinische Grundlage: Moon, R. E. (2025) – "
        "[Gas Toxicity During Diving (MSD Manual)]"
        "(https://www.msdmanuals.com/professional/injuries-poisoning/injury-during-diving-or-work-in-compressed-air/gas-toxicity-during-diving)"
    )

    st.divider()

    # Gasdichte
    st.markdown("**Gasdichte**")

    st.markdown("""
    - :green[≤ 5.2 g/l: Im Zielbereich]
    - :orange[> 5.2 bis 6.2 g/l: Erhöhte Gasdichte]
    - :red[> 6.2 g/l: Oberer Richtwert überschritten]
    """)

    st.caption(
        "Eine erhöhte Gasdichte erhöht die Atemarbeit "
        "und das Risiko einer CO₂-Retention (Hyperkapnie)."
    )

    st.caption(
        "Quelle: Anthony, G. & Mitchell, S. J. (2016) – "
        "[Respiratory Physiology of Rebreather Diving, S. 73]"
        "(https://www.omao.noaa.gov/sites/default/files/documents/Rebreathers%20and%20Scientific%20Diving%20Proceedings%202016.pdf#page=77)"
    )

    st.divider()

    # Allgemeiner Hinweis
    st.caption(
        "Die Beurteilung basiert auf vereinfachten physikalischen "
        "Modellen und tauchmedizinischen Empfehlungen. "
        "Sie berücksichtigt weder die Sauerstoffexpositionsdauer "
        "noch individuelle physiologische Faktoren und stellt "
        "keine Freigabe für einen Tauchgang dar."
    )