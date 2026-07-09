# 🏥 Healthcare Fraud Detection using Machine Learning

## 📌 Project Overview

Healthcare fraud causes significant financial losses every year by allowing fraudulent providers to submit false or exaggerated insurance claims. This project builds a machine learning model to identify healthcare providers that are potentially fraudulent based on historical claim patterns.

The project follows a complete end-to-end machine learning workflow including data understanding, feature engineering, exploratory data analysis (EDA), model building, evaluation, and deployment using Streamlit.

---

## 🎯 Problem Statement

Develop a machine learning model capable of predicting whether a healthcare provider is likely to be involved in fraudulent activities using Medicare claims data.

Target Variable:

- **PotentialFraud**
  - Yes (Fraud)
  - No (Not Fraud)

---

## 📂 Dataset

The project uses four datasets:

- Beneficiary Data
- Inpatient Claims
- Outpatient Claims
- Provider Labels

The provider dataset contains the fraud labels used for supervised learning.

---

## 🛠️ Project Workflow

```
Data Understanding
        ↓
Feature Engineering
        ↓
Exploratory Data Analysis
        ↓
Model Training
        ↓
Model Evaluation
        ↓
Model Saving
        ↓
Streamlit Web Application
```

---

## ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook
- Git & GitHub

---

## 📊 Feature Engineering

Several provider-level features were created from raw claim data.

Examples include:

- Total Inpatient Claims
- Total Outpatient Claims
- Total Claims
- Total Reimbursement
- Average Inpatient Reimbursement
- Average Outpatient Reimbursement
- Unique Beneficiaries
- Average Patient Age
- Male Patients
- Female Patients
- Average Chronic Diseases
- Claims per Beneficiary
- Reimbursement per Beneficiary
- Inpatient Ratio
- Outpatient Ratio

Final Dataset:

- **5410 Providers**
- **17 Engineered Features**

---

## 📈 Exploratory Data Analysis

EDA was performed to understand:

- Fraud distribution
- Feature distributions
- Outliers
- Skewness
- Correlation between variables
- Relationship between engineered features and fraud

### Fraud Distribution

- Non-Fraud Providers: **4904 (90.65%)**
- Fraud Providers: **506 (9.35%)**

---

## 🤖 Machine Learning Models

The following models were trained and evaluated:

- Logistic Regression
- Random Forest Classifier

Random Forest produced the best performance.

---

## 📊 Final Model Performance (Random Forest)

| Metric | Score |
|---------|--------|
| Accuracy | **93.07%** |
| Precision | **60.83%** |
| Recall | **72.28%** |
| F1 Score | **66.06%** |
| ROC-AUC | **95.04%** |

---

## ⭐ Top Important Features

The Random Forest model identified the following features as the most important:

1. Total Reimbursement
2. Total Inpatient Reimbursement
3. Total Inpatient Claims
4. Average Inpatient Reimbursement
5. Inpatient Ratio

---

## 🌐 Streamlit Web Application

A simple Streamlit application was developed where users can:

- Enter provider statistics
- Predict whether the provider is potentially fraudulent
- View fraud probability

Run locally:

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
healthcare-fraud-detection/
│
├── app.py
├── README.md
├── requirements.txt
│
├── ml/
│   ├── data/
│   ├── models/
│   │   ├── fraud_detection_model.pkl
│   │   └── model_features.pkl
│   │
│   └── notebooks/
│       ├── 01_Data_Understanding.ipynb
│       ├── 02_Feature_Engineering.ipynb
│       ├── 03_EDA.ipynb
│       ├── 04_Model_Training.ipynb
│       ├── 05_Model_Evaluation.ipynb
│       └── 06_Model_Saving.ipynb
```

---

## 🚀 Future Improvements

- Hyperparameter tuning
- XGBoost and LightGBM models
- Explainability using SHAP
- Model deployment on Streamlit Cloud
- Real-time fraud prediction API

---

## 👩‍💻 Author

**Swapna Kumbar**

Computer Science Engineering Student

Passionate about Machine Learning, Data Science, and AI.

GitHub:
https://github.com/Swapna-2005-kumbar