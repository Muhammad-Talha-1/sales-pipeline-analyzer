import logging
import asyncio
from src.pipeline import SalesPipeline
from src.analyzer import analyze, revenue_generator
from src.visualizer import save_charts

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

async def save_report(insights: dict) -> None:
    """Simulate async report saving."""
    await asyncio.sleep(0.5)
    print("\nSALES REPORT")
    print("=" * 40)
    for key, value in insights.items():
        print(f"  {key:<20}: {value}")

def main():
    # Run pipeline
    pipeline = SalesPipeline()
    df = pipeline.run()

    # Analyze
    insights = analyze(df)

    # Generator — print each order revenue
    print("\n Order Revenue Breakdown:")
    for record in revenue_generator(df):
        print(f"  {record['order']}: PKR {record['revenue']:,}")

    # Save charts
    save_charts(df)

    # Async report
    asyncio.run(save_report(insights))

if __name__ == "__main__":
    main()