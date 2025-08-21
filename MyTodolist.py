import streamlit as st
from datetime import date

# Custom CSS for compact styling
st.markdown("""
<style>
    .compact-header {
        font-size: 1.2rem !important;
        margin-bottom: 0.5rem !important;
    }
    .compact-subheader {
        font-size: 1rem !important;
        margin-bottom: 0.3rem !important;
        font-weight: bold !important;
    }
    .compact-text {
        font-size: 0.9rem !important;
        margin-bottom: 0.2rem !important;
    }
    .compact-metric {
        font-size: 0.8rem !important;
    }
    .compact-divider {
        margin: 0.5rem 0 !important;
    }
    .compact-section {
        margin-bottom: 0.5rem !important;
    }
</style>
""", unsafe_allow_html=True)

# Header with title and date
st.markdown(
    f"<h1 style='text-align: center; color: #1f77b4; margin-bottom: 0.5rem; font-size: 2rem;'>📋 To-Do List</h1>",
    unsafe_allow_html=True
)

# Get today's date for the header
today_date = date.today()
st.markdown(
    f"<h2 style='text-align: center; color: #666; margin-bottom: 1rem; font-size: 1.3rem;'>📅 {today_date.strftime('%A, %B %d, %Y')}</h2>",
    unsafe_allow_html=True
)

# Sidebar for name input (top left)
with st.sidebar:
    st.markdown('<p class="compact-header">User Information</p>', unsafe_allow_html=True)
    user_name = st.text_input("Enter your name:", placeholder="Your name here")
    
    if user_name:
        st.success(f"Welcome, {user_name}!")
    else:
        st.info("Please enter your name to get started.")
    
    # Date picker in sidebar under user information
    st.markdown('<hr class="compact-divider">', unsafe_allow_html=True)
    st.markdown('<p class="compact-subheader">📅 Select Date</p>', unsafe_allow_html=True)
    selected_date = st.date_input(
        "Choose the date for your to-do list:",
        value=date.today(),
        format="MM/DD/YYYY",
        help="Select the date for which you want to manage your tasks"
    )
    
    # Add statistics under user details
    st.markdown('<hr class="compact-divider">', unsafe_allow_html=True)
    st.markdown('<p class="compact-subheader">📊 Total Statistics</p>', unsafe_allow_html=True)
    
    # Calculate statistics
    total_tasks = len(st.session_state.get('tasks', []))
    completed_count = len([t for t in st.session_state.get('tasks', []) if t.get("completed", False)])
    active_count = total_tasks - completed_count
    
    # Display statistics with better formatting
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Tasks", total_tasks)
        st.metric("Active", active_count)
    with col2:
        st.metric("Completed", completed_count)
        if total_tasks > 0:
            completion_rate = (completed_count / total_tasks) * 100
            st.metric("Completion Rate", f"{completion_rate:.1f}%")
        else:
            st.metric("Completion Rate", "0%")

# Main content area
st.markdown('<hr class="compact-divider">', unsafe_allow_html=True)

# Initialize session state to store tasks and input field
if 'tasks' not in st.session_state:
    st.session_state.tasks = []
if 'task_input' not in st.session_state:
    st.session_state.task_input = ""

# Function to add task
def add_task():
    if st.session_state.task_input.strip():
        st.session_state.tasks.append({"task": st.session_state.task_input.strip(), "completed": False})
        st.session_state.task_input = ""

# Input field for adding tasks with Enter key support
task = st.text_input(
    "Add a task ",
    key="task_input",
    on_change=add_task,
    placeholder="Type your task and press Enter"
)

# Button to add a task (alternative method)
if st.button("Add Task"):
    if task.strip():
        st.session_state.tasks.append({"task": task.strip(), "completed": False})
        st.session_state.task_input = ""

# Create two-column layout for completed tasks and main todo list
left_col, right_col = st.columns([1, 1])

# Left column - Main Todo List
with left_col:
    st.markdown('<p class="compact-subheader">📝 Active Tasks</p>', unsafe_allow_html=True)
    
    # Filter active (incomplete) tasks
    active_tasks = [t for t in st.session_state.tasks if not t["completed"]]
    
    if active_tasks:
        for i, t in enumerate(active_tasks, start=1):
            task = t["task"]
            completed = t["completed"]
            # Enhanced display with more prominent serial numbers
            checkbox_label = f"**{i}.** {task}"
            t["completed"] = st.checkbox(checkbox_label, value=completed)
    else:
        st.info("No active tasks")

# Right column - Completed Tasks for the Day
with right_col:
    st.markdown('<p class="compact-subheader">✅ Completed Tasks</p>', unsafe_allow_html=True)
    
    # Filter completed tasks
    completed_tasks = [t for t in st.session_state.tasks if t["completed"]]
    
    if completed_tasks:
        for i, task in enumerate(completed_tasks, start=1):
            st.markdown(f"**{i}.** {task['task']}")
    else:
        st.info("No completed tasks for today")

# Buttons at the bottom
col1, col2 = st.columns(2)

with col1:
    # Button to clear completed tasks
    if st.button("Clear Completed Tasks"):
        st.session_state.tasks = [t for t in st.session_state.tasks if not t["completed"]]

with col2:
    # Button to clear all tasks
    if st.button("Clear All Tasks"):
        st.session_state.tasks = []