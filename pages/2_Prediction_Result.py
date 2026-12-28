
import streamlit as st
import pandas as pd
import joblib
import os

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Disease Prediction Result",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Disease Prediction Result")

MODEL_PATH = "ML_Model/disease_model.pkl"
DATASET_PATH = "dataset.csv"


# -----------------------------------
# CHECK REQUIRED FILES
# -----------------------------------

if not os.path.exists(MODEL_PATH):
    st.error("Model not found. Please run train_model.py.")
    st.stop()

if not os.path.exists(DATASET_PATH):
    st.error("Dataset not found.")
    st.stop()

if "symptoms" not in st.session_state:
    st.warning("Please select symptoms first.")
    st.stop()


# -----------------------------------
# SYMPTOM CLEANING
# -----------------------------------

def clean_symptom(value):
    return str(value).strip().lower().replace(" ", "_")


selected_symptoms = {
    clean_symptom(s)
    for s in st.session_state["symptoms"]
}

if not selected_symptoms:
    st.warning("Please select at least one symptom.")
    st.stop()


st.subheader("Your Selected Symptoms")
st.write(", ".join(sorted(selected_symptoms)))

st.divider()


# -----------------------------------
# LOAD TRAINED MODEL
# -----------------------------------

saved_data = joblib.load(MODEL_PATH)

model = saved_data["model"]
symptom_list = saved_data["symptoms"]


# -----------------------------------
# TOP 3 MACHINE LEARNING PREDICTIONS
# -----------------------------------

st.subheader("🤖 Top 3 Machine Learning Predictions")

input_data = pd.DataFrame(
    [[
        1 if clean_symptom(symptom) in selected_symptoms else 0
        for symptom in symptom_list
    ]],
    columns=symptom_list
)

scores = model.predict_proba(input_data)[0]

top_indices = scores.argsort()[-3:][::-1]

for rank, index in enumerate(top_indices, start=1):

    disease = model.classes_[index]
    score = float(scores[index])

    st.markdown(f"### {rank}. {disease}")

    st.progress(score)

    st.caption(
        f"Model score: {score * 100:.2f}%"
    )

st.info(
    "Model scores are not actual medical probabilities "
    "or individual prediction accuracy."
)

st.divider()


# -----------------------------------
# LOAD DATASET
# -----------------------------------

st.subheader("📊 Top 3 Dataset Symptom Matches")

data = pd.read_csv(DATASET_PATH)

symptom_columns = [
    col for col in data.columns
    if col.startswith("Symptom_")
]

data["Disease"] = data["Disease"].astype(str).str.strip()


# -----------------------------------
# CREATE UNIQUE DATASET PATTERNS
# -----------------------------------

records = {}

for _, row in data.iterrows():

    disease = row["Disease"]

    symptoms = frozenset(
        clean_symptom(row[col])
        for col in symptom_columns
        if pd.notna(row[col]) and str(row[col]).strip()
    )

    if symptoms:
        records.setdefault(disease, set()).add(symptoms)


# -----------------------------------
# FIND BEST MATCH FOR EACH DISEASE
# -----------------------------------

results = []

for disease, patterns in records.items():

    best_pattern = max(
        patterns,
        key=lambda pattern: (
            len(selected_symptoms.intersection(pattern)),
            len(selected_symptoms.intersection(pattern))
            / len(selected_symptoms.union(pattern))
        )
    )

    matched = selected_symptoms.intersection(best_pattern)

    if matched:

        results.append({
            "Disease": disease,
            "Count": len(matched),
            "Matched": matched,
            "Score": len(matched) / len(selected_symptoms)
        })


# -----------------------------------
# DISPLAY TOP 3 DATASET MATCHES
# -----------------------------------

results.sort(
    key=lambda item: (
        item["Count"],
        item["Score"]
    ),
    reverse=True
)

if results:

    for rank, result in enumerate(results[:3], start=1):

        st.markdown(
            f"### {rank}. {result['Disease']}"
        )

        st.progress(float(result["Score"]))

        st.write(
            "Matched symptoms: "
            + ", ".join(sorted(result["Matched"]))
        )

        st.caption(
            f"Matched: {result['Count']} / "
            f"{len(selected_symptoms)} selected symptoms"
        )

        st.divider()

else:

    st.warning("No matching symptoms found in the dataset.")


# -----------------------------------
# DISCLAIMER
# -----------------------------------

st.warning(
    "⚠️ This is an educational AI/ML project, not a medical "
    "diagnosis system. Model scores and dataset matching "
    "scores are not validated medical probabilities. "
    "Consult a qualified healthcare professional."
)


# -----------------------------------
# CHECK AGAIN BUTTON
# -----------------------------------

if st.button("🔄 Check Again", use_container_width=True):

    st.switch_page("pages/1_Symptom_Input.py")
