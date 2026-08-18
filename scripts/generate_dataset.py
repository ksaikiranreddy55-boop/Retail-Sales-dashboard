import os
import random
import datetime
import csv

# Ensure target directories exist
os.makedirs("data", exist_ok=True)
os.makedirs("scripts", exist_ok=True)

random.seed(42)

# --- Configuration & Reference Data ---

SEGMENTS = ["Consumer", "Corporate", "Home Office"]
SEGMENT_WEIGHTS = [0.52, 0.30, 0.18]

SHIP_MODES = ["Standard Class", "Second Class", "First Class", "Same Day"]
SHIP_MODE_WEIGHTS = [0.60, 0.20, 0.15, 0.05]

REGIONS = {
    "West": [
        ("California", "Los Angeles", "90036"),
        ("California", "San Francisco", "94109"),
        ("California", "San Diego", "92109"),
        ("Washington", "Seattle", "98101"),
        ("Oregon", "Portland", "97201"),
        ("Colorado", "Denver", "80202"),
        ("Arizona", "Phoenix", "85001"),
    ],
    "East": [
        ("New York", "New York City", "10024"),
        ("Pennsylvania", "Philadelphia", "19104"),
        ("Massachusetts", "Boston", "02108"),
        ("Ohio", "Columbus", "43215"),
        ("Maryland", "Baltimore", "21201"),
    ],
    "Central": [
        ("Illinois", "Chicago", "60611"),
        ("Texas", "Houston", "77002"),
        ("Texas", "Dallas", "75201"),
        ("Michigan", "Detroit", "48201"),
        ("Minnesota", "Minneapolis", "55401"),
        ("Indiana", "Indianapolis", "46204"),
    ],
    "South": [
        ("Florida", "Miami", "33133"),
        ("Georgia", "Atlanta", "30303"),
        ("North Carolina", "Charlotte", "28202"),
        ("Virginia", "Richmond", "23219"),
        ("Tennessee", "Nashville", "37201"),
    ],
}

CATEGORIES = {
    "Technology": {
        "Phones": [
            ("TEC-PH-10000576", "Apple iPhone 14 Pro 128GB", 999.0, 0.38),
            ("TEC-PH-10001463", "Samsung Galaxy S23 Ultra", 1199.0, 0.35),
            ("TEC-PH-10002033", "Google Pixel 7 Pro", 899.0, 0.32),
            ("TEC-PH-10004518", "Motorola Edge 30 Ultra", 699.0, 0.28),
        ],
        "Copiers": [
            ("TEC-CO-10004722", "Canon imageCLASS Advanced Copier", 1749.0, 0.45),
            ("TEC-CO-10001449", "Hewlett Packard Laser Multifunction Printer", 1299.0, 0.40),
            ("TEC-CO-10003769", "Sharp Digital Heavy-Duty Copier", 2499.0, 0.48),
        ],
        "Accessories": [
            ("TEC-AC-10003033", "Logitech MX Master 3S Wireless Mouse", 99.0, 0.42),
            ("TEC-AC-10002049", "Anker 737 Power Bank 24,000mAh", 149.0, 0.38),
            ("TEC-AC-10000854", "SanDisk 1TB Extreme Portable SSD", 129.0, 0.35),
            ("TEC-AC-10001212", "Keychron K2 Mechanical Keyboard", 89.0, 0.40),
        ],
        "Machines": [
            ("TEC-MA-10000822", "3D Systems Touch 3D Printer", 1499.0, 0.22),
            ("TEC-MA-10001685", "Cisco IP Phone 8851 Gigabit", 450.0, 0.30),
            ("TEC-MA-10002412", "Zebra Thermal Barcode Printer", 750.0, 0.28),
        ],
    },
    "Office Supplies": {
        "Binders": [
            ("OFF-BI-10000545", "GBC Heavy-Duty Ring Binder", 18.0, 0.40),
            ("OFF-BI-10001924", "Avery Durable Slant Ring Binder", 12.0, 0.42),
            ("OFF-BI-10003684", "Wilson Jones Heavy Duty View Binder", 22.0, 0.38),
        ],
        "Paper": [
            ("OFF-PA-10002365", "Xerox 210000 Premium Multipurpose Paper", 35.0, 0.45),
            ("OFF-PA-10004040", "Hammermill Copy & Print Paper 20lb", 28.0, 0.42),
            ("OFF-PA-10001801", "HP All-in-One Printing Paper 500 Sheets", 18.0, 0.40),
        ],
        "Storage": [
            ("OFF-ST-10000760", "Fellowes Bankers Box Heavy Duty", 45.0, 0.30),
            ("OFF-ST-10001414", "Sterilite Modular Stacking Drawers", 65.0, 0.28),
            ("OFF-ST-10002615", "Akro-Mils Plastic Storage Cabinets", 85.0, 0.32),
        ],
        "Art": [
            ("OFF-AR-10000246", "Prismacolor Premier Colored Pencils 72-Pack", 48.0, 0.35),
            ("OFF-AR-10001955", "Copic Sketch Markers Dual Tip 12-Set", 75.0, 0.32),
        ],
        "Appliances": [
            ("OFF-AP-10001492", "Hamilton Beach Compact Refrigerator", 189.0, 0.25),
            ("OFF-AP-10002899", "Breville Smart Coffee Maker", 220.0, 0.28),
            ("OFF-AP-10000358", "Fellowes Powershred Cross-Cut Shredder", 140.0, 0.30),
        ],
        "Envelopes": [
            ("OFF-EN-10001335", "Quality Park Self-Seal Envelopes #10", 15.0, 0.40),
            ("OFF-EN-10002500", "Mead Padded Bubble Mailers 25-Pack", 24.0, 0.38),
        ],
        "Labels": [
            ("OFF-LA-10000240", "Avery Address Labels for Laser Printers", 14.0, 0.45),
            ("OFF-LA-10001155", "DYMO Large Shipping Labels", 22.0, 0.42),
        ],
        "Fasteners": [
            ("OFF-FA-10000621", "Bostitch Heavy Duty Stapler & Staples", 19.0, 0.40),
            ("OFF-FA-10001344", "Binder Clips Assorted Sizes 100-Pack", 9.0, 0.45),
        ],
        "Supplies": [
            ("OFF-SU-10001165", "Fiskars Ergonomic Titanium Scissors", 16.0, 0.35),
            ("OFF-SU-10002881", "Acme Precision Paper Trimmer", 38.0, 0.30),
        ],
    },
    "Furniture": {
        "Chairs": [
            ("FUR-CH-10000454", "Herman Miller Aeron Ergonomic Chair", 1250.0, 0.18),
            ("FUR-CH-10001215", "Steelcase Gesture Desk Chair", 1100.0, 0.20),
            ("FUR-CH-10002304", "HON Executive High-Back Leather Chair", 450.0, 0.15),
            ("FUR-CH-10003810", "OFM Mesh Ergonomic Task Chair", 220.0, 0.12),
        ],
        "Tables": [
            ("FUR-TA-10000578", "Riverside Executive Conference Table", 1450.0, -0.05),
            ("FUR-TA-10001539", "Bush Furniture Executive L-Shaped Desk", 890.0, -0.08),
            ("FUR-TA-10002774", "Lesro Modular Training Table", 650.0, -0.02),
            ("FUR-TA-10003112", "Balt Adjustable Standing Desk", 550.0, 0.05),
        ],
        "Bookcases": [
            ("FUR-BO-10001798", "Bush Somerset 5-Shelf Bookcase", 260.0, -0.04),
            ("FUR-BO-10002213", "Sauder Heritage Wooden Bookcase", 320.0, -0.06),
            ("FUR-BO-10004834", "Dania 3-Tier Bookcase Cherry", 180.0, 0.02),
        ],
        "Furnishings": [
            ("FUR-FU-10001487", "Tenex Anti-Fatigue Desk Mat", 45.0, 0.25),
            ("FUR-FU-10002447", "Eldon Executive Desk Pad Organizer", 35.0, 0.28),
            ("FUR-FU-10000260", "Luxo LED Task Desk Lamp", 85.0, 0.22),
        ],
    },
}

FIRST_NAMES = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth",
               "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen",
               "Christopher", "Nancy", "Daniel", "Lisa", "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra",
               "Donald", "Ashley", "Steven", "Kimberly", "Paul", "Emily", "Andrew", "Donna", "Joshua", "Michelle"]

LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
              "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
              "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson"]

# Build Customer Directory (800 Unique Customers)
CUSTOMERS = []
for i in range(800):
    fn = random.choice(FIRST_NAMES)
    ln = random.choice(LAST_NAMES)
    cid = f"{fn[:2].upper()}{ln[:2].upper()}-{10000 + i}"
    segment = random.choices(SEGMENTS, weights=SEGMENT_WEIGHTS)[0]
    CUSTOMERS.append({"id": cid, "name": f"{fn} {ln}", "segment": segment})


def generate_orders(num_orders=5500):
    start_date = datetime.date(2023, 1, 1)
    end_date = datetime.date(2025, 12, 31)
    date_range_days = (end_date - start_date).days

    rows = []

    order_seq = 100000

    for _ in range(num_orders):
        order_seq += 1
        # Weight date selection to show seasonality (Q4 spike)
        day_offset = random.randint(0, date_range_days)
        order_date = start_date + datetime.timedelta(days=day_offset)

        # Seasonal volume boost in Nov/Dec
        if order_date.month in [11, 12] and random.random() < 0.35:
            # Repeat order date generation for holiday boost
            order_date = datetime.date(order_date.year, order_date.month, random.randint(1, 28))

        # Shipping delay (1 to 7 days)
        ship_mode = random.choices(SHIP_MODES, weights=SHIP_MODE_WEIGHTS)[0]
        if ship_mode == "Same Day":
            ship_days = 0
        elif ship_mode == "First Class":
            ship_days = random.randint(1, 2)
        elif ship_mode == "Second Class":
            ship_days = random.randint(2, 4)
        else:
            ship_days = random.randint(4, 7)

        ship_date = order_date + datetime.timedelta(days=ship_days)

        # Region & Location
        region_name = random.choice(list(REGIONS.keys()))
        state, city, postal_code = random.choice(REGIONS[region_name])

        # Customer
        cust = random.choice(CUSTOMERS)

        # Order ID format: CA-2023-100142
        state_code = "CA" if region_name in ["West", "East"] else "US"
        order_id = f"{state_code}-{order_date.year}-{order_seq}"

        # Items in this order (1 to 4 items)
        num_items = random.choices([1, 2, 3, 4], weights=[0.55, 0.25, 0.15, 0.05])[0]

        for _ in range(num_items):
            cat_name = random.choices(["Technology", "Office Supplies", "Furniture"], weights=[0.35, 0.45, 0.20])[0]
            subcat_name = random.choice(list(CATEGORIES[cat_name].keys()))
            prod_info = random.choice(CATEGORIES[cat_name][subcat_name])

            prod_id, prod_name, base_price, base_margin = prod_info

            quantity = random.randint(1, 9)

            # Discounts: Tables and Binders get higher discounts
            if subcat_name in ["Tables", "Bookcases", "Binders"]:
                discount = random.choices([0.0, 0.10, 0.20, 0.30, 0.40, 0.50, 0.60], weights=[0.2, 0.2, 0.2, 0.15, 0.1, 0.1, 0.05])[0]
            elif cat_name == "Technology":
                discount = random.choices([0.0, 0.10, 0.15, 0.20], weights=[0.6, 0.2, 0.1, 0.1])[0]
            else:
                discount = random.choices([0.0, 0.10, 0.20, 0.30], weights=[0.5, 0.3, 0.15, 0.05])[0]

            # Price calculations
            unit_price = base_price
            line_sales = round(unit_price * quantity * (1.0 - discount), 2)

            # Profit Calculation with discount margin erosion
            # High discounts erode margin heavily: profit margin = base_margin - (discount * 1.3)
            actual_margin = base_margin - (discount * 1.35)
            # Add slight random noise (+/- 2%)
            actual_margin += random.uniform(-0.02, 0.02)

            line_profit = round(line_sales * actual_margin, 2)

            row = {
                "Order ID": order_id,
                "Order Date": order_date.strftime("%Y-%m-%d"),
                "Ship Date": ship_date.strftime("%Y-%m-%d"),
                "Ship Mode": ship_mode,
                "Customer ID": cust["id"],
                "Customer Name": cust["name"],
                "Customer Segment": cust["segment"],
                "Country": "United States",
                "City": city,
                "State": state,
                "Postal Code": postal_code,
                "Region": region_name,
                "Product ID": prod_id,
                "Category": cat_name,
                "Sub-Category": subcat_name,
                "Product Name": prod_name,
                "Sales": line_sales,
                "Quantity": quantity,
                "Discount": round(discount, 2),
                "Profit": line_profit,
            }
            rows.append(row)

    # Inject data quality anomalies for Data Cleaning demonstration
    # 1. Inject 15 duplicate rows
    duplicates = random.sample(rows, 15)
    rows.extend(duplicates)

    # 2. Inject 25 missing Postal Code entries
    for row in random.sample(rows, 25):
        row["Postal Code"] = ""

    # 3. Inject slight whitespace in customer names/category for 10 rows
    for row in random.sample(rows, 10):
        row["Customer Name"] = "  " + row["Customer Name"] + " "

    random.shuffle(rows)

    # Write to raw CSV
    output_path = os.path.join("data", "raw_retail_sales.csv")
    fieldnames = list(rows[0].keys())

    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} raw sales transaction records at {output_path}")


if __name__ == "__main__":
    generate_orders(num_orders=5500)
