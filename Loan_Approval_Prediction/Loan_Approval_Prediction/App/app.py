import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import joblib
from pathlib import Path

# 1. PAGE CONFIGURATION

st.set_page_config(
    page_title="LendWise | Loan Intelligence",
    page_icon="🏦",
    layout="wide"
)

# 2. LOAD DATASET AND MODEL

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset" / "loan_data.csv"
MODEL_PATH = BASE_DIR / "model" / "loan_prediction_model.pkl"
data = pd.read_csv(DATA_PATH)
model = joblib.load(MODEL_PATH)

# 3. CUSTOM CSS - COMPLETE VISIBILITY FIX

st.markdown("""
<style>
/* MAIN BACKGROUND */
.stApp {
    background-color: #F4F7FB !important;
    color: #263746 !important;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
/* MAIN PAGE TEXT */
.stApp p,
.stApp li {
    color: #263746 !important;
}
[data-testid="stMarkdownContainer"] p {
    color: #34495E !important;
}
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #526579 !important;
}
/* HEADINGS */
.stApp h1 {
    color: #16324F !important;
    font-size: 32px !important;
    font-weight: 700 !important;
}
.stApp h2,
.stApp h3 {
    color: #24476B !important;
    font-weight: 650 !important;
}
/* KPI CARDS */
[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 22px !important;
    border-radius: 12px !important;
    border: 1px solid #DCE5EF !important;
    box-shadow: 0 3px 10px rgba(0,0,0,0.05) !important;
}
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #34495E !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #16324F !important;
    font-size: 29px !important;
    font-weight: 700 !important;
}
/* INPUT LABELS */
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p {
    color: #263746 !important;
    font-weight: 600 !important;
}
/* DROPDOWNS */
[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #AAB8C7 !important;
    border-radius: 8px !important;
}
[data-baseweb="select"] input,
[data-baseweb="select"] span {
    color: #263746 !important;
}
[data-baseweb="select"] svg {
    fill: #263746 !important;
}
/* DROPDOWN OPTIONS */
[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}
[data-baseweb="popover"] li,
[data-baseweb="menu"] li,
[role="option"] {
    background-color: #FFFFFF !important;
    color: #263746 !important;
}
[role="option"]:hover {
    background-color: #E8F1F8 !important;
    color: #16324F !important;
}
/* NUMBER INPUTS */
[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #263746 !important;
    border: 1px solid #AAB8C7 !important;
}
/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #142B45 !important;
}
/* SIDEBAR TITLE - LENDWISE */
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1 span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h1 span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-size: 32px !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}
/* SIDEBAR OTHER HEADINGS */
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
/* SIDEBAR DESCRIPTION */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #E2EAF2 !important;
    -webkit-text-fill-color: #E2EAF2 !important;
    opacity: 1 !important;
}
/* SIDEBAR NAVIGATION */

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] label p,
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}
/* BUTTONS */
.stButton > button {
    background-color: #176B87 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 20px !important;
    font-weight: 600 !important;
}
.stButton > button:hover {
    background-color: #12536B !important;
    color: #FFFFFF !important;
}
/* TABLES */
[data-testid="stMarkdownContainer"] table {
    width: 100%;
    border-collapse: collapse;
    background-color: #FFFFFF;
}
[data-testid="stMarkdownContainer"] th {
    background-color: #16324F !important;
    color: #FFFFFF !important;
    padding: 10px;
}
[data-testid="stMarkdownContainer"] td {
    background-color: #FFFFFF !important;
    color: #263746 !important;
    padding: 9px;
    border-bottom: 1px solid #E5EAF0;
}
/* DIVIDERS */
hr {
    border-color: #DCE5EF !important;
}
/* ALERTS */
.stAlert {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# 4. SIDEBAR NAVIGATION

st.sidebar.title("🏦 LendWise")
st.sidebar.write("Loan Intelligence System")
st.sidebar.divider()
page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Loan Prediction",
        "Portfolio Insights",
        "About Project"
    ]
)
st.sidebar.divider()
st.sidebar.caption("AI-Powered Loan Analysis")

# 5. DASHBOARD

if page == "Dashboard":
    st.title("Loan Origination Dashboard")
    st.markdown("""
    <p style="color:#526579 !important; font-size:16px;">
    Welcome to LendWise. Monitor loan applications,
    approval trends and financial indicators through
    a unified dashboard.
    </p>
    """, unsafe_allow_html=True)
    st.divider()

    # KPI CALCULATIONS

    total = len(data)
    approved = (data["Loan_Status"] == "Y").sum()
    rejected = (data["Loan_Status"] == "N").sum()
    approval_rate = (
        (approved / total) * 100 if total > 0 else 0
    )

    # KPI CARDS

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Applications", f"{total:,}")
    with col2:
        st.metric("Approved Applications", f"{approved:,}")
    with col3:
        st.metric("Rejected Applications", f"{rejected:,}")
    with col4:
        st.metric("Approval Rate", f"{approval_rate:.2f}%")
    st.divider()

    # DASHBOARD CHARTS

    left_col, right_col = st.columns(2)
    with left_col:
        st.subheader("Loan Approval Distribution")
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.pie(
            [approved, rejected],
            labels=["Approved", "Rejected"],
            autopct="%1.1f%%",
            startangle=90,
            wedgeprops={"width": 0.4}
        )
        ax.set_title("Approved vs Rejected Applications")
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    with right_col:
        st.subheader("Applications by Property Area")
        property_count = data["Property_Area"].value_counts()
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.barh(
            property_count.index,
            property_count.values
        )
        ax.set_xlabel("Number of Applications")
        ax.set_ylabel("Property Area")
        ax.set_title("Property Area Distribution")
        fig.tight_layout()
        st.pyplot(fig,use_container_width=True)
        plt.close(fig)
    st.divider()

    # DATASET PREVIEW

    st.subheader("Dataset Overview")
    st.markdown("""
    <p style="color:#526579 !important;">
    A preview of the loan application records used
    for analysis and model development.
    </p>
    """, unsafe_allow_html=True)
    st.markdown(
        data.head(10).to_html(index=False, border=0),
        unsafe_allow_html=True
    )

# 6. LOAN PREDICTION

elif page == "Loan Prediction":
    st.title("Loan Approval Prediction")
    st.markdown("""
    <p style="color:#526579 !important; font-size:16px;">
    Enter the applicant information to predict the loan
    application status using our trained Machine Learning model.
    </p>
    """, unsafe_allow_html=True)
    st.divider()
    
    # PERSONAL INFORMATION

    st.subheader("Personal Information")
    st.markdown("""
    <p style="color:#526579 !important;">
    Provide the applicant's basic personal details.
    </p>
    """, unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        gender = st.selectbox(
            "Gender",
            ["Male", "Female"]
        )
        married = st.selectbox(
            "Marital Status",
            ["Yes", "No"]
        )
        dependents = st.selectbox(
            "Number of Dependents",
            ["0", "1", "2", "3+"]
        )
    with col2:
        education = st.selectbox(
            "Education",
            ["Graduate", "Not Graduate"]
        )
        self_employed = st.selectbox(
            "Self Employed",
            ["No", "Yes"]
        )
    st.divider()

    # FINANCIAL INFORMATION

    st.subheader("Financial Information")
    st.markdown("""
    <p style="color:#526579 !important;">
    Enter the applicant's income and requested loan details.
    </p>
    """, unsafe_allow_html=True)
    col3, col4 = st.columns(2)
    with col3:
        applicant_income = st.number_input(
            "Applicant Income",
            min_value=0,
            value=50000,
            step=1000
        )
        coapplicant_income = st.number_input(
            "Coapplicant Income",
            min_value=0,
            value=0,
            step=1000
        )
        loan_amount = st.number_input(
            "Loan Amount (₹)",
            min_value=0,
            value=1000000,
            step=50000
        )
    with col4:
        loan_term = st.number_input(
            "Loan Term (Months)",
            min_value=1,
            value=360,
            step=12
        )
        credit_history = st.selectbox(
            "Credit History",
            [1.0, 0.0],
            format_func=lambda x: (
                "Good Credit History" if x == 1.0
                else "Poor Credit History"
            )
        )
        property_area = st.selectbox(
            "Property Area",
            ["Urban", "Rural", "Semiurban"]
        )
    st.divider()

    # PREDICTION

    st.subheader("Loan Status Prediction")
    st.markdown("""
    <p style="color:#526579 !important;">
    Click the button below to generate the predicted
    loan application result.
    </p>
    """, unsafe_allow_html=True)
    if st.button("Predict Loan Status"):

        # ENCODING INPUT VALUES

        gender_value = {
            "Female": 0,
            "Male": 1
        }[gender]
        married_value = {
            "No": 0,
            "Yes": 1
        }[married]
        dependents_value = {
            "0": 0,
            "1": 1,
            "2": 2,
            "3+": 3
        }[dependents]
        education_value = {
            "Graduate": 0,
            "Not Graduate": 1
        }[education]
        self_employed_value = {
            "No": 0,
            "Yes": 1
        }[self_employed]
        property_area_value = {
            "Rural": 0,
            "Semiurban": 1,
            "Urban": 2
        }[property_area]
        
        # PREPARE INPUT DATA

        input_data = pd.DataFrame(
            [[
                gender_value,
                married_value,
                dependents_value,
                education_value,
                self_employed_value,
                applicant_income,
                coapplicant_income,
                loan_amount / 1000,
                loan_term,
                credit_history,
                property_area_value
            ]],
            columns=[
                "Gender",
                "Married",
                "Dependents",
                "Education",
                "Self_Employed",
                "ApplicantIncome",
                "CoapplicantIncome",
                "LoanAmount",
                "Loan_Amount_Term",
                "Credit_History",
                "Property_Area"
            ]
        )

        # MODEL PREDICTION

        prediction = model.predict(input_data)
        probability = model.predict_proba(input_data)
        predicted_class = prediction[0]
        class_index = list(model.classes_).index(predicted_class)
        confidence = probability[0][class_index] * 100
        st.divider()

        # DISPLAY RESULT

        if predicted_class == 1:
            st.success("Loan Application Approved!")
            st.markdown(
                f"""
                <h3 style="color:#247A55 !important;">
                Prediction Result: APPROVED
                </h3>
                <p style="color:#263746 !important;">
                The model predicts that this loan application
                is likely to be approved.
                </p>
                <h4 style="color:#16324F !important;">
                Model Confidence: {confidence:.2f}%
                </h4>
                """,
                unsafe_allow_html=True
            )

        else:

            st.error("Loan Application Rejected!")
            st.markdown(
                f"""
                <h3 style="color:#B42318 !important;">
                Prediction Result: REJECTED
                </h3>
                <p style="color:#263746 !important;">
                The model predicts that this loan application
                is likely to be rejected.
                </p>
                <h4 style="color:#16324F !important;">
                Model Confidence: {confidence:.2f}%
                </h4>
                """,
                unsafe_allow_html=True
            )

        st.caption(
            "Note: This is a machine learning prediction based "
            "on the trained dataset. It is not an actual bank "
            "loan approval decision."
        )

# 7. PORTFOLIO INSIGHTS

elif page == "Portfolio Insights":

    st.title("Portfolio Insights")
    st.markdown("""
    <p style="color:#526579 !important; font-size:16px;">
    Explore applicant demographics, income patterns and
    loan approval trends through dataset analytics.
    </p>
    """, unsafe_allow_html=True)
    st.divider()

    # ROW 1 - GENDER DISTRIBUTION AND GENDER-WISE STATUS

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Gender Distribution")
        gender_count = data["Gender"].value_counts()
        fig, ax = plt.subplots(figsize=(5, 3.5))
        ax.pie(
            gender_count.values,
            labels=gender_count.index,
            autopct="%1.1f%%",
            startangle=90
        )
        ax.set_title("Applicant Gender Distribution")
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with col2:

        st.subheader("Gender-wise Loan Status")
        gender_analysis = pd.crosstab(
            data["Gender"],
            data["Loan_Status"]
        ).reindex(columns=["N", "Y"], fill_value=0)
        fig, ax = plt.subplots(figsize=(5, 3.5))
        gender_analysis.plot(
            kind="bar",
            stacked=True,
            ax=ax
        )
        ax.set_xlabel("Gender")
        ax.set_ylabel("Applications")
        ax.set_title("Loan Status by Gender")
        ax.legend(
            ["Rejected", "Approved"],
            title="Loan Status"
        )
        ax.tick_params(axis="x", rotation=0)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    st.divider()

    # ROW 2 - EDUCATION AND PROPERTY AREA

    col3, col4 = st.columns(2)

    with col3:

        st.subheader("Education-wise Loan Status")
        education_analysis = pd.crosstab(
            data["Education"],
            data["Loan_Status"]
        ).reindex(columns=["N", "Y"], fill_value=0)
        fig, ax = plt.subplots(figsize=(5, 3.5))
        education_analysis.plot(
            kind="bar",
            stacked=True,
            ax=ax
        )
        ax.set_xlabel("Education")
        ax.set_ylabel("Applications")
        ax.set_title("Loan Status by Education")
        ax.legend(
            ["Rejected", "Approved"],
            title="Loan Status"
        )
        ax.tick_params(axis="x", rotation=0)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with col4:

        st.subheader("Property Area Analysis")
        property_analysis = pd.crosstab(
            data["Property_Area"],
            data["Loan_Status"]
        ).reindex(columns=["N", "Y"], fill_value=0)
        fig, ax = plt.subplots(figsize=(5, 3.5))
        property_analysis.plot(
            kind="bar",
            ax=ax
        )
        ax.set_xlabel("Property Area")
        ax.set_ylabel("Applications")
        ax.set_title("Applications by Property Area")
        ax.legend(
            ["Rejected", "Approved"],
            title="Loan Status"
        )
        ax.tick_params(axis="x", rotation=0)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    st.divider()

    # ROW 3 - INCOME DISTRIBUTION AND SCATTER PLOT

    col5, col6 = st.columns(2)

    with col5:
        st.subheader("Applicant Income Distribution")
        fig,ax = plt.subplots(figsize=(5, 3.5))
        ax.hist(
            data["ApplicantIncome"].dropna(),
            bins=30,
            edgecolor="black"
        )
        ax.set_xlabel("Applicant Income")
        ax.set_ylabel("Frequency")
        ax.set_title("Income Distribution")
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with col6:
        st.subheader("Income vs Loan Amount")
        fig, ax = plt.subplots(figsize=(5, 3.5))
        for status in ["Y", "N"]:
            filtered_data = data[
                data["Loan_Status"] == status
            ]
            ax.scatter(
                filtered_data["ApplicantIncome"],
                filtered_data["LoanAmount"],
                label="Approved" if status == "Y" else "Rejected",
                alpha=0.6
            )
        ax.set_xlabel("Applicant Income")
        ax.set_ylabel("Loan Amount")
        ax.set_title("Income vs Loan Amount")
        ax.legend()
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    st.divider()

    # ROW 4 - LOAN AMOUNT ANALYSIS

    col7, col8 = st.columns(2)

    with col7:
        st.subheader("Loan Amount Analysis")
        approved_amounts = data[
            data["Loan_Status"] == "Y"
        ]["LoanAmount"].dropna()
        rejected_amounts = data[
            data["Loan_Status"] == "N"
        ]["LoanAmount"].dropna()
        fig, ax = plt.subplots(figsize=(5, 3.5))
        ax.boxplot(
            [approved_amounts, rejected_amounts],
            labels=["Approved", "Rejected"]
        )
        ax.set_xlabel("Loan Status")
        ax.set_ylabel("Loan Amount")
        ax.set_title("Loan Amount by Approval Status")
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

    with col8:

        st.subheader("Portfolio Summary")
        st.markdown("""
        <div style="
            background-color:#FFFFFF;
            padding:20px;
            border-radius:12px;
            border:1px solid #DCE5EF;
        ">
            <h4 style="color:#16324F;">
                Application Overview
            </h4>
            <p style="color:#34495E;">
                This section presents the overall loan
                application distribution in the dataset.
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.metric(
            "Total Applications",
            f"{len(data):,}"
        )
        st.metric(
            "Approval Rate",
            f"{(data['Loan_Status'].eq('Y').mean() * 100):.2f}%"
        )


# 8. ABOUT PROJECT

elif page == "About Project":

    st.title("About LendWise")
    st.markdown("""
    <p style="color:#526579 !important; font-size:16px;">
    LendWise is an AI-powered Loan Intelligence System
    developed to analyse loan application information
    and predict loan approval status using Machine Learning.
    </p>
    """, unsafe_allow_html=True)
    st.divider()
    st.subheader("Project Objective")
    st.write("""
    The main objective of this project is to build a
    Machine Learning model that predicts whether a loan
    application is likely to be approved or rejected based
    on applicant information and financial details.
    """)
    st.divider()
    st.subheader("Machine Learning Algorithm")
    st.write("Decision Tree Classifier")
    st.markdown("""
    The Decision Tree algorithm is used to learn patterns
    from the training dataset and make predictions for
    new loan applications.
    """)
    st.divider()
    st.subheader("Technologies Used")
    st.markdown("""
    - Python
    - Pandas
    - Matplotlib
    - Scikit-learn
    - Streamlit
    - Joblib
    """)
    st.divider()

    st.subheader("Project Workflow")
    st.markdown("""
    1. Dataset Collection
    2. Data Understanding and Exploration
    3. Data Cleaning and Preprocessing
    4. Model Training using Decision Tree
    5. Model Evaluation
    6. Model Saving
    7. Streamlit Application Development
    8. Loan Approval Prediction
    """)
    st.divider()

    st.subheader("Project Information")
    st.markdown("""
    **Project Name:** LendWise – Loan Intelligence System
    **Project Type:** Machine Learning Classification
    **Learning Approach:** Supervised Learning
    **Algorithm:** Decision Tree Classifier
    **Application:** Loan Approval Prediction
    """)
    st.divider()

    st.caption(
        "LendWise | AI-Based Loan Approval Prediction System"
    )