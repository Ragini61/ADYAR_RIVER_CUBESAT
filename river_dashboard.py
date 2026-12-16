
import streamlit as st
import pandas as pd
from pathlib import Path

# ADYAR RIVER CUBESAT MISSION DASHBOARD

PROJECT = Path(__file__).resolve().parent
RESULTS = PROJECT / "simulation_results"
GRAPHS = PROJECT / "graphs"

CSV_FILE = RESULTS / "river_water_extent_simulated.csv"

st.set_page_config(
    page_title="Adyar River CubeSat",
    page_icon="🛰️",
    layout="wide"
)

st.title("🛰️ Adyar River CubeSat Mission Dashboard")
st.subheader("3U CubeSat | River Water Extent Monitoring")
st.caption("Study region: Adyar River, Chennai, Tamil Nadu")

st.info(
    "Demonstration dashboard. River observations are simulated "
    "and are not actual satellite measurements."
)

# Load river monitoring data
if not CSV_FILE.exists():
    st.error("River simulation CSV file not found.")
    st.stop()

df = pd.read_csv(CSV_FILE)

# Mission overview
st.header("1. Mission Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Orbit altitude", "500 km")
col2.metric("Orbital velocity", "7.62 km/s")
col3.metric("Orbital period", "94.47 min")

st.divider()

# River monitoring analysis
st.header("2. River Water Extent Monitoring")

average_area = df["Water_Area_km2"].mean()
minimum_area = df["Water_Area_km2"].min()
maximum_area = df["Water_Area_km2"].max()

first_area = df["Water_Area_km2"].iloc[0]
last_area = df["Water_Area_km2"].iloc[-1]

change_percentage = (
    (last_area - first_area) / first_area
) * 100

col1, col2, col3, col4 = st.columns(4)

col1.metric("Average water area", f"{average_area:.4f} km²")
col2.metric("Minimum water area", f"{minimum_area:.4f} km²")
col3.metric("Maximum water area", f"{maximum_area:.4f} km²")
col4.metric("Change: Week 1 to 12", f"{change_percentage:+.2f}%")

# River width graph
st.header("3. River Width Trend")
width_chart = df.set_index("Observation")[["River_Width_m"]]
st.line_chart(width_chart)

# Water area graph
st.header("4. Water Surface Area Trend")
area_chart = df.set_index("Observation")[["Water_Area_km2"]]
st.line_chart(area_chart)

# Observation data
st.header("5. Simulated Observation Data")
st.dataframe(df, use_container_width=True)

st.divider()

# Power budget
st.header("6. Spacecraft Power Budget")

col1, col2, col3 = st.columns(3)

col1.metric("Daily solar energy", "209.02 Wh")
col2.metric("Energy with 20% margin", "63.02 Wh")
col3.metric("Eclipse battery use", "1.25 Wh")

st.success("Preliminary daily energy and eclipse checks: PASS")

# Communication budget
st.header("7. Communication Budget")

col1, col2, col3 = st.columns(3)

col1.metric("Daily data generated", "152.40 MB")
col2.metric("Daily capacity", "360 MB")
col3.metric("Required transmission", "10.16 min")

st.success("Idealized S-band data capacity check: PASS")

# Mission limitations
st.header("8. Mission Limitations")

st.markdown("""
- The river observations in this demonstration are simulated.
- Optical imaging cannot directly measure river discharge.
- Clouds, shadows and turbidity can affect water identification.
- Actual camera resolution and ground sampling distance need
  further instrument specifications.
- Radio link budget and detailed spacecraft design need further
  verification.
""")

st.divider()

st.caption(
    "ADYAR RIVER CUBESAT PROJECT | Preliminary mission analysis"
)
