import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import pydantic 

def normalize_df(df ):
    AVOID_COLUMNS = {
    "vehicle_id",
    "Tire_pressure"
    }
    numeric_cols =  df.select_dtypes(include = "number").columns.tolist()
    mms = MinMaxScaler(feature_range=(0, 100)) #outputs numpy array by default
    mms.set_output(transform="pandas")

    for num_col in numeric_cols:
        if (num_col.lower() not in AVOID_COLUMNS ):
            df[[num_col]] = mms.fit_transform(df[[num_col]])
    
    return df

