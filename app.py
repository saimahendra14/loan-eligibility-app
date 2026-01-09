import streamlit as st
import joblib
import numpy as np

# Load the trained model
model = joblib.load("loan_model.pkl")

st.title("🏦 Loan Eligibility Prediction App")
st.write("Enter the applicant details to check loan approval status.")

# -------------------------------
# USER INPUT SECTIONS
# -------------------------------

gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_emp = st.selectbox("Self Employed", ["Yes", "No"])

app_income = st.number_input("Applicant Income", min_value=0)
loan_amt = st.number_input("Loan Amount", min_value=0)
loan_term = st.number_input("Loan Amount Term (in days)", min_value=0)

credit = st.selectbox("Credit History (1 = Good, 0 = Bad)", [1, 0])
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

# ---------------------------------
# ENCODING (same as training model)
# ---------------------------------

gender = 1 if gender == "Male" else 0
married = 1 if married == "Yes" else 0
education = 1 if education == "Graduate" else 0
self_emp = 1 if self_emp == "Yes" else 0

property_mapping = {"Rural": 0, "Semiurban": 1, "Urban": 2}
property_area = property_mapping[property_area]

# ---------------------------------
# PREDICTION INPUT
# ---------------------------------

features = np.array([[gender, married, education, self_emp,
                      app_income, loan_amt, loan_term,
                      credit, property_area]])

# ---------------------------------
# PREDICT BUTTON
# ---------------------------------

if st.button("Check Loan Eligibility"):
    prediction = model.predict(features)

    if prediction[0] == 1:
        st.success("✔ Loan Approved!")
    else:
        st.error("✘ Loan Not Approved")
