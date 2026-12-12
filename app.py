
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Smart Student Planner",
    page_icon="📚",
    layout="wide"
)

# App title
st.title("📚 Smart Student Planner")
st.write("Plan your study time smartly and prepare for your exams!")

st.divider()

# Sidebar inputs
st.sidebar.header("⚙️ Study Settings")

num_subjects = st.sidebar.number_input(
    "Number of Subjects",
    min_value=1,
    max_value=15,
    value=5,
    step=1
)

daily_hours = st.sidebar.number_input(
    "Daily Study Hours",
    min_value=1,
    max_value=24,
    value=5,
    step=1
)

exam_days = st.sidebar.number_input(
    "Days Until Exams",
    min_value=1,
    max_value=365,
    value=30,
    step=1
)

# Calculate total available hours
total_hours = daily_hours * exam_days

# Dashboard metrics
st.subheader("📊 Your Study Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Subjects", num_subjects)
col2.metric("Daily Study Hours", f"{daily_hours} hrs")
col3.metric("Total Available Hours", f"{total_hours} hrs")

st.divider()

# Subject allocation
st.subheader("📖 Allocate Hours to Each Subject")

st.write(
    "Use the sliders to distribute your total study hours "
    "among your subjects."
)

# Default equal allocation
default_hours = total_hours // num_subjects

subject_names = []
subject_hours = []

for i in range(num_subjects):

    col1, col2 = st.columns([1, 3])

    with col1:
        subject = st.text_input(
            f"Subject {i + 1}",
            value=f"Subject {i + 1}",
            key=f"name_{i}"
        )

    with col2:
        hours = st.slider(
            f"Study hours for {subject}",
            min_value=0,
            max_value=total_hours,
            value=min(default_hours, total_hours),
            key=f"hours_{i}"
        )

    subject_names.append(subject)
    subject_hours.append(hours)

# Calculate allocated hours
allocated_hours = sum(subject_hours)
remaining_hours = total_hours - allocated_hours

st.divider()

# Results
st.subheader("🎯 Study Plan Results")

col1, col2, col3 = st.columns(3)

col1.metric("Available Hours", f"{total_hours} hrs")
col2.metric("Allocated Hours", f"{allocated_hours} hrs")
col3.metric(
    "Remaining Hours",
    f"{remaining_hours} hrs",
    delta=f"{remaining_hours} hrs"
)

# Display subject-wise metrics
st.subheader("📈 Subject-wise Study Hours")

columns = st.columns(3)

for i, (subject, hours) in enumerate(
    zip(subject_names, subject_hours)
):
    with columns[i % 3]:
        st.metric(
            label=subject,
            value=f"{hours} hrs",
            delta=f"{(hours / total_hours) * 100:.1f}%"
        )

# Progress bar
st.subheader("📅 Study Allocation Progress")

progress = allocated_hours / total_hours

st.progress(progress)

st.write(f"{progress * 100:.1f}% of available study hours allocated.")

# Validation message
if allocated_hours > total_hours:
    st.error("Your allocated hours exceed your available study hours!")

elif allocated_hours == total_hours:
    st.success("🎉 Perfect! All available study hours are allocated.")

else:
    st.info(
        f"You still have {remaining_hours} hours available "
        "to distribute among your subjects."
    )

# Footer
st.divider()

st.caption(
    "Made with ❤️ using Python and Streamlit | Smart Student Planner"
)
