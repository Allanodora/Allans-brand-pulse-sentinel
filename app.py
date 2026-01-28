import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Brand Pulse Sentinel", layout="wide")

# Real-world data from your earlier run
data = {
    'author': ['user_2', 'user_2', 'user_4', 'user_4', 'user_1', 'user_1'],
    'content': [
        'absolutely hate the customer service for tesla totally broken',
        'absolutely hate the customer service for apple totally broken',
        'why is tesla so expensive not worth the money',
        'why is apple so expensive not worth the money',
        'apple is okay but it crashes sometimes on my laptop',
        'tesla is okay but it crashes sometimes on my laptop'
    ],
    'confidence': [0.9457, 0.9393, 0.9298, 0.9015, 0.5919, 0.5565],
    'lat': [34.05, 37.77, 40.71, 51.50, 48.85, 35.68],
    'lon': [-118.24, -122.41, -74.00, -0.12, 2.35, 139.69]
}
df = pd.DataFrame(data)

st.title("🛡️ Allan Automated: Brand Pulse Sentinel")
st.markdown("### Real-time Reputation Monitoring & Crisis Detection")

# Metrics
c1, c2, c3 = st.columns(3)
c1.metric("Total Mentions", len(df))
c2.metric("Crises Detected", len(df[df['confidence'] > 0.8]))
c3.metric("Avg Confidence", f"{df['confidence'].mean():.2f}")

# Map and Pie Chart
col_left, col_right = st.columns(2)
with col_left:
    st.subheader("📍 Crisis Hotspots")
    fig = px.scatter_mapbox(df, lat="lat", lon="lon", size="confidence", color="confidence",
                            hover_name="author", hover_data=["content"],
                            color_continuous_scale=px.colors.sequential.OrRd, zoom=1)
    fig.update_layout(mapbox_style="carto-positron", margin={"r":0,"t":0,"l":0,"b":0})
    st.plotly_chart(fig, width='stretch') # Updated for 2026

with col_right:
    st.subheader("📊 Sentiment Distribution")
    fig2 = px.pie(df, names='author', values='confidence', hole=0.4)
    st.plotly_chart(fig2, width='stretch') # Updated for 2026

# The Detailed Searchable Table
st.subheader("🕵️ Individual Sentiment Drill-down")
search = st.text_input("Search content (e.g., 'Tesla' or 'Apple')")
filtered = df[df['content'].str.contains(search, case=False)]
st.table(filtered)
