import csv
from datetime import datetime
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="prescription_db"
)
cursor = conn.cursor()

# Open and read CSV
with open('cleaned_prescription_data.csv', mode='r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            # Convert date format safely
            formatted_date = datetime.strptime(row['date'], '%Y-%m-%d').strftime('%Y-%m-%d')

            values = (
                row['prescriptionid'],
                row['doctorid'],
                row['patientid'],
                row['drugname'],
                int(row['dosage']),
                int(row['frequency']),
                int(row['duration']),
                formatted_date,
                row['location'],
                int(row['age']),
                row['gender']
            )

            query = """
                INSERT INTO prescription_data (
                    prescription_id, doctor_id, patient_id, drug_name,
                    dosage, frequency, duration, date,
                    location, age, gender
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            cursor.execute(query, values)

        except Exception as e:
            print(f"❌ Error inserting row {row}: {e}")

# Commit and close
conn.commit()
cursor.close()
conn.close()
print("✅ Data successfully inserted into MySQL table 'prescription_data'")
