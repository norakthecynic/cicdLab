from pathlib import Path
 
import pandas as pd
 
 
def transform_orders(df):

    result = df[

        (df["status"] == "Completed")
& df["order_id"].notna()
& df["customer_id"].notna()
& (df["quantity"] >= 0)
& (df["unit_price"] >= 0)

    ].copy()
 
    result["revenue"] = (

        result["quantity"] * result["unit_price"]

    )
 
    return result
 
 
def run_pipeline():

    df = pd.read_csv("C:/Users/Karon Bowser/Desktop/Python/1222/data/orders.csv")
 
    result = transform_orders(df)
 
    Path("output").mkdir(exist_ok=True)
 
    result.to_parquet(

        "output/orders.parquet",

        index=False

    )
 
    print(result)

    print("Total Revenue:", result["revenue"].sum())
 
 
if __name__ == "__main__":

    run_pipeline()
 