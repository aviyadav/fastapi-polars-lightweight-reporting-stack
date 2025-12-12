from fastapi import FastAPI, Query
from typing import Optional
from utils import load_data as load_data_util, measure_performance
import polars as pl

from functools import lru_cache

app = FastAPI()

@lru_cache(maxsize=1)
def get_cached_data():
    """Cache the lazy frame to avoid reloading the CSV on every request"""
    return load_data_util()

@app.get("/report")
@measure_performance
def get_report_pl(region: Optional[str] = None, product: Optional[str] = None):
    # Get the cached lazy frame
    data = get_cached_data()
    
    if region:
        data = data.filter(pl.col("region") == region)
    if product:
        data = data.filter(pl.col("product") == product)
    
    summary = data.group_by(['date', 'product']).agg(pl.col("total_sales").sum())
    return summary.collect().to_dicts()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=9090)
