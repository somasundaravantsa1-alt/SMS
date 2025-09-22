import streamlit as st
import sqlite3

# Connect to SQLite DB
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll TEXT UNIQUE NOT NULL,
    branch TEXT NOT NULL
)
""")
conn.commit()

st.title("🎓 Student Management System")

# Sidebar menu
menu = ["Add Student", "View Students", "Delete Student"]
choice = st.sidebar.selectbox("Menu", menu)

# Add Student
if choice == "Add Student":
    st.subheader("Add New Student")
    name = st.text_input("Name")
    roll = st.text_input("Roll Number")
    branch = st.text_input("Branch")

    if st.button("Save Student"):
        try:
            cursor.execute("INSERT INTO students (name, roll, branch) VALUES (?, ?, ?)", 
                           (name, roll, branch))
            conn.commit()
            st.success("✅ Student added successfully!")
        except Exception as e:
            st.error(f"Error: {e}")

# View Students
elif choice == "View Students":
    st.subheader("Student Records")
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if rows:
        st.table(rows)
    else:
        st.info("No students found.")

# Delete Student
elif choice == "Delete Student":
    st.subheader("Delete a Student")
    roll = st.text_input("Enter Roll Number to Delete")
    if st.button("Delete"):
        cursor.execute("DELETE FROM students WHERE roll=?", (roll,))
        conn.commit()
        st.warning(f"Deleted student with Roll No: {roll}")
