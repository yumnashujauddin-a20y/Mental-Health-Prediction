import streamlit as st
import pandas as pd
import joblib

import streamlit as st


#Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# Login Page
if not st.session_state.logged_in:

    st.title("🔐 Teen Mental Health Prediction")
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "yumna" and password == "yumna123":
            st.session_state.logged_in = True
            st.success("Login Successful!")
            st.rerun()
        else:
            st.error("Invalid Username or Password")

    st.stop()

# Load CSS
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

st.sidebar.markdown("""
<div style="
background: linear-gradient(135deg,black,#06B6D4);
padding:15px;
margin:1px;
border-radius:12px;
color:white;
text-align:center;">
<h2>🧠 Teen Mental Health</h2>
<p>Machine Learning Dashboard</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar.expander("📘 Project Information", expanded=True):
    st.write("""
**Algorithms**
- ✅ Linear Regression
- ✅ Decision Tree
- ✅ Random Forest

**Technology**
- 🐍 Python
- 📊 Streamlit
- 🤖 Scikit-learn
""")
# page = st.sidebar.radio(
#     "Navigation",
#     [
#         "🏠 Home",
#         "📊 Dataset",
#         "🤖 Prediction",
#         "📈 comprison",
#         "👨‍💻 About"

#     ]
# )

# # Load model and feature names
# model = joblib.load("random_forest_model")
# features = joblib.load("feature_names")

# # ---------------- HOME ----------------
# if page == "🏠 Home":

#     st.title("🧠 Teen Mental Health Prediction System")

#     st.write("""
#     Welcome to the Teen Mental Health Prediction System.

#     This application predicts teen mental health using
#     Machine Learning algorithms.
#     """)

# # ---------------- DATASET ----------------
# elif page == "📊 Dataset":

#     st.title("📊 Dataset")

#     df = pd.read_csv("Teen_Mental_Health_Dataset.csv")

#     st.dataframe(df.head())

#     st.write("Dataset Shape:", df.shape)

# # ---------------- PREDICTION ----------------
# elif page == "🤖 Prediction":

#     st.header("🤖 Prediction")

#     inputs = {}

#     for feature in features:
#         inputs[feature] = st.number_input(
#             feature.replace("_"," ").title(),
#             value=0.0
#         )

#     input_data = pd.DataFrame([inputs])

    

#     if st.button("Predict"):
#         prediction = model.predict(input_data)
#         st.success(f"Prediction: {prediction[0]:.2f}")
    
#     # Create report
#     report = input_data.copy()
#     prediction = model.predict(input_data)
#     report["Predicted_Mental_Health_Score"] = prediction[0]

#     # Download CSV
#     csv = report.to_csv(index=False)

#     st.download_button(
#         label="📥 Download Prediction Report (CSV)",
#         data=csv,
#         file_name="mental_health_prediction.csv",)
# #        

# # ---------------- COMPARISON ----------------
# elif page == "📈 Comparison":

#     st.title("📈 Model Comparison")

#     comparison = pd.DataFrame({
#         "Model": ["Linear Regression", "Decision Tree", "Random Forest"],
#         "Accuracy": [89.5, 93.2, 96.8]
#     })

#     st.dataframe(comparison)
#     st.bar_chart(comparison.set_index("Model"))

# # ---------------- ABOUT ----------------
# elif page == "👨‍💻 About":

#     st.title("👨‍💻 About")

#     st.write("""
#     **Project:** Teen Mental Health Prediction

#     **Developed Using**
#     - Python
#     - Streamlit
#     - Scikit-learn

#     **Algorithms**
#     - Linear Regression
#     - Decision Tree
#     - Random Forest
#     """)

model_name = st.sidebar.selectbox(
    "🤖 Select Model",
    ["Linear Regression", "Decision Tree", "Random Forest"]
)

st.sidebar.success(f"Current Model:\n\n**{model_name}**")

st.sidebar.markdown("---")
st.sidebar.metric("📊 Dataset", "5,000")
st.sidebar.metric("🎯 Best Accuracy", "96.8%")
st.sidebar.metric("🤖 Models", "3")

st.sidebar.button("🚪 Logout", use_container_width=True)

st.sidebar.markdown("---")
st.sidebar.caption("Version 1.0")
st.sidebar.caption("© 2026")

# st.sidebar.info("""
# ### Machine Learning Project

# Algorithms Used:
# - Linear Regression
# - Decision Tree
# - Random Forest

# Developed Using:
# - Python
# - Streamlit
# - Scikit-learn
# """)

# model_name = st.sidebar.selectbox(
#     "Select Model",
#     ["Linear Regression", "Decision Tree", "Random Forest"]
# )

# if st.sidebar.button("🚪 Logout"):
#     st.session_state.logged_in = False
#     st.rerun()


# st.subheader("Model Performance")

# accuracy = {
#     "Linear Regression":89.5,
#     "Decision Tree":93.2,
#     "Random Forest":96.8
# }


# st.metric(
#     "Accuracy",
#     f"{accuracy[model_name]} %"
# )



# Load model and feature names
model = joblib.load("random_forest_model")
features = joblib.load("feature_names")

st.set_page_config(
    page_title="Teen Mental Health Prediction",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<div style="
background:linear-gradient(90deg,black,#06B6D4);
padding:20px;
border-radius:12px;
color:white;
text-align:center;">
<h1>🧠 Teen Mental Health Prediction System</h1>
<p>Machine Learning Based Prediction using Linear Regression, Decision Tree & Random Forest</p>
</div>
""", unsafe_allow_html=True)
# st.write("Enter the values below to predict the mental health score.")

# col1,col2,col3=st.columns(3)

# col1.metric("Accuracy","96.8%","+2.3%")
# col2.metric("Dataset","5,000 Records")
# col3.metric("Models","3")

tab1,tab2,tab3,tab4=st.tabs([
    "🏠 Home",
    "📊 Dataset",
    "🤖 Prediction",
    "📈 Comparison"
])

with tab1:

    st.header( "🏡 Home Tab")

    st.title("🧠 Teen Mental Health Prediction System")

    # st.image("assets/logo.png", width=120)

    st.write("""
    Welcome to the Teen Mental Health Prediction System.

    This application predicts the mental health score using
    Machine Learning algorithms.

    ### Algorithms Used
    - Linear Regression
    - Decision Tree
    - Random Forest
    """)

with tab2:

    st.title("📊 Dataset")

    df = pd.read_csv("Teen_Mental_Health_Dataset.csv")

    st.write(df.head())

    st.subheader("Dataset Shape")

    st.write(df.shape)

    st.subheader("Columns")

    st.write(df.columns)

    st.subheader("Missing Values")

    st.write(df.isnull().sum())

    st.subheader("Statistics")

    st.write(df.describe())

with tab3:

    st.header("🤖 Prediction")

    inputs = {}

    for feature in features:
        inputs[feature] = st.number_input(
            feature.replace("_"," ").title(),
            value=0.0
        )

    input_data = pd.DataFrame([inputs])

    

    if st.button("Predict"):
        prediction = model.predict(input_data)
        st.success(f"Prediction: {prediction[0]:.2f}")
    
    # Create report
    report = input_data.copy()
    prediction = model.predict(input_data)
    report["Predicted_Mental_Health_Score"] = prediction[0]

    # Download CSV
    csv = report.to_csv(index=False)

    st.download_button(
        label="📥 Download Prediction Report (CSV)",
        data=csv,
        file_name="mental_health_prediction.csv",
        mime="text/csv"
    )
with tab4:

    st.header("📈Model Comparison")

    comparison = pd.DataFrame({

        "Model":[
            "Linear Regression",
            "Decision Tree",
            "Random Forest"
        ],

        "Accuracy":[
            89.5,
            93.2,
            96.8
        ]

    })
    # st.dataframe(comparison)

    # st.bar_chart(comparison.set_index("Model"))

    st.dataframe(comparison)

    st.bar_chart(
        comparison.set_index("Model")
    )
    col1, col2, col3 = st.columns(3)

    col1.metric("Dataset", "5000")
    col2.metric("Models", "3")
    col3.metric("Accuracy", "96.8%")

# inputs = {}

# importance = pd.DataFrame({
#     "Feature":features,
#     "Importance":model.feature_importances_
# })

# st.bar_chart(
#     importance.set_index("Feature")
# )

# for feature in features:
#     inputs[feature] = st.number_input(
#         feature.replace("_", " "),
#         value=0.0
#     )

# input_df = pd.DataFrame([inputs])


# if st.button("Predict"):
#     prediction = model.predict(input_df)

#     st.success(f"Prediction: {prediction[0]:.2f}")

# # Create report
# report = input_data.copy()
# report["Predicted_Mental_Health_Score"] = prediction[0]

# # Download CSV
# csv = report.to_csv(index=False)

# st.download_button(
#         label="📥 Download Prediction Report (CSV)",
#         data=csv,
#         file_name="mental_health_prediction.csv",
#         mime="text/csv"
#     )

st.markdown("---")

st.markdown(
"""
<center>

Developed by **Yumna**

Python | Streamlit | Scikit-Learn

© 2026 Teen Mental Health Prediction system

</center>
""",
unsafe_allow_html=True
)

# st.markdown("---")
# st.markdown(
#     "<center>© 2026 Teen Mental Health Prediction System | Developed using Python & Streamlit</center>",
#     unsafe_allow_html=True
# )




