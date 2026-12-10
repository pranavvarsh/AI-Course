
import streamlit as st

# Page title
st.title("Student Grade Manager")
st.write("Add up to 5 students and manage their grades.")

# Initialize student records
if "students" not in st.session_state:
    st.session_state["students"] = []


# Function to calculate grade (same as Day 2)
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# Add student form
st.subheader("Add a Student")

if len(st.session_state["students"]) < 5:

    with st.form("add_student_form"):
        name = st.text_input("Student Name")

        mark = st.number_input(
            "Enter Marks (0-100)",
            min_value=0,
            max_value=100,
            step=1
        )

        submitted = st.form_submit_button("Add Student")

        if submitted:
            name = name.strip()

            if not name:
                st.error("Student name cannot be empty.")
            else:
                student = {
                    "name": name,
                    "mark": mark
                }

                st.session_state["students"].append(student)

                if len(st.session_state["students"]) == 5:
                    st.success("All 5 students have been added!")
                else:
                    st.success("Student added successfully!")


# Display student results
st.subheader("Student Results")

if st.session_state["students"]:

    results = []
    marks = []

    for student in st.session_state["students"]:
        name = student["name"]
        mark = student["mark"]
        grade = get_grade(mark)

        results.append({
            "Name": name,
            "Mark": mark,
            "Grade": grade
        })

        marks.append(mark)

    # Display student table
    st.table(results)

    # Calculate class statistics
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    # Display statistics
    st.subheader("Class Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Class Average", f"{average:.1f}")
    col2.metric("Highest Mark", highest)
    col3.metric("Lowest Mark", lowest)

    # Stop execution after 5 students
    if len(st.session_state["students"]) == 5:
        st.success("Assignment completed successfully!")
        st.info("All 5 student records have been entered. Application stopped.")

        st.stop()

else:
    st.info("No students have been added yet.")
