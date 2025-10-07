import streamlit as st
import pandas as pd, numpy as np, time
from datetime import datetime
st.set_page_config(page_title="Intelligent Cybersecurity Threat Detection — Prototype", layout="wide")

# Simple CSS for alert boxes and dark-like card
st.markdown("""
    <style>
    .card {background-color: #0f1724; padding: 18px; border-radius: 12px; color: white; box-shadow: 0 4px 30px rgba(0,0,0,0.3);}
    .metric {font-size:28px; font-weight:600;}
    .alert-red{background:#d9534f;padding:12px;border-radius:8px;color:white;margin-bottom:8px;}
    .alert-orange{background:#f0ad4e;padding:12px;border-radius:8px;color:white;margin-bottom:8px;}
    .alert-green{background:#5cb85c;padding:12px;border-radius:8px;color:white;margin-bottom:8px;}
    </style>
""", unsafe_allow_html=True)

st.title("Intelligent Cybersecurity Threat Detection — Prototype")
st.write("A simulated Streamlit dashboard for presentation. Data is synthetic and for demo purposes only.")

# Sidebar controls
with st.sidebar:
    st.header("Controls")
    auto_refresh = st.checkbox("Auto refresh data", value=True)
    refresh_interval = st.slider("Refresh every (s)", 1, 5, 2)
    simulate = st.button("Simulate Threat Event")
    st.markdown("---")
    st.markdown("**Data Source:** Synthetic random-walk traffic")
    st.markdown("**Model:** Hybrid ML (simulated)")

# Session state for data persistence between reruns
if 'df' not in st.session_state:
    t = pd.date_range(end=pd.Timestamp.now(), periods=60, freq='S')
    values = np.clip((np.cumsum(np.random.randn(60))*0.5 + 50), 0, 100)
    st.session_state.df = pd.DataFrame({"timestamp": t, "traffic_score": values}).set_index("timestamp")
    st.session_state.alerts = []

# Simulate threat when button clicked
if simulate:
    st.session_state.alerts.insert(0, {"level":"THREAT DETECTED","desc":"Suspicious port scanning detected","time": datetime.now().strftime("%H:%M:%S")})

# Update data by appending a new point
def append_data():
    last = st.session_state.df.index[-1]
    new_t = last + pd.Timedelta(seconds=1)
    new_val = float(np.clip(st.session_state.df["traffic_score"].iloc[-1] + np.random.randn()*1.5, 0, 100))
    new_row = pd.DataFrame({"traffic_score":[new_val]}, index=[new_t])
    st.session_state.df = pd.concat([st.session_state.df, new_row]).iloc[-120:]

if auto_refresh:
    append_data()

# Layout: three columns top for metrics, main area below
col1, col2, col3 = st.columns([1,1,1])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Network Health")
    st.markdown(f"<div class='metric'>{st.session_state.df['traffic_score'].iloc[-1]:.1f}%</div>", unsafe_allow_html=True)
    st.caption("Traffic anomaly score (simulated)")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Events (last min)")
    st.markdown(f"<div class='metric'>{len(st.session_state.df):d}</div>", unsafe_allow_html=True)
    st.caption("Number of sampled events (simulated)")
    st.markdown('</div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Model Confidence")
    # simple simulated confidence
    conf = float(np.clip(75 + (np.random.randn()*3), 50, 99))
    st.markdown(f"<div class='metric'>{conf:.0f}%</div>", unsafe_allow_html=True)
    st.caption("Simulated confidence score")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
main_col, side_col = st.columns([3,1])

with main_col:
    st.subheader("Traffic Trend (last 2 minutes)")
    st.line_chart(st.session_state.df["traffic_score"])

    st.subheader("Detection Log")
    # show last 6 alerts or generate mock detections
    log_df = pd.DataFrame(st.session_state.alerts)
    if not log_df.empty:
        st.table(log_df.head(6))
    else:
        st.info("No active alerts. System operating within normal parameters.")

with side_col:
    st.subheader("Alerts")
    if st.session_state.alerts:
        # show latest alert prominently
        latest = st.session_state.alerts[0]
        st.markdown(f"<div class='alert-red'><strong>{latest['level']}</strong><br/>{latest['desc']}<br/><small>{latest['time']}</small></div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='alert-green'><strong>SYSTEM SECURE</strong><br/>No suspicious activity detected</div>", unsafe_allow_html=True)
    # show a sample anomaly
    st.markdown(f"<div class='alert-orange'><strong>ANOMALY FOUND</strong><br/>Unusual traffic spike detected</div>", unsafe_allow_html=True)

# Footer buttons
st.markdown("---")
c1, c2 = st.columns([1,4])
with c1:
    if st.button("Clear Alerts"):
        st.session_state.alerts = []
with c2:
    st.write("Prototype — demo only. To deploy, install requirements and run `streamlit run app.py`.")

# Auto refresh using sleep + rerun if enabled
if auto_refresh:
    time.sleep(refresh_interval)
    st.experimental_rerun()
