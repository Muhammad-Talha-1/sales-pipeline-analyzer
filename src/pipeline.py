import logging
import time
import pandas as pd
from functools import wraps
from pathlib import Path
from src.config import get_config
from src.cleaner import clean_dataframe

logger = logging.getLogger(__name__)

# Decorator
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        logger.info(f"{func.__name__} took {round(time.time()-start, 2)}s")
        return result
    return wrapper

class SalesPipeline:
    def __init__(self):
        self.config = get_config()
        self.df: pd.DataFrame | None = None

    @timer
    def load(self) -> None:
        path = Path(self.config["data_path"])
        if not path.exists():
            raise FileNotFoundError(f"Data file not found: {path}")
        self.df = pd.read_csv(path)
        logger.info(f"Loaded {len(self.df)} rows from {path}")

    @timer
    def clean(self) -> None:
        if self.df is None:
            raise ValueError("No data loaded. Run load() first.")
        self.df = clean_dataframe(self.df)

    def run(self) -> pd.DataFrame:
        logger.info("Pipeline starting...")
        self.load()
        self.clean()
        logger.info("Pipeline complete.")
        return self.df