import pandas as pd 


BRAKE_MAP = {
        "Good": 0,
        "Fair": 50,
        "Poor": 100
    }

def tire_risk(psi):
    if 32 <= psi <= 35:
        return 0
    elif 30 <= psi < 32 or 35 < psi <= 38:
        return 50
    else:
        return 100
    
def calculate_safety(df ):

    df = df.copy()
    df["Brake_Condition_Numeric" ] = df["Brake_Condition"].map(BRAKE_MAP)


    df["Battery_Risk"] = 100 - df["Battery_Status"]

    # Higher normalized value → Higher risk. We'll improve it in Version 2 if needed.
    
    # temp also kept same as 0-100 

    df["Tire_Risk"] = df["Tire_Pressure"].apply(tire_risk)

    df["Safety_Score"] = df[
            [
                "Brake_Condition_Numeric",
                "Battery_Risk",
                "Engine_Temperature",
                "Tire_Risk",
            ]
        ].mean(axis=1)

    return df


test_df = pd.read_csv(r"data/fleet_sample.csv")

df = calculate_safety(test_df)
df.to_csv("safety_output.csv")
print(df.head())