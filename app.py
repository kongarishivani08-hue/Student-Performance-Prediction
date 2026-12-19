
import streamlit as st
import pandas as pd
import pickle

# Load our trained model
with open("student_model.pkl", "rb") as file:
    model = pickle.load(file)

# Website title
st.title("Student Performance Prediction")

st.write("Enter student details to predict the final grade.")

# Take student information
studytime = st.number_input("Study Time", min_value=1, max_value=4, value=2)

failures = st.number_input("Previous Failures", min_value=0, max_value=4, value=0)

absences = st.number_input("Number of Absences", min_value=0, max_value=100, value=2)

G1 = st.number_input("First Period Grade (G1)", min_value=0, max_value=20, value=12)

G2 = st.number_input("Second Period Grade (G2)", min_value=0, max_value=20, value=14)

# Prediction button
if st.button("Predict Final Grade"):

    new_student = pd.DataFrame({
        "studytime": [studytime],
        "failures": [failures],
        "absences": [absences],
        "G1": [G1],
        "G2": [G2]
    })

    prediction = model.predict(new_student)

    st.success(f"Predicted Final Grade: {prediction[0]:.2f} / 20")
