# import kagglehub

# # Download latest version
# path = kagglehub.dataset_download("datasetengineer/logistics-vehicle-maintenance-history-dataset")

# print("Path to dataset files:", path)

import pandas as pd

df = pd.read_csv("data/logistics_predictive_maintenanceV2.csv")

# print( df.head() )
# print(df.shape)

print(df.columns)

required_columns =['Vehicle_ID', 'Make_and_Model', 'Vehicle_Type', 'Year_of_Manufacture','Route_Info', 'Weather_Conditions', 'Road_Conditions','Usage_Hours', 'Load_Capacity', 'Actual_Load', 'Days_Since_Last_Maintenance', 'Engine_Temperature',
       'Tire_Pressure', 'Fuel_Consumption', 'Battery_Status',
       'Vibration_Levels', 'Oil_Quality', 'Failure_History',
       'Anomalies_Detected', 'Diagnostic_Trouble_Code_Count' ,'Brake_Condition'  ]

df= df[required_columns]

print("New df columns : ", df.columns)
print(df.head())
df = df[required_columns]

df = df.sample(
    n=10000,
    random_state=42
).reset_index(drop=True)
df.to_csv("data/fleet_sample.csv", index=False)

# print(df.info())
# print(df.describe(include='all'))

categorical_columns = [
    "Make_and_Model",
    "Vehicle_Type",
    "Route_Info",
    "Weather_Conditions",
    "Road_Conditions",
    "Brake_Condition",
]

for col in categorical_columns:
    print(f"\n==== {col} ====")
    print(df[col].value_counts())

numerical_columns = [
    "Usage_Hours",
    "Load_Capacity",
    "Actual_Load",
    "Days_Since_Last_Maintenance",
    "Engine_Temperature",
    "Tire_Pressure",
    "Fuel_Consumption",
    "Battery_Status",
    "Vibration_Levels",
    "Oil_Quality",
    "Failure_History",
    "Anomalies_Detected",
    "Diagnostic_Trouble_Code_Count",
]

print(df[numerical_columns].describe().T)