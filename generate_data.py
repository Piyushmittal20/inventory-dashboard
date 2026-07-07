"""
generate_data.py
Generates a realistic synthetic inventory dataset for the dashboard.
Run this once to create data/inventory_data.csv (already included, but you
can re-run to regenerate fresh random data at any time).
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

categories = ["Electronics", "Groceries", "Apparel", "Home & Kitchen",
              "Sports & Fitness", "Beauty & Personal Care", "Stationery", "Toys"]

suppliers = ["Global Supply Co.", "Metro Distributors", "Prime Wholesale",
             "Apex Traders", "Unity Logistics", "Northstar Vendors"]

product_names = {
    "Electronics": ["Wireless Earbuds", "Bluetooth Speaker", "Smartwatch", "USB-C Cable", "Power Bank", "LED Desk Lamp"],
    "Groceries": ["Basmati Rice 5kg", "Cooking Oil 1L", "Green Tea Box", "Organic Honey", "Whole Wheat Atta", "Instant Noodles Pack"],
    "Apparel": ["Cotton T-Shirt", "Denim Jeans", "Winter Jacket", "Running Shoes", "Formal Shirt", "Sports Cap"],
    "Home & Kitchen": ["Non-Stick Pan", "Storage Containers", "Bed Sheet Set", "Blender", "Table Lamp", "Cutlery Set"],
    "Sports & Fitness": ["Yoga Mat", "Dumbbell Set", "Resistance Bands", "Cricket Bat", "Football", "Skipping Rope"],
    "Beauty & Personal Care": ["Face Wash", "Shampoo Bottle", "Moisturizer Cream", "Sunscreen SPF50", "Hair Oil", "Lip Balm"],
    "Stationery": ["Notebook Pack", "Gel Pen Set", "Sticky Notes", "Desk Organizer", "Highlighter Pack", "Whiteboard Marker"],
    "Toys": ["Building Blocks Set", "Remote Control Car", "Puzzle 500pc", "Action Figure", "Board Game", "Soft Plush Toy"]
}

feedback_pool = {
    "positive": [
        "Excellent quality product, arrived well packaged and on time.",
        "Great value for money, will definitely restock this item.",
        "Customers love this product, sales have been consistently strong.",
        "Supplier delivered ahead of schedule, very reliable partner.",
        "High demand item, restocking quickly resolved the shortage.",
        "Top rated by customers, very few returns on this batch.",
        "Packaging was excellent and product quality exceeded expectations.",
        "Fast moving item with great customer satisfaction scores."
    ],
    "neutral": [
        "Product meets standard specifications, nothing unusual to report.",
        "Average sales this month, stock levels holding steady.",
        "Delivery was on schedule, no major issues encountered.",
        "Standard restock cycle completed without complications.",
        "Feedback has been mixed but generally acceptable.",
        "Item performs as expected, no significant customer complaints."
    ],
    "negative": [
        "Received several complaints about packaging damage during transit.",
        "Supplier delayed the shipment causing a stock shortage.",
        "Customers reported quality issues, considering a supplier review.",
        "Product return rate is higher than acceptable this quarter.",
        "Stock arrived with defects, needs quality inspection before sale.",
        "Slow moving item, sales have declined significantly this month.",
        "Multiple customer complaints about durability of this product.",
        "Supplier reliability has been poor with frequent delivery delays."
    ]
}

rows = []
product_id = 1000

for category, names in product_names.items():
    for name in names:
        for variant in range(1, 3):  # 2 SKUs per product name for volume
            stock_qty = int(np.random.randint(0, 500))
            reorder_level = int(np.random.randint(20, 100))
            unit_price = round(np.random.uniform(5, 250), 2)
            sales_30d = int(np.random.randint(0, 300))
            lead_time_days = int(np.random.randint(2, 21))
            last_restocked = datetime.now() - timedelta(days=int(np.random.randint(1, 90)))

            sentiment_class = np.random.choice(
                ["positive", "neutral", "negative"], p=[0.5, 0.3, 0.2]
            )
            feedback_text = np.random.choice(feedback_pool[sentiment_class])

            rows.append({
                "Product ID": f"SKU-{product_id}",
                "Product Name": f"{name} {'- Variant ' + str(variant) if variant > 1 else ''}".strip(),
                "Category": category,
                "Supplier": np.random.choice(suppliers),
                "Stock Quantity": stock_qty,
                "Reorder Level": reorder_level,
                "Unit Price (INR)": unit_price,
                "Inventory Value (INR)": round(stock_qty * unit_price, 2),
                "Sales Last 30 Days": sales_30d,
                "Lead Time (Days)": lead_time_days,
                "Last Restocked Date": last_restocked.strftime("%Y-%m-%d"),
                "Customer/Supplier Feedback": feedback_text
            })
            product_id += 1

df = pd.DataFrame(rows)
df.to_csv("data/inventory_data.csv", index=False)
print(f"Generated {len(df)} rows -> data/inventory_data.csv")
