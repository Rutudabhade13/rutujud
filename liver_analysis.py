
# LIVER PATIENT DATA ANALYSIS

# 1. Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Create dataset
data = {
    'Age': [65, 62, 62, 58, 72, 46, 26, 29, 17, 29],
    'Gender': [
        'Female', 'Male', 'Male', 'Male', 'Male',
        'Male', 'Female', 'Female', 'Male', 'Male'
    ],
    'TB': [0.7, 7.3, 7.3, 1.0, 3.9, 1.8, 0.9, 4.5, 0.9, 3.6],
    'DB': [0.1, 4.1, 4.1, 0.4, 2.0, 0.7, 0.2, 0.3, 0.3, 0.1],
    'TP': [6.8, 7.0, 7.0, 6.8, np.nan, 7.6, 4.5, 6.3, 5.4, np.nan],
    'LiverPatient': [
        'Yes', 'Yes', 'Yes', 'Yes', 'Yes',
        'Yes', 'No', 'Yes', 'No', 'No'
    ]
}

df = pd.DataFrame(data)

# 3. Display original dataset
print("\nORIGINAL DATASET")
print(df)

# 4. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 5. Handle missing values
df['TP'] = df['TP'].fillna(df['TP'].median())

print("\nCLEANED DATASET")
print(df)

# 6. Statistical analysis
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 7. Gender distribution
print("\nGENDER DISTRIBUTION")
print(df['Gender'].value_counts())

# 8. Liver patient distribution
print("\nLIVER PATIENT DISTRIBUTION")
print(df['LiverPatient'].value_counts())

# 9. Correlation analysis
df['LiverPatient_Numeric'] = df['LiverPatient'].map({
    'Yes': 1,
    'No': 0
})

df['Gender_Numeric'] = df['Gender'].map({
    'Male': 1,
    'Female': 0
})

print("\nCORRELATION MATRIX")
print(df.corr(numeric_only=True))

# 10. Visualization - Age distribution
plt.figure(figsize=(7, 5))
sns.histplot(data=df, x='Age', bins=5, kde=True)
plt.title('Age Distribution of Patients')
plt.savefig('age_distribution.png')
plt.show()

# 11. Visualization - Liver patients
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x='LiverPatient')
plt.title('Liver Patient Distribution')
plt.savefig('liver_patient_distribution.png')
plt.show()

# 12. TB vs DB comparison
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x='TB', y='DB', hue='LiverPatient')
plt.title('Total Bilirubin vs Direct Bilirubin')
plt.savefig('bilirubin_comparison.png')
plt.show()

# 13. Correlation heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)
plt.title('Correlation Heatmap')
plt.savefig('correlation_heatmap.png')
plt.show()

# 14. Save cleaned dataset
df.to_csv('cleaned_liver_dataset.csv', index=False)

print("\nAnalysis completed successfully!")
print("Cleaned dataset saved successfully!")
