# 🚀 Sales Pipeline Analyzer

> A production-style data engineering pipeline built in Python — ingests raw sales data, cleans it, analyzes it, visualizes it, and generates automated reports.

---

## 📌 What This Does

Most businesses receive raw, messy sales data every day. This project simulates a real data engineering workflow:

1. **Ingests** raw CSV sales data
2. **Cleans** it — removes nulls, validates emails with regex, strips messy phone numbers
3. **Analyzes** it — total revenue, top products, best sales reps, category breakdowns
4. **Visualizes** it — 4 auto-generated charts saved as PNG
5. **Reports** it — async report generation with structured logging throughout

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| `pandas` | Data loading, cleaning, transformation |
| `numpy` | Statistical calculations (std deviation, aggregations) |
| `matplotlib` | Chart generation |
| `seaborn` | Beautiful chart styling |
| `asyncio` | Async report saving |
| `threading` | Concurrent pipeline execution |
| `regex (re)` | Phone cleaning, email validation |
| `dataclasses` | Typed data model (`SalesRecord`) |
| `functools` | `lru_cache` for config, `wraps` for decorators |
| `pathlib` | File path handling |
| `logging` | Structured pipeline logs |
| `pytest` | Unit tests |

---

## 🏗️ Project Structure

```
Sales_Pipeline/
│
├── data/
│   └── sales.csv            ← Raw input data
│
├── src/
│   ├── config.py            ← Cached pipeline configuration
│   ├── models.py            ← SalesRecord dataclass with @property
│   ├── cleaner.py           ← Regex cleaning + DataFrame transformation
│   ├── pipeline.py          ← OOP pipeline with @timer decorator
│   ├── analyzer.py          ← Insights + revenue generator
│   └── visualizer.py        ← 4-chart matplotlib/seaborn dashboard
│
├── tests/
│   └── test_pipeline.py     ← pytest unit tests
│
├── output/
│   └── sales_report.png     ← Auto-generated chart (created on run)
│
├── main.py                  ← Entry point
├── requirements.txt
└── README.md
```

---

## ⚡ Quickstart

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/sales-pipeline-analyzer.git
cd sales-pipeline-analyzer

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the pipeline
python main.py

# 5. Run tests
pytest tests/
```

---

## 📊 Sample Output

```
INFO | Pipeline starting...
INFO | Loaded 10 rows from data\sales.csv
INFO | load took 0.01s
INFO | Cleaning done. 10 valid records.
INFO | clean took 0.02s
INFO | Pipeline complete.

📦 Order Revenue Breakdown:
  ORD-001: PKR 135,000.0
  ORD-002: PKR 213,750.0
  ...

📊 SALES REPORT
========================================
  total_revenue       : 638,700.0
  avg_order_value     : 63,870.0
  top_product         : Phone
  top_sales_rep       : Ahmed
  best_category       : Electronics
  total_orders        : 10
```

---

## 📈 Generated Charts

The pipeline auto-generates a 4-panel dashboard saved to `output/sales_report.png`:

- **Revenue by Category** — Which category drives the most revenue
- **Revenue by Sales Rep** — Individual rep performance
- **Revenue Distribution** — Histogram with KDE curve
- **Revenue Over Time** — Daily revenue trend line

---

## 🧪 Tests

```bash
pytest tests/ -v
```

```
tests/test_pipeline.py::test_clean_phone        PASSED
tests/test_pipeline.py::test_valid_email        PASSED
tests/test_pipeline.py::test_clean_dataframe    PASSED
```

---

## 💡 Key Engineering Concepts Used

- **OOP** — `SalesPipeline` class with clean separation of concerns
- **Dataclass + @property** — `SalesRecord` with auto-computed `revenue`
- **Decorators** — `@timer` with `@wraps` for pipeline benchmarking
- **Generators** — Memory-efficient `revenue_generator()` using `yield`
- **lru_cache** — Config loaded once, cached for all calls
- **asyncio** — Non-blocking report generation
- **Context managers** — Safe file handling throughout
- **Regex** — Phone number cleaning and email validation
- **Logging** — Structured logs at every pipeline stage
