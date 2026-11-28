import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import random
import time

st.set_page_config(
    page_title="Smart Cardiopulmonary Monitoring",
    page_icon="❤️",
    layout="wide"
)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071526, #102b40);
    color: white;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

h1, h2, h3 {
    color: #55d6d2 !important;
}

div[data-testid="stMetric"] {
    background: #16364b;
    border: 1px solid #267c91;
    padding: 20px;
    border-radius: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #b8dce8;
}

div[data-testid="stMetricValue"] {
    color: #ffffff;
}

</style>
""", unsafe_allow_html=True)
st.title("❤️ Smart Cardiopulmonary Monitoring System")
st.info("Educational prototype: readings and ECG are simulated, not medical measurements.")

if "history" not in st.session_state:
    st.session_state.history = []

if "running" not in st.session_state:
    st.session_state.running = False

st.sidebar.header("Monitoring Controls")

st.sidebar.toggle(
    "Automatic Monitoring",
    key="running"
)

if st.sidebar.button("Generate Manual Reading"):
    st.session_state.history.append({
        "Reading": len(st.session_state.history) + 1,
        "Time": time.strftime("%H:%M:%S"),
        "Heart Rate": random.randint(65, 100),
        "SpO2": random.randint(94, 100),
        "Respiratory Rate": random.randint(12, 22)
    })

if st.session_state.running:
    st.session_state.history.append({
        "Reading": len(st.session_state.history) + 1,
        "Heart Rate": random.randint(65, 100),
        "SpO2": random.randint(94, 100),
        "Respiratory Rate": random.randint(12, 22)
    })

if len(st.session_state.history) > 30:
    st.session_state.history = st.session_state.history[-30:]

if not st.session_state.history:
    st.session_state.history.append({
        "Reading": 1,
        "Heart Rate": 78,
        "SpO2": 98,
        "Respiratory Rate": 16
    })

latest = st.session_state.history[-1]
st.subheader("🚨 Smart Alert System")

alerts = []

if latest["Heart Rate"] < 60 or latest["Heart Rate"] > 100:
    alerts.append("Heart rate is outside the selected demo range.")

if latest["SpO2"] < 95:
    alerts.append("SpO2 is below the selected demo threshold.")

if latest["Respiratory Rate"] < 12 or latest["Respiratory Rate"] > 20:
    alerts.append("Respiratory rate is outside the selected demo range.")

if alerts:
    for alert in alerts:
        st.warning("DEMO ALERT: " + alert)
else:
    st.success("All readings are within the selected demo ranges.")

st.subheader("Current Parameters")

c1, c2, c3 = st.columns(3)

c1.metric("Heart Rate", f"{latest['Heart Rate']} BPM")
c2.metric("SpO2", f"{latest['SpO2']} %")
c3.metric("Respiratory Rate", f"{latest['Respiratory Rate']} /min")
st.subheader("💓 Live ECG Monitor (Illustrative)")

offset = int(time.time() * 5) % 50

x = list(range(200))
y = []

for i in x:
    phase = (i + offset) % 50

    if phase == 20:
        y.append(1.5)
    elif phase == 21:
        y.append(-0.5)
    elif 18 <= phase <= 24:
        y.append(0.2)
    elif 8 <= phase <= 12:
        y.append(0.15)
    elif 27 <= phase <= 34:
        y.append(0.3)
    else:
        y.append(0)

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=x,
    y=y,
    mode="lines",
    line=dict(color="#00FF66", width=2),
    name="Illustrative ECG"
))

fig.update_layout(
    template="plotly_dark",
    height=350,
    paper_bgcolor="#050505",
    plot_bgcolor="#050505",
    xaxis=dict(showgrid=False, showticklabels=False),
    yaxis=dict(showgrid=False, showticklabels=False,
               range=[-0.8, 1.8]),
    margin=dict(l=15, r=15, t=15, b=15),
    showlegend=False
)

st.plotly_chart(fig, use_container_width=True)
        


st.subheader("Monitoring History")

df = pd.DataFrame(st.session_state.history)
chart_df = df.set_index("Reading")

st.subheader("Heart Rate Trend")
st.line_chart(chart_df[["Heart Rate"]])

st.subheader("SpO2 Trend")
st.line_chart(chart_df[["SpO2"]])

st.subheader("Respiratory Rate Trend")
st.line_chart(chart_df[["Respiratory Rate"]])

st.dataframe(df, use_container_width=True)

st.subheader("Heart and Lung Coordination")

st.write(
    "The lungs supply oxygen to the blood. The heart pumps "
    "oxygenated blood throughout the body. Both organs work "
    "together to maintain normal body functions."
)

if st.session_state.running:
    time.sleep(0.1)
    st.rerun()

st.caption("Educational demonstration only. Not intended for medical diagnosis.")