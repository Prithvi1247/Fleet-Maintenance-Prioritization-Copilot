import pandas as pd

def calculate_operational( df ):

    df = df.copy()

    df['Operational_Score' ] = df[
        [
            'Usage_Hours',
            'Actual_Load',
            'Fuel_Consumption'
        ]
    ].mean( axis = 1 )

    return df