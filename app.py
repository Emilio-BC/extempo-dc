import streamlit as st

st.set_page_config(page_title="DC-Ops Dashboard", page_icon="⚡", layout="wide")

st.title("⚡ Data Center Operations (DC-Ops)")
st.markdown("### Sistema de Monitoreo en Tiempo Real")
st.info("Navega por las métricas en el menú lateral.")

# Placeholder para que no se vea vacío
col1, col2, col3 = st.columns(3)
col1.metric("Uptime SLA", "99.999%", "+0.001%")
col2.metric("PUE Actual", "1.35", "-0.05")
col3.metric("Incidentes Activos", "0", "-2")
