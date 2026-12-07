import sqlite3, random, datetime as dt, os

random.seed(42)
HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(HERE, "brightwave.db")
if os.path.exists(DB):
    os.remove(DB)
conn = sqlite3.connect(DB)
conn.executescript("""
CREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT NOT NULL, region TEXT NOT NULL, hire_date TEXT NOT NULL);
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, city TEXT NOT NULL, segment TEXT NOT NULL, joined TEXT NOT NULL);
CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, category TEXT NOT NULL, price REAL NOT NULL, cost REAL NOT NULL);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customers(id),
                     employee_id INTEGER NOT NULL REFERENCES employees(id), order_date TEXT NOT NULL,
                     status TEXT NOT NULL, channel TEXT NOT NULL);
CREATE TABLE order_items (id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL REFERENCES orders(id),
                          product_id INTEGER NOT NULL REFERENCES products(id), quantity INTEGER NOT NULL,
                          unit_price REAL NOT NULL, discount REAL);
""")

employees = [(1, "Dev Sharma", "North", "2019-03-01"), (2, "Anita Rao", "South", "2020-07-15"),
             (3, "Karan Mehta", "West", "2021-01-10"), (4, "Tara Iyer", "East", "2022-05-20"),
             (5, "Rahul Verma", "North", "2023-02-06"), (6, "Sneha Kapoor", "West", "2024-09-02")]
conn.executemany("INSERT INTO employees VALUES (?,?,?,?)", employees)

firsts = ["Aarav","Diya","Kabir","Meera","Rohan","Ananya","Vihaan","Isha","Arjun","Priya","Ishaan","Saanvi",
          "Aditya","Kavya","Reyansh","Tara","Dev","Zara"]
lasts = ["Sharma","Mehta","Rao","Iyer","Verma","Kapoor","Singh","Gupta","Nair","Reddy","Joshi","Patel"]
cities = ["Pune","Delhi","Mumbai","Bengaluru","Chennai","Jaipur","Kolkata","Hyderabad"]
segments = ["Consumer"] * 5 + ["Small Business"] * 3 + ["Corporate"] * 2
start_join, end_join = dt.date(2023, 1, 1), dt.date(2025, 6, 30)
customers = []
for i in range(1, 81):
    name = f"{random.choice(firsts)} {random.choice(lasts)}"
    joined = start_join + dt.timedelta(days=random.randint(0, (end_join - start_join).days))
    customers.append((i, name, random.choice(cities), random.choice(segments), joined.isoformat()))
conn.executemany("INSERT INTO customers VALUES (?,?,?,?,?)", customers)

products = [
    (1, "Wireless Mouse", "Accessories", 799, 420), (2, "Mechanical Keyboard", "Accessories", 2499, 1350),
    (3, "USB-C Hub", "Accessories", 1999, 1100), (4, "Phone Case", "Accessories", 399, 120),
    (5, "Laptop Sleeve", "Accessories", 699, 300), (6, "Laptop Stand", "Office", 1299, 700),
    (7, "Desk Lamp", "Office", 899, 430), (8, "Notebook Set", "Office", 349, 150),
    (9, "Ergonomic Chair", "Furniture", 12999, 8200), (10, "Standing Desk", "Furniture", 21999, 14000),
    (11, "Bookshelf", "Furniture", 6999, 4100), (12, "Monitor 24in", "Electronics", 12999, 9400),
    (13, "Webcam HD", "Electronics", 2499, 1500), (14, "Noise-Cancel Headphones", "Electronics", 9999, 6100),
    (15, "Portable SSD 1TB", "Electronics", 7499, 4900),
]
conn.executemany("INSERT INTO products VALUES (?,?,?,?,?)", products)

statuses = ["delivered"] * 16 + ["returned"] * 2 + ["cancelled"] * 2 + ["pending"]
channels = ["web"] * 5 + ["store"] * 3 + ["phone"] * 2
order_start, order_end = dt.date(2025, 1, 1), dt.date(2026, 6, 30)
orders, items = [], []
item_id = 1
for oid in range(1, 501):
    cust = random.randint(1, 76)   # customers 77 to 80 never order
    emp = random.randint(1, 6)
    day = order_start + dt.timedelta(days=random.randint(0, (order_end - order_start).days))
    status = random.choice(statuses)
    channel = random.choice(channels)
    orders.append((oid, cust, emp, day.isoformat(), status, channel))
    for _ in range(random.randint(1, 4)):
        pid = random.randint(1, 14)   # product 15 is never ordered
        qty = random.randint(1, 4)
        price = products[pid - 1][3]
        discount = random.choice([0, 0, 0, 0, 0.05, 0.10, 0.15])
        items.append((item_id, oid, pid, qty, price, discount if discount else None))
        item_id += 1
conn.executemany("INSERT INTO orders VALUES (?,?,?,?,?,?)", orders)
conn.executemany("INSERT INTO order_items VALUES (?,?,?,?,?,?)", items)
conn.commit()
conn.close()
print("brightwave.db created at", DB)
