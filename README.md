# FastAPI Polars Lightweight Reporting Stack

A high-performance sales reporting API built with FastAPI and Polars for efficient data processing and aggregation.

## Features

- **FastAPI** - Modern, fast web framework for building APIs
- **Polars** - Lightning-fast DataFrame library with lazy evaluation
- **Efficient Caching** - LRU cache for optimized data loading
- **Performance Monitoring** - Built-in execution time and memory tracking
- **10,000+ Sales Records** - Synthetic dataset for testing and demonstration

## Project Structure

```
.
├── main.py                    # FastAPI application with reporting endpoints
├── utils.py                   # Data loading and performance utilities
├── generate_sales_data.py     # Script to generate synthetic sales data
├── data/
│   ├── sales.csv             # Original sample data
│   └── generated_sales.csv   # Generated 10,000 row dataset
└── README.md
```

## Installation

1. Install dependencies:
```bash
pip install fastapi uvicorn polars pandas psutil
```

## Usage

### Generate Sample Data

Generate 10,000 rows of synthetic sales data:

```bash
python3 generate_sales_data.py
```

This creates `data/generated_sales.csv` with columns:
- `date` - Month in YYYY-MM format
- `product` - Product name (iPhones, MacBooks, iPads, etc.)
- `region` - Sales region (North, South, East, West, Central)
- `total_sales` - Sales amount in dollars

### Run the API Server

```bash
python3 main.py
```

The server starts on `http://0.0.0.0:9090`

### API Endpoints

#### GET `/report`

Get aggregated sales data with optional filters.

**Query Parameters:**
- `region` (optional) - Filter by region (e.g., "West", "North")
- `product` (optional) - Filter by product (e.g., "iPhone 15", "MacBook Pro")

**Examples:**

```bash
# Get all sales aggregated by date and product
curl http://localhost:9090/report

# Filter by region
curl http://localhost:9090/report?region=West

# Filter by product
curl http://localhost:9090/report?product=iPhone%2015

# Filter by both
curl http://localhost:9090/report?region=West&product=MacBook%20Pro
```

**Response Format:**
```json
[
  {
    "date": "2023-01",
    "product": "iPhone 15",
    "total_sales": 1234567
  },
  ...
]
```

## Performance Optimizations

### Lazy Evaluation with Polars

The application uses Polars' lazy evaluation (`scan_csv`) to optimize query performance:

1. **CSV scanning** happens once and is cached
2. **Filters** are applied lazily without loading full dataset
3. **Aggregations** are optimized by the query planner
4. **Collection** happens only when results are needed

### Caching Strategy

```python
@lru_cache(maxsize=1)
def get_cached_data():
    return load_data_util()
```

The lazy frame is cached to avoid re-scanning the CSV on every request, while still allowing efficient filtering per request.

### Performance Monitoring

The `@measure_performance` decorator tracks:
- Execution time
- Memory usage

Example output:
```
⏱ get_report_pl took 0.15s, used 12.3 MB
```

## Data Schema

### Sales Data

| Column | Type | Description |
|--------|------|-------------|
| date | Date | Month in YYYY-MM format |
| product | String | Product name |
| region | String | Sales region |
| total_sales | Integer | Sales amount in dollars |

### Products

- iPhone 13, iPhone 14, iPhone 15
- MacBook Air, MacBook Pro
- iPad, iPad Pro, iPad Air
- Apple Watch
- AirPods, AirPods Pro
- Mac Mini, iMac, Mac Studio

### Regions

- North
- South
- East
- West
- Central

## Technical Details

### Why Polars?

- **10-100x faster** than Pandas for large datasets
- **Lazy evaluation** - only processes what's needed
- **Memory efficient** - optimized query execution
- **Parallel processing** - utilizes all CPU cores

### Date Handling

Dates are stored in `YYYY-MM` format and parsed using:

```python
pl.col("date").str.strptime(pl.Date, format="%Y-%m")
```

## Development

### Adding New Endpoints

1. Define endpoint in `main.py`
2. Use `get_cached_data()` to access the lazy frame
3. Apply filters with `.filter()`
4. Aggregate with `.group_by()` and `.agg()`
5. Return results with `.collect().to_dicts()`

### Example:

```python
@app.get("/top-products")
def get_top_products(limit: int = 10):
    data = get_cached_data()
    
    top = (data
        .group_by("product")
        .agg(pl.col("total_sales").sum())
        .sort("total_sales", descending=True)
        .limit(limit)
    )
    
    return top.collect().to_dicts()
```

## License

MIT
