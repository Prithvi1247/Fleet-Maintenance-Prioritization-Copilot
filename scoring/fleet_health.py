import pandas as pd

def calculate_fleet_health(df):

    df = df.copy()

    df["Fleet_Health_Index"] = (
        0.4 * df["Safety_Score"] +
        0.4 * df["Maintenance_Score"] +
        0.2 * df["Operational_Score"]
    )

    return df.sort_values(
        by="Fleet_Health_Index",
        ascending=False
    ).reset_index(drop=True)