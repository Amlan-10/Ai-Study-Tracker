import streamlit as st
import pandas as pd
from db import fetch_all, create_table
from utils import convert_to_dataframe, extract_score
from ai_agent import generate_feedback

# Init DB
create_table()

st.set_page_config(page_title="AI Study Tracker", layout="wide")

st.title("🚀 AI Study Tracker Dashboard")

data = fetch_all()

if not data:
    st.warning("No data found. Add logs using tracker.py")
    st.stop()

df = convert_to_dataframe(data)

# Sidebar Filters
st.sidebar.header("📂 Filters")
selected_topic = st.sidebar.multiselect(
    "Select Topic", df["Topic"].unique(), default=df["Topic"].unique()
)

filtered_df = df[df["Topic"].isin(selected_topic)]

# ---- METRICS ----
total_questions = int(filtered_df["Questions"].sum())
total_time = float(filtered_df["Time"].sum())
avg_time = round(total_time / len(filtered_df), 2)

col1, col2, col3 = st.columns(3)
col1.metric("📘 Total Questions", total_questions)
col2.metric("⏳ Total Hours", total_time)
col3.metric("⚡ Avg Time/Entry", avg_time)

st.divider()

# ---- CHARTS ----
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Questions per Topic")
    st.bar_chart(filtered_df.groupby("Topic")["Questions"].sum())

with col2:
    st.subheader("⏱ Time per Topic")
    st.bar_chart(filtered_df.groupby("Topic")["Time"].sum())

st.divider()

# ---- DATA TABLE ----
st.subheader("📅 Study Logs")
st.dataframe(filtered_df, use_container_width=True)

st.divider()

# ---- AI FEEDBACK ----
st.subheader("🤖 AI Mentor Analysis")

if st.button("Generate AI Feedback"):
    with st.spinner("Analyzing your progress..."):
        feedback = generate_feedback(filtered_df.to_string())

        score = extract_score(feedback)

        st.metric("🎯 Interview Readiness Score", score)

        st.markdown("### 🧠 Detailed Feedback")
        st.markdown(feedback)