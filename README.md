# Health Prediction Application

## Overview

The Health Prediction Application is a Streamlit-based web application that allows healthcare staff to manage patient records and predict potential health risks based on basic medical parameters.

## Features

* Add Patient Records
* View Patient Records
* Update Patient Records
* Delete Patient Records
* Health Risk Prediction
* SQLite Database Storage

## Technologies Used

* Python
* Streamlit
* SQLite
* Pandas

## Health Prediction Logic

The application predicts:

* Diabetes Risk (Glucose > 140)
* Anaemia Risk (Haemoglobin < 12)
* High Cholesterol Risk (Cholesterol > 240)

## How to Run

Install dependencies:

pip install -r requirements.txt

Run the application:

python -m streamlit run app.py

## Author

Mrudula Khairnar
