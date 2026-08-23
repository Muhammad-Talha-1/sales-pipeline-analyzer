import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path

def save_charts(df: pd.DataFrame, output_dir: str = "output/") -> None:
    Path(output_dir).mkdir(exist_ok=True)
    
    # Chart 1 — Revenue by Category (bar)
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Sales Pipeline Analysis", fontsize=16, fontweight="bold")
    
    # Revenue by category
    cat_rev = df.groupby("category")["revenue"].sum().reset_index()
    sns.barplot(data=cat_rev, x="category", y="revenue", ax=axes[0,0], palette="Blues_d")
    axes[0,0].set_title("Revenue by Category")
    
    # Revenue by sales rep
    rep_rev = df.groupby("sales_rep")["revenue"].sum().reset_index()
    sns.barplot(data=cat_rev, x="category", y="revenue", hue="category", legend=False, ax=axes[0,0], palette="Blues_d")    
    axes[0,1].set_title("Revenue by Sales Rep")
    
    # Revenue distribution
    sns.histplot(df["revenue"], ax=axes[1,0], kde=True, color="steelblue")
    axes[1,0].set_title("Revenue Distribution")
    
    # Revenue over time
    df_time = df.groupby("date")["revenue"].sum().reset_index()
    axes[1,1].plot(df_time["date"], df_time["revenue"], marker="o", color="coral")
    axes[1,1].set_title("Revenue Over Time")
    axes[1,1].tick_params(axis="x", rotation=45)
    
    plt.tight_layout()
    plt.savefig(f"{output_dir}sales_report.png", dpi=150)
    plt.close()
    print(f"Charts saved to {output_dir}sales_report.png")