<<<<<<< HEAD
# Student Management System

A Python and MySQL-based Student Management System developed as a beginner-level project.

## Features

1. Add New Student
2. View All Students
3. Search Student
4. Update Student Details
5. Delete Student
6. Change Student Roll Number
7. Exit Application

## Technologies Used

- Python
- MySQL
- MySQL Connector
- Visual Studio Code
- Ubuntu (WSL)

## Project Structure

```text
Student_Management_System/
├── src/
│   ├── main.py
│   └── db_connection.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/nayakayush639-coder/Student_Management_System.git
```

### 2. Open the project folder

```bash
cd Student_Management_System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL

Create the `BCA_DATABASE` database and the required `STUDENT` table.

Configure your MySQL credentials in `src/db_connection.py`.

### 7. Run the application

```bash
python -m src.main
```

## Learning Objectives

- Python programming
- MySQL database connectivity
- CRUD operations
- Input validation
- Exception handling

## Author

Ayush Nayak

BCA Student
