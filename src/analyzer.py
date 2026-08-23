import numpy as np
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def analyze(df: pd.DataFrame) -> dict:
    """Generate key insights from cleaned data."""
    
    total_revenue = df["revenue"].sum()
    avg_order = df["revenue"].mean()
    std_dev = np.std(df["revenue"])
    
    top_product = df.groupby("product")["revenue"].sum().idxmax()
    top_rep = df.groupby("sales_rep")["revenue"].sum().idxmax()
    best_category = df.groupby("category")["revenue"].sum().idxmax()
    
    insights = {
        "total_revenue": round(total_revenue, 2),
        "avg_order_value": round(avg_order, 2),
        "std_deviation": round(std_dev, 2),
        "top_product": top_product,
        "top_sales_rep": top_rep,
        "best_category": best_category,
        "total_orders": len(df),
    }
    
    logger.info(f"Analysis complete: {insights}")
    return insights

# Generator — yield one row at a time (memory efficient)
def revenue_generator(df: pd.DataFrame):
    for _, row in df.iterrows():
        yield {
            "order": row["order_id"],
            "revenue": round(row["revenue"], 2)
        }