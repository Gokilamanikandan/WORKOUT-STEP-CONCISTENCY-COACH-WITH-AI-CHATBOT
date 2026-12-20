import streamlit as st
import pandas as pd
from modules.data_processor import process_csv, load_sample_data
from modules.analytics import calculate_metrics, build_weekly_summary
from modules.visualizations import create_step_chart, create_workout_chart
from modules.ai_coach import generate_coach_response

st.set_page_config(page_title="Workout & Step Consistency Coach", page_icon="🏃", layout="wide")

st.title("🏃 Workout & Step Consistency Coach")
st.caption("Upload your weekly fitness log, explore your trends, and get realistic next-week suggestions.")

with st.sidebar:
    st.header("📁 Fitness data")
    uploaded_file = st.file_uploader("Upload weekly fitness CSV", type=["csv"])
    st.caption("Required columns: week, steps, workout_days, workout_minutes")
    use_sample = st.checkbox("Use included sample data", value=uploaded_file is None)
    st.divider()
    st.subheader("🎯 Your weekly goals")
    step_goal = st.number_input("Weekly step goal", min_value=1, value=50000, step=1000)
    workout_goal = st.number_input("Workout days goal", min_value=1, max_value=7, value=4)

try:
    if uploaded_file is not None:
        df = process_csv(uploaded_file)
        data_label = uploaded_file.name
    elif use_sample:
        df = load_sample_data()
        data_label = "Sample dataset"
    else:
        st.info("Upload a CSV file or select 'Use included sample data' in the sidebar.")
        st.stop()
except Exception as exc:
    st.error(f"Could not read the CSV: {exc}")
    st.markdown("Check that your CSV contains `week`, `steps`, `workout_days`, and `workout_minutes`.")
    st.stop()

metrics = calculate_metrics(df, step_goal, workout_goal)
summary = build_weekly_summary(df)

st.success(f"Loaded {len(df)} weekly records from **{data_label}**.")
st.subheader("📌 Your fitness overview")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total steps", f"{metrics['total_steps']:,}")
c2.metric("Average weekly steps", f"{metrics['average_weekly_steps']:,.0f}")
c3.metric("Total workout days", f"{metrics['total_workout_days']}")
c4.metric("Total workout minutes", f"{metrics['total_workout_minutes']:,}")

c5, c6, c7 = st.columns(3)
c5.metric("Average workout days / week", f"{metrics['average_workout_days']:.1f}")
c6.metric("Step goal weeks", f"{metrics['step_goal_weeks']} / {len(df)}")
c7.metric("Workout goal weeks", f"{metrics['workout_goal_weeks']} / {len(df)}")

st.subheader("📈 Progress over time")
left, right = st.columns(2)
with left:
    st.plotly_chart(create_step_chart(df, step_goal), use_container_width=True)
with right:
    st.plotly_chart(create_workout_chart(df, workout_goal), use_container_width=True)

st.subheader("📋 Weekly records")
st.dataframe(df, use_container_width=True, hide_index=True)

st.subheader("🤖 AI consistency coach")
st.write("Ask questions about your uploaded records. The coach uses your actual data to ground its answers.")
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Example: Am I staying consistent? What should I adjust next week?")
if question:
    st.session_state.chat_history.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Reviewing your fitness trends..."):
            answer = generate_coach_response(
                question=question,
                df=df,
                metrics=metrics,
                weekly_summary=summary,
                step_goal=step_goal,
                workout_goal=workout_goal,
                chat_history=st.session_state.chat_history[:-1],
            )
        st.markdown(answer)
    st.session_state.chat_history.append({"role": "assistant", "content": answer})

if st.session_state.chat_history:
    if st.button("Clear conversation history"):
        st.session_state.chat_history = []
        st.rerun()

with st.expander("ℹ️ CSV format and calculation notes"):
    st.markdown("""
    **Required columns**
    - `week`: week label, such as Week 1
    - `steps`: total steps recorded for that week
    - `workout_days`: number of days with a workout (0–7)
    - `workout_minutes`: total workout minutes for that week

    **How the app calculates consistency**
    - Step-goal weeks: number of weeks meeting or exceeding your chosen weekly step goal.
    - Workout-goal weeks: number of weeks meeting or exceeding your chosen workout-days goal.
    - These are simple tracking measures, not medical or fitness assessments.
    """)
