"""
Generate synthetic sales data similar to the existing sales.csv file.
Creates 10,000 rows with Date, Product, Region, and Total_Sales columns.
"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


def generate_random_date(start_year=2023, end_year=2025):
    """Generate a random date between start_year and end_year."""
    start_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)
    
    time_between = end_date - start_date
    random_days = random.randrange(time_between.days)
    random_date = start_date + timedelta(days=random_days)
    
    # Format as YYYY-MM (matching the original format)
    return random_date.strftime("%Y-%m")


def generate_sales_data(num_rows=10000):
    """Generate synthetic sales data."""
    
    # Product catalog based on the original data
    products = [
        "iPhone 13", "iPhone 14", "iPhone 15",
        "MacBook Air", "MacBook Pro",
        "iPad", "iPad Pro", "iPad Air",
        "Apple Watch", "AirPods", "AirPods Pro",
        "Mac Mini", "iMac", "Mac Studio"
    ]
    
    # Regions
    regions = ["North", "South", "East", "West", "Central"]
    
    # Generate data
    sales_data = []
    
    for _ in range(num_rows):
        date = generate_random_date()
        product = random.choice(products)
        region = random.choice(regions)
        
        # Generate realistic sales figures based on product type
        # Premium products have higher sales values
        if "MacBook Pro" in product or "Mac Studio" in product:
            total_sales = random.randint(150000, 500000)
        elif "MacBook" in product or "iMac" in product:
            total_sales = random.randint(100000, 350000)
        elif "iPhone" in product:
            total_sales = random.randint(200000, 600000)
        elif "iPad Pro" in product:
            total_sales = random.randint(80000, 250000)
        elif "iPad" in product:
            total_sales = random.randint(50000, 200000)
        elif "Apple Watch" in product:
            total_sales = random.randint(40000, 150000)
        else:  # AirPods and accessories
            total_sales = random.randint(30000, 120000)
        
        sales_data.append({
            "date": date,
            "product": product,
            "region": region,
            "total_sales": total_sales
        })
    
    return sales_data


def save_to_csv(data, filename="data/generated_sales.csv"):
    """Save the generated data to a CSV file."""
    
    # Ensure the data directory exists
    filepath = Path(filename)
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    # Write to CSV
    with open(filepath, 'w', newline='') as csvfile:
        fieldnames = ["date", "product", "region", "total_sales"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        writer.writerows(data)
    
    print(f"✓ Successfully generated {len(data)} rows of sales data")
    print(f"✓ Saved to: {filepath.absolute()}")


def main():
    """Main function to generate and save sales data."""
    print("Generating sales data...")
    
    # Generate 10,000 rows
    sales_data = generate_sales_data(num_rows=10000)
    
    # Save to CSV in the data folder
    save_to_csv(sales_data, "data/generated_sales.csv")
    
    # Display sample data
    print("\nSample data (first 5 rows):")
    print("-" * 60)
    for i, row in enumerate(sales_data[:5], 1):
        print(f"{i}. {row['date']} | {row['product']:20} | {row['region']:8} | ${row['total_sales']:,}")


if __name__ == "__main__":
    main()
