
import json
from pathlib import Path
import streamlit as st

DATA_FILE = Path("students.json")


# -----------------------------
# OOP: Base class
# -----------------------------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        return f"{self.name}, Age: {self.age}"


# -----------------------------
# OOP: Inheritance
# -----------------------------
class Student(Person):
    def __init__(self, student_id, name, age, course, year, phone, email):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course
        self.year = year
        self.phone = phone
        self.email = email

    # OOP: Polymorphism
    def display_info(self):
        return (
            f"ID: {self.student_id} | Name: {self.name} | "
            f"Age: {self.age} | Course: {self.course} | "
            f"Year: {self.year}"
        )

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "year": self.year,
            "phone": self.phone,
            "email": self.email,
        }


# -----------------------------
# Exception handling
# -----------------------------
class ValidationError(Exception):
    pass


def validate_student(student_id, name, age, course, year, phone, email):
    if not student_id.strip():
        raise ValidationError("Student ID is required.")

    if not name.strip():
        raise ValidationError("Student name is required.")

    if not age.isdigit() or not (15 <= int(age) <= 100):
        raise ValidationError("Age must be a number between 15 and 100.")

    if not course.strip():
        raise ValidationError("Course is required.")

    if year not in ["1st Year", "2nd Year", "3rd Year"]:
        raise ValidationError("Please select a valid year.")

    if not phone.isdigit() or len(phone) != 10:
        raise ValidationError("Phone number must contain exactly 10 digits.")

    if "@" not in email or "." not in email:
        raise ValidationError("Please enter a valid email address.")


# -----------------------------
# File handling
# -----------------------------
def load_students():
    try:
        if not DATA_FILE.exists():
            return []

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return []


def save_students(students):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(students, file, indent=4)
    except OSError as error:
        raise ValidationError(f"Could not save data: {error}")


def student_exists(student_id, students, ignore_id=None):
    return any(
        s["student_id"].lower() == student_id.lower()
        and s["student_id"].lower() != (ignore_id or "").lower()
        for s in students
    )


# -----------------------------
# Streamlit page configuration
# -----------------------------
st.set_page_config(
    page_title="Interactive Student Management System",
    page_icon="🎓",
    layout="wide",
)

st.title("🎓 Interactive Student Management System")
st.caption("Streamlit Mini Project | Python | OOP | Exception Handling | File Storage")

students = load_students()

# Sidebar navigation
st.sidebar.header("Navigation")
menu = st.sidebar.radio(
    "Choose an operation",
    ["Dashboard", "Add Student", "View / Search", "Update Student", "Delete Student"],
)

# -----------------------------
# Dashboard
# -----------------------------
if menu == "Dashboard":
    st.subheader("Dashboard")

    total = len(students)
    first_year = sum(s["year"] == "1st Year" for s in students)
    second_year = sum(s["year"] == "2nd Year" for s in students)
    third_year = sum(s["year"] == "3rd Year" for s in students)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Students", total)
    c2.metric("1st Year", first_year)
    c3.metric("2nd Year", second_year)
    c4.metric("3rd Year", third_year)

    st.markdown("### Project Features")
    st.write("• Add student records")
    st.write("• Update student records")
    st.write("• Delete student records")
    st.write("• Search student records")
    st.write("• Input validation using exception handling")
    st.write("• Classes, inheritance and polymorphism")
    st.write("• JSON file storage and retrieval")
    st.write("• User-friendly web interface")

    if students:
        st.markdown("### Recent Student Records")
        st.dataframe(students, use_container_width=True)
    else:
        st.info("No student records found. Use 'Add Student' to create a record.")


# -----------------------------
# Add Student
# -----------------------------
elif menu == "Add Student":
    st.subheader("➕ Add Student")

    with st.form("add_student_form"):
        col1, col2 = st.columns(2)

        with col1:
            student_id = st.text_input("Student ID", placeholder="Example: MCA001")
            name = st.text_input("Student Name")
            age = st.text_input("Age")
            course = st.text_input("Course", value="MCA")

        with col2:
            year = st.selectbox("Year", ["1st Year", "2nd Year", "3rd Year"])
            phone = st.text_input("Phone Number")
            email = st.text_input("Email")

        submitted = st.form_submit_button("Add Student", type="primary")

    if submitted:
        try:
            validate_student(student_id, name, age, course, year, phone, email)

            if student_exists(student_id, students):
                raise ValidationError("A student with this ID already exists.")

            student = Student(
                student_id.strip(),
                name.strip(),
                int(age),
                course.strip(),
                year,
                phone.strip(),
                email.strip(),
            )

            students.append(student.to_dict())
            save_students(students)

            st.success("Student added successfully!")
            st.rerun()

        except ValidationError as error:
            st.error(str(error))


# -----------------------------
# View / Search
# -----------------------------
elif menu == "View / Search":
    st.subheader("🔎 View / Search Students")

    search = st.text_input(
        "Search by Student ID, Name, Course or Phone",
        placeholder="Type something to search...",
    )

    if search.strip():
        query = search.lower()
        filtered = [
            s for s in students
            if query in str(s["student_id"]).lower()
            or query in str(s["name"]).lower()
            or query in str(s["course"]).lower()
            or query in str(s["phone"]).lower()
        ]
    else:
        filtered = students

    st.write(f"Records found: **{len(filtered)}**")

    if filtered:
        st.dataframe(filtered, use_container_width=True)
    else:
        st.warning("No matching student records found.")


# -----------------------------
# Update Student
# -----------------------------
elif menu == "Update Student":
    st.subheader("✏️ Update Student")

    if not students:
        st.info("No student records available.")
    else:
        ids = [s["student_id"] for s in students]
        selected_id = st.selectbox("Select Student ID", ids)
        selected = next(s for s in students if s["student_id"] == selected_id)

        with st.form("update_form"):
            col1, col2 = st.columns(2)

            with col1:
                name = st.text_input("Student Name", value=selected["name"])
                age = st.text_input("Age", value=str(selected["age"]))
                course = st.text_input("Course", value=selected["course"])

            with col2:
                year = st.selectbox(
                    "Year",
                    ["1st Year", "2nd Year", "3rd Year"],
                    index=["1st Year", "2nd Year", "3rd Year"].index(selected["year"]),
                )
                phone = st.text_input("Phone Number", value=selected["phone"])
                email = st.text_input("Email", value=selected["email"])

            update_button = st.form_submit_button("Update Student", type="primary")

        if update_button:
            try:
                validate_student(
                    selected_id,
                    name,
                    age,
                    course,
                    year,
                    phone,
                    email,
                )

                selected["name"] = name.strip()
                selected["age"] = int(age)
                selected["course"] = course.strip()
                selected["year"] = year
                selected["phone"] = phone.strip()
                selected["email"] = email.strip()

                save_students(students)
                st.success("Student record updated successfully!")
                st.rerun()

            except ValidationError as error:
                st.error(str(error))


# -----------------------------
# Delete Student
# -----------------------------
elif menu == "Delete Student":
    st.subheader("🗑️ Delete Student")

    if not students:
        st.info("No student records available.")
    else:
        ids = [s["student_id"] for s in students]
        selected_id = st.selectbox("Select Student ID to delete", ids)

        selected = next(s for s in students if s["student_id"] == selected_id)

        st.warning(
            f"You selected: {selected['student_id']} - {selected['name']}"
        )

        if st.button("Delete Student", type="primary"):
            students = [s for s in students if s["student_id"] != selected_id]
            save_students(students)
            st.success("Student deleted successfully!")
            st.rerun()
