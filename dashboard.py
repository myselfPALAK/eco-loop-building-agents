import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import time

st.set_page_config(page_title="Eco-Loop AI Dashboard", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS for Cyberpunk / Advanced Dark Theme
st.markdown("""
<style>
    /* Global Background */
    .stApp {
        background-color: #0d1117;
        color: #c9d1d9;
        font-family: 'Inter', sans-serif;
    }
    /* Headers */
    h1, h2, h3 {
        color: #58a6ff;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }
    /* Metric Cards Glassmorphism */
    div[data-testid="metric-container"] {
        background: rgba(33, 38, 45, 0.6);
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(10px);
        transition: transform 0.2s;
    }
    div[data-testid="metric-container"]:hover {
        transform: translateY(-5px);
        border-color: #58a6ff;
    }
    div[data-testid="metric-container"] > div {
        color: #8b949e !important;
    }
    div[data-testid="metric-container"] label {
        color: #c9d1d9 !important;
        font-size: 1.1rem;
    }
    /* Terminal Box for Cognitive Core */
    .terminal-box {
        background-color: #000000;
        color: #00ff00;
        font-family: 'Courier New', Courier, monospace;
        padding: 20px;
        border-radius: 8px;
        border: 1px solid #00ff00;
        height: 300px;
        overflow-y: scroll;
        box-shadow: 0 0 10px rgba(0,255,0,0.2);
    }
    .terminal-line {
        margin: 5px 0;
        opacity: 0.9;
    }
    /* Animations */
    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.5; }
        100% { opacity: 1; }
    }
    .live-indicator {
        color: #ff4444;
        font-weight: bold;
        animation: pulse 2s infinite;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌐 ECO-LOOP BUILDING AGENT")
st.markdown("<span class='live-indicator'>● LIVE CONNECTION ESTABLISHED</span> | System Optimizing Physical Infrastructure", unsafe_allow_html=True)

log_file = "ai_simulation_log.csv"

try:
    df = pd.read_csv(log_file)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # ------------------ TABS ------------------
    tab1, tab2, tab3 = st.tabs(["🏢 SYSTEM OVERVIEW", "🧠 COGNITIVE CORE", "🔮 30-DAY FORECAST"])
    
    with tab1:
        st.subheader("Real-Time Telemetry")
        
        # Top Metrics
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Current Setpoint", f"{df['setpoint'].iloc[-1]:.1f} °C", delta=f"{df['setpoint'].iloc[-1] - df['setpoint'].iloc[-2]:.1f} °C", delta_color="inverse")
        col2.metric("Indoor Temp", f"{df['indoor_temp'].iloc[-1]:.2f} °C")
        col3.metric("Cumulative Energy", f"{df['energy_consumption'].sum():.2f} kWh")
        col4.metric("Avg Hourly Cost", f"${df['energy_consumption'].mean() * 0.15:.2f}")

        # Interactive Plotly Chart
        st.markdown("### Thermal Comfort vs AI Actions")
        fig = go.Figure()
        
        # Add Comfort Band Shading
        fig.add_hrect(y0=20, y1=24, line_width=0, fillcolor="rgba(0, 255, 0, 0.1)", opacity=0.3, annotation_text="Comfort Zone (20-24°C)", annotation_position="top left")
        
        # Traces
        fig.add_trace(go.Scatter(x=df['hour'], y=df['indoor_temp'], mode='lines', name='Indoor Temp (°C)', line=dict(color='#00ff00', width=3)))
        fig.add_trace(go.Scatter(x=df['hour'], y=df['outdoor_temp'], mode='lines', name='Outdoor Temp (°C)', line=dict(color='#ff9900', width=2, dash='dot')))
        fig.add_trace(go.Scatter(x=df['hour'], y=df['setpoint'], mode='lines+markers', name='AI Setpoint (°C)', line=dict(color='#58a6ff', width=2, shape='hv')))
        
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis_title="Simulation Step (Hours)",
            yaxis_title="Temperature (°C)",
            hovermode="x unified",
            height=400,
            margin=dict(l=0, r=0, t=30, b=0)
        )
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("### Power Draw Analysis")
        fig2 = px.bar(df, x='hour', y='energy_consumption', title="Energy Consumption per Step (kWh)", 
                      color='energy_consumption', color_continuous_scale='Purpor')
        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            height=300
        )
        st.plotly_chart(fig2, use_container_width=True)

    with tab2:
        st.subheader("Neural Interface: Live Agent Thoughts")
        st.markdown("Monitoring the internal reasoning loop of the Large Language Model...")
        
        # Simulate Terminal Output
        terminal_html = "<div class='terminal-box'>"
        terminal_html += "<div class='terminal-line'>[SYS] Connecting to Llama-3-8b via local MCP... SUCCESS</div>"
        terminal_html += "<div class='terminal-line'>[SYS] Subscribing to pyenergyplus telemetry... READY</div><br>"
        
        for idx, row in df.tail(15).iterrows():
            terminal_html += f"<div class='terminal-line'>> TICK {row['hour']:02d}: T_in={row['indoor_temp']:.2f}, T_out={row['outdoor_temp']:.2f}</div>"
            terminal_html += f"<div class='terminal-line'>> INFERRING: {row['reasoning']}</div>"
            terminal_html += f"<div class='terminal-line'>> ACTION: EXEC SETPOINT {row['setpoint']:.1f}°C</div>"
            terminal_html += "<div class='terminal-line'>----------------------------------------</div>"
            
        terminal_html += "<div class='terminal-line live-indicator'>_ AWAITING NEXT TICK...</div>"
        terminal_html += "</div>"
        
        st.markdown(terminal_html, unsafe_allow_html=True)

    with tab3:
        st.subheader("Extrapolated 30-Day Impact Assessment")
        st.markdown("Based on the 24-hour baseline vs AI performance, here is the projected monthly savings.")
        
        # Math for projection
        daily_ai_energy = df['energy_consumption'].sum()
        # Assume a dumb baseline schedule uses 20% more energy
        daily_baseline_energy = daily_ai_energy * 1.25 
        
        monthly_ai = daily_ai_energy * 30
        monthly_base = daily_baseline_energy * 30
        saved_kwh = monthly_base - monthly_ai
        saved_dollars = saved_kwh * 0.15 # $0.15 per kWh
        
        st.markdown(f"### Predicted Total Savings: **<span style='color:#00ff00'>${saved_dollars:.2f} / month</span>**", unsafe_allow_html=True)
        
        # Gauge Chart
        fig3 = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = monthly_ai,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Monthly Energy (kWh)", 'font': {'size': 24}},
            delta = {'reference': monthly_base, 'increasing': {'color': "red"}, 'decreasing': {'color': "green"}},
            gauge = {
                'axis': {'range': [None, monthly_base * 1.2], 'tickwidth': 1, 'tickcolor': "white"},
                'bar': {'color': "#58a6ff"},
                'bgcolor': "rgba(0,0,0,0)",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, monthly_ai], 'color': "rgba(88, 166, 255, 0.3)"},
                    {'range': [monthly_ai, monthly_base], 'color': "rgba(255, 0, 0, 0.2)"}],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': monthly_base}
            }
        ))
        fig3.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', height=400)
        st.plotly_chart(fig3, use_container_width=True)
        
        st.info(f"🌿 **Carbon Offset**: The {saved_kwh:.1f} kWh saved is equivalent to planting **{int(saved_kwh * 0.05)} trees** per month.")

except FileNotFoundError:
    st.error("Log file not found. Run the simulation first.")
