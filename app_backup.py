
import streamlit as st

# Page settings
st.set_page_config(
    page_title="Disease Prediction System",
    page_icon="🩺",
    layout="centered"
)

# Website heading
st.title("🩺 Disease Prediction System")

st.subheader("AI & Machine Learning Healthcare Application")

st.write(
    "Welcome! Enter your details and select your symptoms."
)

st.divider()

# Patient information
st.header("Patient Information")

name = st.text_input("Enter your Name")

age = st.number_input(
    "Enter your Age",
    min_value=1,
    max_value=120,
    value=18
)

st.divider()

# Symptom selection
st.header("Select Your Symptoms")

symptoms = [
    "Fever",
    "Headache",
    "Cough",
    "Cold",
    "Fatigue",
    "Vomiting",
    "Nausea",
    "Body Pain",
    "Sore Throat",
    "Stomach Pain",
    "Diarrhea",
    "Skin Rash"
]

selected_symptoms = st.multiselect(
    "Choose your symptoms",
    symptoms,
    placeholder="Select symptoms"
)

st.divider()

# Prediction button
if st.button("Predict Disease", use_container_width=True):

    if not name:
        st.warning("Please enter your name.")

    elif not selected_symptoms:
        st.warning("Please select your symptoms.")

    else:
        st.success("Patient details submitted successfully!")

        st.write("Patient Name:", name)
        st.write("Age:", age)
        st.write("Selected Symptoms:", selected_symptoms)

        st.info(
            "Machine Learning model integration "
            "is required to generate predictions."
        )

st.divider()

st.caption(
    "Disclaimer: This application provides preliminary "
    "guidance only and does not replace medical diagnosis."
)