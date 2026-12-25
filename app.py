
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Prakash Coaching Centre Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load datasets
DATA_DIR = Path(__file__).parent

@st.cache_data
def load_data():
    batches = pd.read_csv(DATA_DIR / "p124_batches.csv")
    students = pd.read_csv(DATA_DIR / "p124_students.csv")
    attendance = pd.read_csv(DATA_DIR / "p124_attendance.csv")
    subjects = pd.read_csv(DATA_DIR / "p124_subjects.csv")
    scores = pd.read_csv(DATA_DIR / "p124_test_scores.csv")

    scores["test_date"] = pd.to_datetime(
        scores["test_date"], errors="coerce"
    )

    return batches, students, attendance, subjects, scores

batches, students, attendance, subjects, scores = load_data()

# Title
st.title("📊 Prakash Coaching Centre")
st.subheader("Student Performance Dashboard")
st.caption("Attendance and academic performance analysis")

# Add batch information
attendance_data = attendance.merge(
    students[["student_id", "batch_id"]],
    on="student_id",
    how="left"
)

scores_data = scores.merge(
    students[["student_id", "student_name", "batch_id"]],
    on="student_id",
    how="left"
)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

batch_options = ["All Batches"] + sorted(
    batches["batch_id"].unique().tolist()
)

subject_options = ["All Subjects"] + sorted(
    subjects["subject"].unique().tolist()
)

selected_batch = st.sidebar.selectbox(
    "Select Batch",
    batch_options
)

selected_subject = st.sidebar.selectbox(
    "Select Subject",
    subject_options
)

# Apply filters
filtered_attendance = attendance_data.copy()
filtered_scores = scores_data.copy()

if selected_batch != "All Batches":
    filtered_attendance = filtered_attendance[
        filtered_attendance["batch_id"] == selected_batch
    ]
    filtered_scores = filtered_scores[
        filtered_scores["batch_id"] == selected_batch
    ]

if selected_subject != "All Subjects":
    filtered_scores = filtered_scores[
        filtered_scores["subject"] == selected_subject
    ]

# KPI calculations
total_students = (
    students["student_id"].nunique()
    if selected_batch == "All Batches"
    else students[students["batch_id"] == selected_batch]["student_id"].nunique()
)

total_attended = filtered_attendance["classes_attended"].sum()
total_held = filtered_attendance["classes_held"].sum()

attendance_pct = (
    total_attended / total_held * 100
    if total_held > 0 else 0
)

total_marks = filtered_scores["marks"].sum()
maximum_marks = filtered_scores["max_marks"].sum()

score_pct = (
    total_marks / maximum_marks * 100
    if maximum_marks > 0 else 0
)

# KPI cards
st.markdown("### Overall Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Students", total_students)
c2.metric("Total Batches", batches["batch_id"].nunique())
c3.metric("Attendance", f"{attendance_pct:.2f}%")
c4.metric("Average Test Score", f"{score_pct:.2f}%")

st.divider()

# Batch-wise attendance chart
st.markdown("### Batch-wise Attendance")

batch_attendance = (
    filtered_attendance.groupby("batch_id")
    .agg(
        attended=("classes_attended", "sum"),
        held=("classes_held", "sum")
    )
    .reset_index()
)

batch_attendance["attendance_percentage"] = (
    batch_attendance["attended"] /
    batch_attendance["held"] * 100
)

fig1 = px.bar(
    batch_attendance,
    x="batch_id",
    y="attendance_percentage",
    text_auto=".2f",
    title="Attendance Percentage by Batch",
    labels={
        "batch_id": "Batch",
        "attendance_percentage": "Attendance (%)"
    }
)

fig1.update_yaxes(range=[0, 100])
st.plotly_chart(fig1, use_container_width=True)

# Batch-wise academic performance
st.markdown("### Batch-wise Academic Performance")

batch_scores = (
    filtered_scores.groupby("batch_id")
    .agg(
        marks=("marks", "sum"),
        maximum=("max_marks", "sum")
    )
    .reset_index()
)

batch_scores["score_percentage"] = (
    batch_scores["marks"] /
    batch_scores["maximum"] * 100
)

fig2 = px.bar(
    batch_scores,
    x="batch_id",
    y="score_percentage",
    text_auto=".2f",
    title="Average Test Score by Batch",
    labels={
        "batch_id": "Batch",
        "score_percentage": "Average Score (%)"
    }
)

fig2.update_yaxes(range=[0, 100])
st.plotly_chart(fig2, use_container_width=True)

# Subject-wise performance
st.markdown("### Subject-wise Performance")

subject_scores = (
    filtered_scores.groupby("subject")
    .agg(
        marks=("marks", "sum"),
        maximum=("max_marks", "sum")
    )
    .reset_index()
)

subject_scores["score_percentage"] = (
    subject_scores["marks"] /
    subject_scores["maximum"] * 100
)

fig3 = px.bar(
    subject_scores,
    x="subject",
    y="score_percentage",
    text_auto=".2f",
    title="Average Score by Subject",
    labels={
        "subject": "Subject",
        "score_percentage": "Average Score (%)"
    }
)

fig3.update_yaxes(range=[0, 100])
st.plotly_chart(fig3, use_container_width=True)

# Student performance
st.markdown("### Student Performance Analysis")

student_scores = (
    filtered_scores.groupby(
        ["student_id", "student_name", "batch_id"]
    )
    .agg(
        marks=("marks", "sum"),
        maximum=("max_marks", "sum")
    )
    .reset_index()
)

student_scores["average_score"] = (
    student_scores["marks"] /
    student_scores["maximum"] * 100
)

top_students = student_scores.sort_values(
    "average_score", ascending=False
).head(10)

bottom_students = student_scores.sort_values(
    "average_score", ascending=True
).head(10)

left, right = st.columns(2)

with left:
    st.markdown("#### Top 10 Students")
    st.dataframe(
        top_students[
            ["student_name", "batch_id", "average_score"]
        ].round(2),
        use_container_width=True,
        hide_index=True
    )

with right:
    st.markdown("#### Students Needing Support")
    st.dataframe(
        bottom_students[
            ["student_name", "batch_id", "average_score"]
        ].round(2),
        use_container_width=True,
        hide_index=True
    )

# Download report
st.markdown("### Download Student Performance Report")

csv_data = student_scores.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Student Report (CSV)",
    data=csv_data,
    file_name="student_performance_report.csv",
    mime="text/csv"
)

st.success("Dashboard data loaded successfully!")
