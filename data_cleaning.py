import pandas as pd

# Load dataset
df = pd.read_csv("prescriptions_long_dataset.csv")
print(df)

# Drop duplicate rows if any
df.drop_duplicates(inplace=True)

# Fill missing values with defaults
df.fillna({
    'PrescriptionID': 'Unknown',
    'DoctorID': 'Unknown',
    'PatientID': 'Unknown',
    'DrugName': 'Unknown',
    'Dosage': 0,
    'Frequency': 0,
    'Duration': 0,
    'Date': '1900-01-01',
    'Location': 'Unknown',
    'Age': 0,
    'Gender': 'Unknown'
}, inplace=True)

# Convert column names to lowercase with underscores
df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]

# Fix date format to yyyy-mm-dd
df['date'] = pd.to_datetime(df['date'], errors='coerce', dayfirst=True).fillna(pd.Timestamp('1900-01-01'))
df['date'] = df['date'].dt.strftime('%Y-%m-%d')

# Save cleaned dataset
df.to_csv("cleaned_prescription_data.csv", index=False)
print("✅ Data cleaning completed and saved as cleaned_prescription_data.csv")
