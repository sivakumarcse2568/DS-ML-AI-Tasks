import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦",
    layout="wide"
)

model = joblib.load("model/loan_prediction_model.pkl")


st.title("🏦 AI-Based Loan Approval Prediction System")
st.write("Enter the applicant details to predict loan approval.")

st.divider()

col1, col2 = st.columns(2)

with col1:

    st.subheader("Personal Details")
    gender = st.selectbox("Gender",["Male","Female"])
    married = st.selectbox("Married",["Yes","No"])
    dependents = st.selectbox("Dependents",["0","1","2","3+"])
    education = st.selectbox("Education",["Graduate","Not Graduate"])
    self_employed = st.selectbox("Self Employed",["Yes","No"])

with col2:

    st.subheader("Financial Details")
    applicant_income = st.number_input("Applicant Income",min_value=0)
    coapplicant_income = st.number_input("Coapplicant Income",min_value=0.0)
    loan_amount = st.number_input("Loan Amount",min_value=0.0)
    loan_term = st.number_input("Loan Amount Term",min_value=0.0)

st.divider()

st.subheader("Other Details")

col3, col4 = st.columns(2)

with col3:

    credit_history = st.selectbox("Credit History",[1.0, 0.0])

with col4:

    property_area = st.selectbox(
        "Property Area",
        ["Urban","Rural","Semiurban"]
    )

st.divider()


if st.button("Predict Loan Status", use_container_width=True):

    if st.button("Reset Application"):
        st.rerun()

    gender_value = 1 if gender == "Male" else 0

    married_value = 1 if married == "Yes" else 0

    dependents_value = ["0", "1", "2", "3+"].index(dependents)

    education_value = 0 if education == "Graduate" else 1

    self_employed_value = 1 if self_employed == "Yes" else 0

    property_value = {
        "Rural": 0,
        "Semiurban": 1,
        "Urban": 2
    }[property_area]
    

    input_data = pd.DataFrame({

        "Gender": [gender_value],
        "Married": [married_value],
        "Dependents": [dependents_value],
        "Education": [education_value],
        "Self_Employed": [self_employed_value],
        "ApplicantIncome": [applicant_income],
        "CoapplicantIncome": [coapplicant_income],
        "LoanAmount": [loan_amount/1000],
        "Loan_Amount_Term": [loan_term],
        "Credit_History": [credit_history],
        "Property_Area": [property_value]
    })

    prediction = model.predict(input_data)

    probability = model.predict_proba(input_data)

    approval_probability = probability[0][1] * 100
    

    st.divider()

    st.header("Loan Prediction Result")

    if prediction[0] == 1:
        st.success("LOAN APPROVED!")
        st.write("Congratulations! Your loan application is predicted to be approved.")
        approval_probability = probability[0][1] * 100

        st.metric(
            label="Loan Approval Probability",
            value=f"{approval_probability:.2f}%"
        )
    else:
        st.error("LOAN REJECTED!")
        st.write("Sorry! Your loan application is predicted to be rejected.")
        rejection_probability = probability[0][0] * 100

        st.metric(
            label="Loan Rejection Probability",
            value=f"{rejection_probability:.2f}%"
        )