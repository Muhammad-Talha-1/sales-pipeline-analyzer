import re
import pandas as pd
import logging

logger = logging.getLogger(__name__)

def clean_phone(phone: str) -> str:
    """Remove all non-digit characters from phone."""
    return re.sub(r"[^\d]", "", phone)

def is_valid_email(email: str) -> bool:
    """Validate email format."""
    return bool(re.match(r"^[\w.-]+@[\w.-]+\.\w{2,}$", email))

def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Full cleaning pipeline for sales DataFrame."""
    logger.info("Starting data cleaning...")
    
    # Drop nulls
    df = df.dropna()
    
    # Clean phone numbers
    df["phone"] = df["phone"].apply(clean_phone)
    
    # Filter invalid emails
    df = df[df["email"].apply(is_valid_email)]
    
    # Add revenue column
    df["revenue"] = df["quantity"] * df["price"] * (1 - df["discount"])
    
    # Parse dates
    df["date"] = pd.to_datetime(df["date"])
    
    logger.info(f"Cleaning done. {len(df)} valid records.")
    return df