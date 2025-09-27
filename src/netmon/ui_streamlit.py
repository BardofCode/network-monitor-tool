# ui_streamlit.py
import streamlit as st
import time
import pandas as pd

from netmon.sampler import NetworkSampler
from netmon.connections import list_connections

# keep a module-level sampler; streamlit reloads may re-run this file,
# so protect by session_state
if 'sampler' not in st.session_state:
    st.session_state.sampler = NetworkSampler(interval=1.0, history_size=600, pernic=False)
    st.session_state.sampler.start()
    st.session_state.running = True

st.title("Network Monitor ")

interval = st.sidebar.slider("Refresh interval (seconds)", min_value=1, max_value=5, value=1)

col1, col2 = st.columns(2)
with col1:
    up_placeholder = st.empty()
with col2:
    down_placeholder = st.empty()

chart = st.line_chart()
conn_table = st.empty()

# Controls
stop = st.sidebar.button("Stop monitoring")
start = st.sidebar.button("Start monitoring")

if stop:
    st.session_state.sampler.stop()
    st.session_state.running = False

if start:
    st.session_state.sampler.start()
    st.session_state.running = True

# main loop: Streamlit re-runs the script; we emulate polling with time.sleep
while st.session_state.running:
    df = st.session_state.sampler.get_history_dataframe()
    if not df.empty:
        latest = df.iloc[-1]
        up_placeholder.metric("Upload (KB/s)", f"{latest['upload_kbps']:.2f}")
        down_placeholder.metric("Download (KB/s)", f"{latest['download_kbps']:.2f}")
        # update chart with the latest row
        chart.add_rows(df[['upload_kbps', 'download_kbps']].tail(1))
    else:
        up_placeholder.metric("Upload (KB/s)", "0.00")
        down_placeholder.metric("Download (KB/s)", "0.00")

    # connections
    conns = list_connections(kind='inet')
    if conns:
        cdf = pd.DataFrame(conns)[:50]
        conn_table.dataframe(cdf)
    else:
        conn_table.write("No connections found")

    time.sleep(interval)
