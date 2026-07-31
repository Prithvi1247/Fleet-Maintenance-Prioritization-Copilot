import pandas as pd
import pydantic 
from scoring.fleet_health import calculate_fleet_health
from scoring.maintenance import check_maintenance_score
from scoring.normalize import normalize_df
from scoring.operational import calculate_operational
from scoring.safety import calculate_safety

from fastapi import FastAPI, Request,UploadFile, File



app= FastAPI()

@app.get("/")
def read_root():
    return {"message" : "Hello World"}

@app.post("/upload")
def upload_csv(file: UploadFile = File(...)):
    
    df = pd.read_csv(file.file)


    return {
        "rows":df.shape[0],
        "columns":df.shape[1],
        "column_name" : df.columns.tolist()
        }

@app.post("/analyze")
def analyze(file : UploadFile = File(...)):

    df= pd.read_csv(file.file)

    df= normalize_df(df)
    df = calculate_safety(df)
    df= check_maintenance_score(df)
    df = calculate_operational(df)
    df= calculate_fleet_health(df)

    return df[
        [
            "Vehicle_ID",
            "Safety_Score",
            "Maintenance_Score",
            "Operational_Score",
            "Fleet_Health_Index",
        ]
    ].head(20).to_dict(orient="records")



if __name__ == "__main__":
    pass