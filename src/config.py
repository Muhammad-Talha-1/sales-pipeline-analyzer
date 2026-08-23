from functools import lru_cache

@lru_cache
def get_config() -> dict:
    return{
        "data_path"     : "data/sales.csv",
        "output_path"   : "output/",
        "log_level"     : "INFO",
        "currency"      : "PKR"
    }