import streamlit as st
st.set_page_config(
    page_title="Disease Prediction System",
    page_icon="🩺",
    layout="wide"
)
st.title("🩺 Disease Prediction System")
st.subheader("AI & Machine Learning Healthcare Application")

st.markdown("""
### Welcome!

Explore an educational machine-learning application
that analyses selected symptoms and displays model predictions.
""")

st.divider()

st.header("About Our System")

st.write("""
This project uses a Random Forest classification model
trained on a symptom-disease dataset.

Users can select symptoms and view the model's predictions.
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("### 📝 Symptom Analysis\nSelect symptoms from the dataset.")

with col2:
    st.success("### 🤖 ML Prediction\nView the model's predicted results.")

with col3:
    st.warning("### 📊 Result Analysis\nExplore the top three model outputs.")

st.divider()

st.header("Get Started")

st.page_link(
    "pages/1_Symptom_Input.py",
    label="Start Symptom Analysis",
    icon="🩺"
)

st.page_link(
    "pages/3_About.py",
    label="About Our Project",
    icon="ℹ️"
)

st.divider()

st.caption(
    "Disclaimer: Educational use only. "
    "This application does not provide medical diagnosis."
)