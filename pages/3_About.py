
import streamlit as st

st.title("ℹ️ About Our Project")

st.subheader("Disease Prediction from Symptoms")

st.write("""
Our project aims to develop an AI-based Disease
Prediction System using Machine Learning.

The system collects symptoms from users and
uses a trained Machine Learning model to identify
possible diseases.
""")

st.divider()

# Project Objective
st.header("🎯 Project Objective")

st.write("""
The main objective is to support preliminary
health information by analysing user symptoms
using Machine Learning techniques.
""")

# Technologies
st.header("💻 Technologies Used")

st.write("""
- Python
- Streamlit
- Machine Learning
- Scikit-learn
- Pandas
- NumPy
""")

# Project Benefits
st.header("⭐ Key Features")

st.write("""
1. User-friendly interface
2. Multiple symptom selection
3. Patient information collection
4. Machine Learning integration
5. Prediction result display
""")

st.divider()

st.success("Thank you for visiting our project!")

st.caption(
    "Note: This project is for educational purposes "
    "and does not replace professional medical advice."
)
