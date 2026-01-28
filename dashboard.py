import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.set_page_config(page_title="Allan Automated: Sentinel Dashboard", layout="wide")

st.title("🛡️ Allan Automated: Brand Pulse Sentinel")
st.markdown("### Real-time Reputation Monitoring & Crisis Detection")

# Connect to the notebook (database)
def get_data():
    conn = sqlite3.connect("data/sentinel.db")
    df = pd.read_sql("SELECT * FROM detections", conn)
    conn.close()
    return df

df = get_data()

if not df.empty:
    # Top Stats
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Mentions", len(df))
    col2.metric("Crises Detected", len(df[df['impact_level'] == 'CRISIS']))
    col3.metric("Avg Confidence", f"{df['confidence'].mean():.2f}")

    # Visualizations
    st.markdown("---")
    left_col, right_col = st.columns(2)

    with left_col:
        st.subheader("Brand Sentiment Distribution")
        fig_pie = px.pie(df, names='impact_level', color='impact_level',
                         color_discrete_map={'CRISIS':'red', 'ADVOCACY':'green', 'NEUTRAL':'gray'})
        st.plotly_chart(fig_pie, use_container_width=True)

    with right_col:
        st.subheader("Confidence Trend")
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        fig_line = px.line(df, x='timestamp', y='confidence', title="Detection Confidence over Time")
        st.plotly_chart(fig_line, use_container_width=True)

    st.subheader("⚠️ High-Priority Crisis Log")
    st.table(df[df['impact_level'] == 'CRISIS'].sort_values(by='confidence', ascending=False)[['author', 'content', 'confidence']])

else:
    st.warning("No data found in database. Run main.py first to collect data!")
