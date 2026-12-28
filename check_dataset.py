
import pandas as pd

data = pd.read_csv("dataset.csv")

# Find all unique diseases
print("Available Diseases:")
print(data["Disease"].unique())

# Find all unique symptoms
symptoms = data.drop(columns=["Disease"]).values.flatten()
symptoms = pd.Series(symptoms).dropna().unique()

print("\nAvailable Symptoms:")
print(symptoms)

print("\nTotal Diseases:", data["Disease"].nunique())
print("Total Symptoms:", len(symptoms))
