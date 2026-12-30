import os
import joblib

# Get the current Python file directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Model file path
MODEL_PATH = os.path.join(BASE_DIR, "liver_model.pkl")

# Check whether model exists
if not os.path.exists(MODEL_PATH):
    print("ERROR: liver_model.pkl not found!")
    print("Please place liver_model.pkl in the Liver_Prediction folder.")
    exit()

# Load the trained model
model = joblib.load(MODEL_PATH)

print("Liver Disease Prediction Model Loaded Successfully!")

# Take input from user
print("\nEnter Patient Details:")

age = float(input("Age: "))
gender = int(input("Gender (Male=1, Female=0): "))
total_bilirubin = float(input("Total Bilirubin: "))
direct_bilirubin = float(input("Direct Bilirubin: "))
alkaline_phosphotase = float(input("Alkaline Phosphotase: "))
alamine_aminotransferase = float(input("Alamine Aminotransferase: "))
aspartate_aminotransferase = float(input("Aspartate Aminotransferase: "))
total_proteins = float(input("Total Proteins: "))
albumin = float(input("Albumin: "))
ag_ratio = float(input("Albumin and Globulin Ratio: "))

# Prepare input data
patient_data = [[
    age,
    gender,
    total_bilirubin,
    direct_bilirubin,
    alkaline_phosphotase,
    alamine_aminotransferase,
    aspartate_aminotransferase,
    total_proteins,
    albumin,
    ag_ratio
]]

# Make prediction
prediction = model.predict(patient_data)

# Display result
print("\n========== PREDICTION RESULT ==========")

if prediction[0] == 1:
    print("Prediction: Liver Disease Detected")
else:
    print("Prediction: No Liver Disease Detected")

print("=======================================")