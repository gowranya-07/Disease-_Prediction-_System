# Disease Prediction from Symptoms

## Project Overview
Disease Prediction from Symptoms is an educational Artificial Intelligence and Machine Learning project that analyses user-selected symptoms and displays possible disease predictions using a Random Forest classification model.

## Technologies Used
- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib

## Dataset Details
- 4,920 records
- 41 disease labels
- 131 unique symptoms

## Main Features
1. Patient information input
2. Symptom selection
3. Machine Learning-based prediction
4. Top 3 model predictions
5. Model evaluation report
6. Confusion matrix visualization

## How to Run

Install the required libraries:

```bash
python -m pip install streamlit pandas numpy scikit-learn joblib matplotlib
```

Train the model:

```bash
python train_model.py
```

Run the application:

```bash
python -m streamlit run app.py
```

## Disclaimer
This project is developed for educational purposes only. Its predictions are not medical diagnoses and must not be used to make treatment decisions. Consult a qualified healthcare professional for medical concerns.