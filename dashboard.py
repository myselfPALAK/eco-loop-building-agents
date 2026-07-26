import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Eco-Loop Dashboard", layout="wide")

st.title("🌱 Eco-Loop Building Agents: AI Control Dashboard")
st.markdown("This dashboard visualizes the performance of the AI-driven closed-loop control pipeline for building HVAC systems.")

log_file = "ai_simulation_log.csv"

try:
    df = pd.read_csv(log_file)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    st.sidebar.header("Simulation Data")
    st.sidebar.write(f"Total Timesteps: {len(df)}")
    st.sidebar.write(f"Total Energy Consumed: {df['energy_consumption'].sum():.2f} kWh")
    
    # KPIs
    col1, col2, col3 = st.columns(3)
    col1.metric("Avg Indoor Temp", f"{df['indoor_temp'].mean():.2f} °C")
    col2.metric("Avg Energy / Step", f"{df['energy_consumption'].mean():.4f} kWh")
    col3.metric("Current Setpoint", f"{df['setpoint'].iloc[-1]:.2f} °C")
    
    st.subheader("Temperature Control Profile")
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df.index, df['indoor_temp'], label='Indoor Temp (°C)', color='green')
    ax.plot(df.index, df['outdoor_temp'], label='Outdoor Temp (°C)', color='orange', alpha=0.5)
    ax.plot(df.index, df['setpoint'], label='AI Setpoint (°C)', color='blue', linestyle='--')
    ax.axhline(y=20, color='r', linestyle=':', label='Comfort Lower Bound')
    ax.axhline(y=24, color='r', linestyle=':', label='Comfort Upper Bound')
    ax.set_ylabel('Temperature (°C)')
    ax.set_xlabel('Simulation Step')
    ax.legend()
    st.pyplot(fig)
    
    st.subheader("Energy Consumption")
    fig2, ax2 = plt.subplots(figsize=(10, 3))
    ax2.bar(df.index, df['energy_consumption'], color='purple', alpha=0.7)
    ax2.set_ylabel('Energy (kWh)')
    ax2.set_xlabel('Simulation Step')
    st.pyplot(fig2)
    
    st.subheader("AI Reasoning Logs")
    st.dataframe(df[['timestamp', 'hour', 'indoor_temp', 'setpoint', 'reasoning']].tail(10))
    
except FileNotFoundError:
    st.warning(f"Log file '{log_file}' not found. Please run the simulation first.")
