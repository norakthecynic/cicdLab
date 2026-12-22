import argparse
import json
from pathlib import Path
 
BASE_DIR = Path(__file__).resolve().parent.parent
 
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
 
 
def run_pipeline(environment):
 
    with open(BASE_DIR / "config" / f"{environment}.json") as file:
        config = json.load(file)
 
    df = pd.read_csv(BASE_DIR / config["source"])
 
    result = transform_orders(df)
 
    target = BASE_DIR / config["target"]
    target.parent.mkdir(parents=True, exist_ok=True)
 
    result.to_parquet(target, index=False)
 
    print(f"Environment: {environment}")
    print(f"Input records: {len(df)}")
    print(f"Output records: {len(result)}")
    print(f"Revenue: {result['revenue'].sum()}")
 
 
if __name__ == "__main__":
 
    parser = argparse.ArgumentParser()
 
    parser.add_argument(
        "--env",
        choices=["dev", "qa", "prod"],
        required=True
    )
 
    args = parser.parse_args()
 
    run_pipeline(args.env)