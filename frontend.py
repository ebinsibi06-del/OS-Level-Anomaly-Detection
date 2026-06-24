import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="OS Anomaly Detection", layout="wide")

st.title(" OS-Level Anomaly Detection Dashboard")

st_autorefresh(interval=2000, key="refresh")

try:
    df = pd.read_csv("live_results.csv")

    # ---- Top Metrics ----
    col1, col2, col3 = st.columns(3)

    total_processes = len(df)
    total_anomalies = len(df[df["anomaly"] == 1])
    avg_cpu = round(df["cpu_usage"].mean(), 2)

    col1.metric("Total Processes", total_processes)
    col2.metric("Anomalies Detected", total_anomalies)
    col3.metric("Average CPU Usage (%)", avg_cpu)

    st.divider()

    # ---- Active Anomalies ----
    st.subheader("Active Anomalies")

    anomalies = df[df["anomaly"] == 1]

    if not anomalies.empty:
        st.error("Anomalies Detected!")
        st.dataframe(
            anomalies[
                [
                    "ProcessId",
                    "process_name",
                    "cpu_usage",
                    "memory_usage",
                    "lifetime",
                    "anomaly",
                    "timestamp"
                ]
            ],
            use_container_width=True,
            height=250
        )
    else:
        st.success("No anomalies detected.")

    st.divider()

    # ---- Recent Anomalies ----
    st.subheader("Recent Anomalies")

    try:
        log = pd.read_csv(f"anomaly_log_{pd.Timestamp.now().strftime('%Y%m%d')}.csv")

        recent = log.sort_values(
            by="timestamp",
            ascending=False
        ).head(10)

        if not recent.empty:
            st.dataframe(
                recent[
                    [
                        "ProcessId",
                        "process_name",
                        "cpu_usage",
                        "memory_usage",
                        "timestamp"
                    ]
                ],
                use_container_width=True
            )
        else:
            st.info("No recent anomalies.")

    except FileNotFoundError:
        st.info("No anomalies logged yet.")

    st.divider()

    # ---- Full Process Table ----
    st.subheader("📊 Live Process Table")

    st.dataframe(
        df[[
            "ProcessId",
            "process_name",
            "cpu_usage",
            "memory_usage",
            "lifetime",
            "anomaly"
        ]],
        use_container_width=True,
        height=400
    )

except (FileNotFoundError, pd.errors.EmptyDataError):
    st.warning("Waiting for backend to generate data...")