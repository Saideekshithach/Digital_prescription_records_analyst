import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import sys

# MySQL Connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="prescription_db"
    )

# Fetch data into DataFrame
def fetch_data(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# 1. Prescribing Trends
def prescribing_trends():
    query = """
        SELECT drug_name, COUNT(*) AS count 
        FROM prescription_data 
        GROUP BY drug_name 
        ORDER BY count DESC 
        LIMIT 10
    """
   # 1. Prescribing Trends
def prescribing_trends():
    query = """
        SELECT drug_name, COUNT(*) AS count 
        FROM prescription_data 
        GROUP BY drug_name 
        ORDER BY count DESC 
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)

    # Plotting Pie Chart with Labels and Percentages
    plt.figure(figsize=(8, 8))
    plt.pie(df['count'], labels=df['drug_name'], autopct='%1.1f%%', startangle=140, colors=plt.cm.tab10.colors)
    plt.title('Top 10 Prescribed Drugs')
    plt.tight_layout()
    plt.show()
    menu()

# 2. Drug Utilization and Dosage Pattern
def drug_utilization():
    query = """
        SELECT drug_name, AVG(dosage) AS avg_dosage, AVG(frequency) AS avg_freq 
        FROM prescription_data 
        GROUP BY drug_name 
        ORDER BY avg_dosage DESC 
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    df.plot(x='drug_name',y=['avg_dosage', 'avg_freq'],kind='bar',title='Drug Dosage and Frequency Comparison',figsize=(10, 5),color=['steelblue', 'salmon'])
    plt.ylabel('Average Value')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# 3. Anomaly Detection
def anomaly_detection():
    query = """
        SELECT * FROM prescription_data 
        WHERE dosage > 1000 OR duration > 30
    """
    df = fetch_data(query)
    print(df)
    if df.empty:
        print("✅ No anomalies found.")
    else:
        df.plot(kind='hist', x='prescription_id', y='dosage', title='High Dosage Prescriptions')
        plt.tight_layout()
        plt.show()
        menu()

# 4. Geographic and Demographic Analysis
def geo_demo_analysis():
    query = """
        SELECT location, gender, COUNT(*) AS total 
        FROM prescription_data 
        GROUP BY location, gender 
        ORDER BY total DESC
    """
    df = fetch_data(query)
    print(df)
    pivot = df.pivot(index='location', columns='gender', values='total').fillna(0)
    pivot.plot(kind='bar', stacked=True, title='Prescriptions by Location and Gender')
    plt.ylabel('Number of Prescriptions')
    plt.tight_layout()
    plt.show()
    menu()

# 5. Age Distribution
def age_distribution():
    query = "SELECT age FROM prescription_data"
    df = fetch_data(query)
    plt.hist(df['age'], bins=10, color='lightgreen', edgecolor='black')
    plt.title('Age Distribution of Patients')
    plt.xlabel('Age')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.show()
    menu()

# 6. Monthly Prescription Trend
def monthly_prescription_trend():
    query = """
        SELECT DATE_FORMAT(date, '%Y-%m') AS month, COUNT(*) AS total 
        FROM prescription_data 
        GROUP BY month 
        ORDER BY month
    """
    df = fetch_data(query)
    print(df)
    df.plot(x='month', y='total', kind='line', marker='o', title='Monthly Prescription Count')
    plt.ylabel('Prescriptions')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    menu()

# 7. Doctor-wise Prescription Count
def doctor_wise_prescription():
    query = """
        SELECT doctor_id, COUNT(*) AS total 
        FROM prescription_data 
        GROUP BY doctor_id 
        ORDER BY total DESC 
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)
    df.plot(kind='bar', x='doctor_id', y='total', title='Top 10 Doctors by Prescription Count', color='orange')
    plt.ylabel('Number of Prescriptions')
    plt.tight_layout()
    plt.show()
    menu()

# 8. Top Drugs for Elderly Patients (age > 60)
def elderly_drug_analysis():
    query = """
        SELECT drug_name, COUNT(*) AS total 
        FROM prescription_data 
        WHERE age > 60 
        GROUP BY drug_name 
        ORDER BY total DESC 
        LIMIT 10
    """
    df = fetch_data(query)
    print(df)

    # Calculate total prescriptions for elderly
    total = df['total'].sum()

    # Create custom labels with percentage
    labels = [f"{drug} ({count/total:.1%})" for drug, count in zip(df['drug_name'], df['total'])]

    # Plot using matplotlib pie (not pandas plot)
    plt.figure(figsize=(8, 8))
    plt.pie(df['total'], labels=labels, startangle=140, colors=plt.cm.Set3.colors)
    plt.title('Top Drugs for Elderly Patients (Age > 60)')
    plt.tight_layout()
    plt.show()
    menu()


# 9. Gender-based Drug Preference
def gender_based_drug_preference():
    query = """
        SELECT gender, drug_name, COUNT(*) AS total 
        FROM prescription_data 
        GROUP BY gender, drug_name 
        ORDER BY gender, total DESC
    """
    df = fetch_data(query)
    print(df)

    # Pivot the data for line plot
    pivot = df.pivot(index='drug_name', columns='gender', values='total').fillna(0)

    # Plot as line chart with spacing
    plt.figure(figsize=(14, 6))  # Wider figure for better spacing
    for gender in pivot.columns:
        plt.plot(pivot.index, pivot[gender], marker='o', label=gender)

    plt.title('Gender-wise Drug Preference (Line Chart)')
    plt.xlabel('Drug Name')
    plt.ylabel('Number of Prescriptions')
    plt.xticks(rotation=45, ha='right')  # Rotate labels
    plt.legend()
    plt.tight_layout()
    plt.show()
    menu()

# 10. Most Frequent Drug per Location
def top_drug_per_location():
    query = """
        SELECT location, drug_name, COUNT(*) AS total 
        FROM prescription_data 
        GROUP BY location, drug_name
    """
    df = fetch_data(query)
    
    # Get the top drug per location
    top_drugs = df.sort_values('total', ascending=False).groupby('location').head(1)
    print(top_drugs)

    # Create a pie chart
    plt.figure(figsize=(8, 8))
    plt.pie(
        top_drugs['total'],
        labels=top_drugs['location'] + " - " + top_drugs['drug_name'],
        autopct='%1.1f%%',
        colors=plt.cm.Purples(range(50, 50 + len(top_drugs)*20, 20))
    )
    plt.title('Top Drug per Location')
    plt.tight_layout()
    plt.show()
    menu()

# Menu Function
def menu():
    while True:
        print("\n📊 DAP0 - Digital Prescription Record Analyst Menu")
        print("1. Prescribing Trends")
        print("2. Drug Utilization and Dosage Pattern")
        print("3. Anomaly Detection")
        print("4. Geographic and Demographic Analysis")
        print("5. Age Distribution of Patients")
        print("6. Monthly Prescription Count")
        print("7. Doctor-wise Prescription Count")
        print("8. Top Drugs for Elderly Patients (Age > 60)")
        print("9. Gender-based Drug Preference")
        print("10. Top Drug per Location")
        print("11. Exit")

        choice = input("👉 Enter your choice (1-11): ")

        match choice:
            case '1': prescribing_trends()
            case '2': drug_utilization()
            case '3': anomaly_detection()
            case '4': geo_demo_analysis()
            case '5': age_distribution()
            case '6': monthly_prescription_trend()
            case '7': doctor_wise_prescription()
            case '8': elderly_drug_analysis()
            case '9': gender_based_drug_preference()
            case '10': top_drug_per_location()
            case '11':
                print("👋 Exiting the program.")
                sys.exit()
            case _: print("❌ Invalid choice. Please enter a number between 1 and 11.")

# Run the menu
if __name__ == "__main__":
    menu()
