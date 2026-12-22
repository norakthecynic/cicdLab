import pandas as pd
 
from src.orders import transform_orders
 
 
def test_completed_orders():
    df = pd.DataFrame({
        "order_id": [101, 102],
        "customer_id": ["C001", "C002"],
        "quantity": [2, 1],
        "unit_price": [100, 500],
        "status": ["Completed", "Cancelled"]
    })
 
    result = transform_orders(df)
 
    assert len(result) == 1
    assert result.iloc[0]["order_id"] == 101
    assert result.iloc[0]["revenue"] == 200
 
 
def test_negative_quantity():
    df = pd.DataFrame({
        "order_id": [101],
        "customer_id": ["C001"],
        "quantity": [-2],
        "unit_price": [100],
        "status": ["Completed"]
    })
 
    result = transform_orders(df)
 
    assert result.empty
 
 
def test_total_revenue():
    df = pd.read_csv("C:/Users/Karon Bowser/Desktop/Python/1222/data/orders.csv")
 
    result = transform_orders(df)
 
    assert result["revenue"].sum() == 850