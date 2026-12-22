# Student Management System

A menu-driven command-line application for managing student records. Records are stored locally in `students.json`.

## Features

- Add student records with unique IDs
- View and search records by student ID or name
- Update student details
- Delete records with confirmation
- Validate age and marks before saving
- Persist data as formatted JSON

## Requirements

- Python 3.9 or later
- No third-party packages required

## Run

From this repository folder:

```powershell
python student_management.py
```

Choose an option from the menu. The application creates `students.json` alongside the Python file when it first saves a record.

## Student record format

```json
{
  "id": "S101",
  "name": "Asha Kumar",
  "age": 20,
  "department": "Computer Science",
  "marks": 88.5
}
```

Age must be between 5 and 100, and marks must be between 0 and 100.
