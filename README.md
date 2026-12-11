🏥 Hospital Management System

A web-based Hospital Management System developed using Python and Django. This application helps manage hospital operations, patient information, doctor details, and appointments through an easy-to-use interface.

✨ Key Features

🔐 Admin and User Login

- Separate access for Admin and Users.
- Login functionality.

👨‍⚕️ Doctor Management

- Manage doctor information.
- Doctor dashboard.

🏥 Patient Management

- Patient registration.
- Manage patient information.
- Patient dashboard.

📅 Appointment Management

- Book appointments.
- Update appointment details.
- Delete appointments.
- Manage appointment records.

🗄️ Database Management

- SQLite3 database integration.
- Store and manage application data.

🛠️ Technologies Used

- Backend: Python, Django
- Frontend: HTML, CSS, JavaScript
- Database: SQLite3
- Code Editor: Visual Studio Code
- Version Control: Git and GitHub

📂 Project Structure

Hospital-Management-System/
│
├── HospitalManageMent/
│   ├── hospital/
│   │   ├── migrations/
│   │   ├── static/
│   │   ├── templates/
│   │   ├── admin.py
│   │   ├── models.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── HospitalManageMent/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   └── manage.py
│
├── .gitignore
├── README.md
└── hospital.py

⚙️ Installation and Setup

1. Clone the Repository

git clone https://github.com/dikshachaturvedi06559-lang/Hospital-Management-System.git

2. Open Project Folder

cd Hospital-Management-System

3. Create Virtual Environment

python -m venv venv

4. Activate Virtual Environment (Windows)

venv\Scripts\activate

5. Install Django

pip install django

6. Apply Database Migrations

python manage.py migrate

7. Run Development Server

python manage.py runserver

8. Open in Browser

http://127.0.0.1:8000/

🎯 Project Objective

The main objective of this project is to simplify hospital management activities by providing a digital platform for managing patients, doctors, and appointments.

👩‍💻 Developer

Diksha Chaturvedi

Python | Django | Web Development

📌 Project Type

Academic / Learning Project

---

⭐ If you like this project, don't forget to give it a star!