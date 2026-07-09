import streamlit as st
import pandas as pd
import joblib

model = joblib.load("ml/models/fraud_detection_model.pkl")

features = joblib.load("ml/models/model_features.pkl")

st.title("🏥 Healthcare Fraud Detection")

st.write("Predict whether a healthcare provider is potentially fraudulent.")

Total_Inpatient_Claims = st.number_input(
    "Total Inpatient Claims",
    min_value=0.0
)

Total_Outpatient_Claims = st.number_input(
    "Total Outpatient Claims",
    min_value=0.0
)

Total_Inpatient_Reimbursement = st.number_input(
    "Total Inpatient Reimbursement",
    min_value=0.0
)

Avg_Inpatient_Reimbursement = st.number_input(
    "Average Inpatient Reimbursement",
    min_value=0.0
)

Total_Outpatient_Reimbursement = st.number_input(
    "Total Outpatient Reimbursement",
    min_value=0.0
)

Avg_Outpatient_Reimbursement = st.number_input(
    "Average Outpatient Reimbursement",
    min_value=0.0
)

Unique_Beneficiaries = st.number_input(
    "Unique Beneficiaries",
    min_value=1
)

Average_Patient_Age = st.number_input(
    "Average Patient Age",
    min_value=0.0
)

Male_Patients = st.number_input(
    "Male Patients",
    min_value=0.0
)

Female_Patients = st.number_input(
    "Female Patients",
    min_value=0.0
)

Average_Chronic_Diseases = st.number_input(
    "Average Chronic Diseases",
    min_value=0.0
)

Total_Claims = st.number_input(
    "Total Claims",
    min_value=0.0
)

Claims_Per_Beneficiary = st.number_input(
    "Claims Per Beneficiary",
    min_value=0.0
)

Total_Reimbursement = st.number_input(
    "Total Reimbursement",
    min_value=0.0
)

Reimbursement_Per_Beneficiary = st.number_input(
    "Reimbursement Per Beneficiary",
    min_value=0.0
)

Inpatient_Ratio = st.number_input(
    "Inpatient Ratio",
    min_value=0.0
)

Outpatient_Ratio = st.number_input(
    "Outpatient Ratio",
    min_value=0.0
)

if st.button("Predict Fraud"):

    input_data = pd.DataFrame([[
        Total_Inpatient_Claims,
        Total_Outpatient_Claims,
        Total_Inpatient_Reimbursement,
        Avg_Inpatient_Reimbursement,
        Total_Outpatient_Reimbursement,
        Avg_Outpatient_Reimbursement,
        Unique_Beneficiaries,
        Average_Patient_Age,
        Male_Patients,
        Female_Patients,
        Average_Chronic_Diseases,
        Total_Claims,
        Claims_Per_Beneficiary,
        Total_Reimbursement,
        Reimbursement_Per_Beneficiary,
        Inpatient_Ratio,
        Outpatient_Ratio
    ]], columns=features)

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    if prediction == 1:
        st.error("⚠️ Potential Fraud Detected")
    else:
        st.success("✅ No Fraud Detected")

    st.write(f"Fraud Probability: {probability:.2%}")