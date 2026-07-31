import pandas as pd
import pydantic 
from scoring.fleet_health import calculate_fleet_health
from scoring.maintenance import check_maintenance_score
from scoring.normalize import normalize_df
from scoring.operational import calculate_operational
from scoring.safety import calculate_safety

data_path = 'data/fleet_sample.csv'

df = pd.read_csv(data_path)

df = normalize_df(df)

df = calculate_safety(df)
df = check_maintenance_score(df)
df = calculate_operational(df)
df = calculate_fleet_health(df)

print(
    df[
        [
            "Vehicle_ID",
            "Safety_Score",
            "Maintenance_Score",
            "Operational_Score",
            "Fleet_Health_Index",
        ]
    ].head(10)
)

df[
        [
            "Vehicle_ID",
            "Safety_Score",
            "Maintenance_Score",
            "Operational_Score",
            "Fleet_Health_Index",
        ]
    ].head(10).to_csv("main_result.csv")