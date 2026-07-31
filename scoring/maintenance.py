import pandas as pd

def check_maintenance_score( df ):

    df = df.copy()
    
    df['Oil_Risk'] = 100 - df['Oil_Quality']
    df["Maintenance_Score"] = df[
        [
            "Failure_History",
            "Anomalies_Detected",
            "Diagnostic_Trouble_Code_Count",
            "Oil_Risk",
            "Days_Since_Last_Maintenance",
        ]
    ].mean(axis=1)

    return df