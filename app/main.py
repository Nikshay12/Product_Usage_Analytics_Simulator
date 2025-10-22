import streamlit as st
import pandas as pd
from simulator import simulate_usage
from analytics import compute_metrics
from visualize import plot_feature_trends

st.title("📊 Product Usage Analytics Simulator")
st.write("Simulate and visualize feature usage to inform product decisions.")

num_users = st.number_input("Number of Users", min_value=10, max_value=1000, value=100)
num_features = st.number_input("Number of Features", min_value=2, max_value=20, value=5)
days = st.number_input("Number of Days", min_value=7, max_value=365, value=30)

df = simulate_usage(num_users,num_features,days)
st.subheader("Simulated Usage Data")
st.dataframe(df.head(20))

metrics = compute_metrics(df)
st.subheader("Feature Metrics")
st.dataframe(metrics)

st.subheader("Usage Trends")
plt_chart = plot_feature_trends(df)
st.pyplot(plt_chart)
