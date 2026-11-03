import pandas as pd
import os

try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'patients.csv')

def create_sample_csv():
    data = """Patient_ID,Age,Gender,Department,Admit_Date,Discharge_Date
P1,45,M,Cardiology,2026-08-01,2026-08-01
P2,30,F,Ortho,2026-08-02,2026-08-02
P3,60,M,Cardiology,2026-08-03,2026-08-03"""
    with open(csv_path, 'w') as f:
        f.write(data)

def load_and_clean_data(filename):
    df = pd.read_csv(filename)
    
    initial_count = len(df)
    df = df.drop_duplicates()
    duplicates_removed = initial_count - len(df)
    
    median_age = df['Age'].median()
    missing_age_count = df['Age'].isna().sum()
    df['Age'] = df['Age'].fillna(median_age)
    
    if duplicates_removed > 0:
        print(f"Duplicates removed: {duplicates_removed}")
    if missing_age_count > 0:
        print(f"Missing Age filled with median: {int(median_age)}")
        
    df['Admit_Date'] = pd.to_datetime(df['Admit_Date'])
    df['Discharge_Date'] = pd.to_datetime(df['Discharge_Date'])
    df['Length_of_Stay'] = (df['Discharge_Date'] - df['Admit_Date']).dt.days
    
    return df

def analyze_departments(df):
    dept_counts = df.groupby('Department').size()
    output = " | ".join([f"{dept}: {count}" for dept, count in dept_counts.items()])
    print(output)
    print(f"Total patients: {len(df)}")

def analyze_stay(df):
    for _, row in df.iterrows():
        print(f"{row['Patient_ID']}: {row['Length_of_Stay']} days")
    avg_stay = df['Length_of_Stay'].mean()
    print(f"Average stay: {avg_stay:.2f} days")

def analyze_stay_and_age(df):
    avg_stay = df['Length_of_Stay'].mean()
    print(f"Average stay: {avg_stay:.2f} days")
    
    bins = [0, 40, 60, float('inf')]
    labels = ['0-40', '41-60', '61+']
    df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels, right=True)
    
    age_group_counts = df['Age_Group'].value_counts().reindex(labels, fill_value=0)
    output = " | ".join([f"{label}: {count}" for label, count in age_group_counts.items()])
    print(f"Age groups: {output}")
    
    if plt:
        print("Bar chart displayed")
        age_group_counts.plot(kind='bar', color=['skyblue', 'orange', 'lightgreen'])
        plt.title('Age Group Distribution')
        plt.xlabel('Age Group')
        plt.ylabel('Number of Patients')
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.show()

def main():
    if os.path.exists(csv_path):
        os.remove(csv_path)
    create_sample_csv()
        
    df = load_and_clean_data(csv_path)
    
    while True:
        print("\n--- Hospital Patient Data Analyzer ---")
        print("1. Department count")
        print("2. Length of stay")
        print("3. Stay and age groups")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ")
        
        if choice == '1':
            analyze_departments(df)
        elif choice == '2':
            analyze_stay(df)
        elif choice == '3':
            analyze_stay_and_age(df)
        elif choice == '4':
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()