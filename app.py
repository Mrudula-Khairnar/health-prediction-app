import streamlit as st
import pandas as pd
from datetime import date

from database import *
from model import *

create_table()

st.title("Health Prediction Application")

menu = [
    "Add Patient",
    "View Patients",
    "Update Patient",
    "Delete Patient"
]

choice = st.sidebar.selectbox("Menu", menu)

# ADD PATIENT
if choice == "Add Patient":

    st.subheader("Patient Details")

    name = st.text_input("Full Name")

    dob = st.date_input(
        "Date of Birth",
        min_value=date(1900, 1, 1),
        max_value=date.today()
    )

    email = st.text_input("Email Address")

    glucose = st.number_input("Glucose")

    haemoglobin = st.number_input("Haemoglobin")

    cholesterol = st.number_input("Cholesterol")

    if st.button("Save"):

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        insert_patient(
            (
                name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )
        )

        st.success("Patient Added Successfully")
        st.write("Prediction:", remarks)

# VIEW PATIENTS
elif choice == "View Patients":

    data = get_patients()

    df = pd.DataFrame(
        data,
        columns=[
            "ID",
            "Name",
            "DOB",
            "Email",
            "Glucose",
            "Haemoglobin",
            "Cholesterol",
            "Remarks"
        ]
    )

    st.dataframe(df)

# UPDATE PATIENT
elif choice == "Update Patient":

    st.subheader("Update Patient")

    patient_id = st.number_input(
        "Patient ID",
        min_value=1,
        step=1
    )

    name = st.text_input("Full Name")

    dob = st.date_input(
        "Date of Birth",
        min_value=date(1900, 1, 1),
        max_value=date.today()
    )

    email = st.text_input("Email Address")

    glucose = st.number_input("Glucose")

    haemoglobin = st.number_input("Haemoglobin")

    cholesterol = st.number_input("Cholesterol")

    if st.button("Update"):

        remarks = predict_health(
            glucose,
            haemoglobin,
            cholesterol
        )

        update_patient(
            (
                name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks,
                patient_id
            )
        )

        st.success("Patient Updated Successfully")
        st.write("Updated Prediction:", remarks)

# DELETE PATIENT
elif choice == "Delete Patient":

    patient_id = st.number_input(
        "Patient ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        delete_patient(patient_id)

        st.success("Record Deleted Successfully")