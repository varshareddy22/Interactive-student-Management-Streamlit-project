# Interactive Student Management System

This is a Streamlit-based MCA mini project based on the supplied project specification.

## Features

- Add student records
- Update student records
- Delete student records
- Search student records
- Input validation using exception handling
- OOP concepts:
  - Class
  - Inheritance
  - Polymorphism
- JSON file storage and retrieval
- User-friendly Streamlit web interface
- Dashboard with student statistics

## Files

- `app.py` - main Streamlit application
- `students.json` - student data file (created/updated automatically)
- `requirements.txt` - required Python package

## Run on a laptop

1. Install Python.
2. Open Command Prompt/Terminal in this folder.
3. Install Streamlit:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
streamlit run app.py
```

5. Open the local URL shown by Streamlit, usually:

`http://localhost:8501`

## Deploy with Streamlit Community Cloud

Upload `app.py`, `requirements.txt`, and `students.json` to a GitHub repository.

Then create a Streamlit Community Cloud app and select `app.py` as the main file.

## OOP used in this project

`Person` is the base class. `Student` inherits from `Person`.

The `display_info()` method is overridden in `Student`, demonstrating polymorphism.

## Exception handling

The custom `ValidationError` exception is used to validate:

- Empty Student ID/name
- Age
- Course
- Year
- 10-digit phone number
- Email format
- Duplicate Student ID

## Data storage

Student records are stored in `students.json`, so the application can retrieve records when it starts again.
