import argparse
import json
 
import pandas as pd
 
 
def smoke_test(environment):
 
    with open(f"config/{environment}.json") as file:
        config = json.load(file)
 
    df = pd.read_parquet(config["target"])
 
    assert len(df) == 3, "Incorrect record count"
 
    assert df["order_id"].is_unique, "Duplicate orders"
 
    assert set(df["order_id"]) == {101, 103, 105}
 
    assert df["revenue"].sum() == 850, "Incorrect revenue"
 
    print(f"Smoke test passed for {environment}")
 
 
if __name__ == "__main__":
 
    parser = argparse.ArgumentParser()
 
    parser.add_argument(
        "--env",
        choices=["dev", "qa", "prod"],
        required=True
    )
 
    args = parser.parse_args()
 
    smoke_test(args.env)