Week 11 – Streamlit Dashboard

Overview

This week focuses on building web applications using Streamlit and Python. It introduces how to create a dashboard, display data, organise pages and handle user interactions.

Topics Covered

Introduction to Streamlit

Creating a Streamlit application

Displaying text and data

Using buttons and forms

Managing session state

Creating multiple pages

Handling user login

Displaying warnings and messages

Folder Structure

Week 11 - Streamlit Dashboard/
│
├── app_model/
│   ├── __init__.py
│   ├── db.py
│   └── records.py
│
├── pages/
│
├── practice/
│
├── tests/
│
├── main.py
├── load_data.py
├── requirements.txt
└── test.py

Main Files

main.py – Main Streamlit application.

load_data.py – Loads the data used by the application.

app_model/ – Contains database and record management files.

pages/ – Contains additional application pages.

practice/ – Contains practice files and examples.

tests/ – Contains tests for checking the application.

test.py – Contains additional testing code.

requirements.txt – Lists the Python packages required.

Running the Application

Open the project folder in VS Code.

Activate the virtual environment.

Install the required packages:

pip install -r requirements.txt

Run the application:

streamlit run main.py

Purpose

The purpose of this week is to understand how Python and Streamlit can be used together to create an interactive dashboard and manage application data.

Ritesh Shrivastava
M01152788
