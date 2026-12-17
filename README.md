# ✈️ Flight Delay Prediction Based on Aviation Big Data and Machine Learning

A Django-based web application that uses aviation-related data and a machine learning prediction workflow to estimate potential flight delays.

## 📌 Project Overview

Flight delays can affect passengers, airlines, and airport operations. This project explores how aviation data and machine learning can be used to support flight delay prediction.

The application provides a web interface where users can enter flight-related information and receive a prediction.

## 🚀 Features

- Web-based application built with Django.
- Flight information input through a user interface.
- Backend integration with Python and Django.
- MySQL database integration.
- Flight delay prediction workflow.
- Separate Django applications for users and service providers.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Machine Learning | Prediction workflow |
| MySQL | Database |
| HTML & CSS | Frontend |
| JavaScript | Client-side functionality |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Flight_Delay_Prediction/
│
├── flight_delay_prediction/
│   ├── manage.py
│   ├── flight_delay_prediction/
│   ├── Remote_User/
│   └── Service_Provider/
│
├── Flight_Delay.xlsx
├── flight_delay_prediction.sql
├── DataStructure.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shruthireddy6/Flight-Delay-Prediction.git
```

### 2. Navigate to the project folder

```bash
cd Flight-Delay-Prediction
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

Install the Python packages required by the project.

### 5. Configure environment variables

Create a `.env` file in the project root and configure your local Django secret key and database credentials.

**Never upload your `.env` file or database passwords to GitHub.**

### 6. Run database migrations

```bash
python3 flight_delay_prediction/manage.py migrate
```

### 7. Start the development server

```bash
python3 flight_delay_prediction/manage.py runserver
```

### 8. Open the application

Visit:

`http://127.0.0.1:8000/`

## 🎯 Project Objective

To explore the application of machine learning and aviation data in predicting flight delays through a web-based system.

## 👩‍💻 Author

**Nomula Shruthi**

Computer Science Student

- GitHub: [shruthireddy6](https://github.com/shruthireddy6)

---

*Academic project developed as part of the Computer Science curriculum.*
GitHub: https://github.com/shruthireddy6
