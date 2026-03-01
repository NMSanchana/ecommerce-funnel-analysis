import pandas as pd
import numpy as np

from datetime import datetime, timedelta

np.random.seed(42)

# Parameters
num_users = 1000
users = np.arange(1, num_users + 1)

device_types = ["Mobile", "Desktop"]
traffic_sources = ["Organic", "Paid Ads", "Referral"]

# Create sessions
data = []

for user in users:
    num_sessions = np.random.randint(1, 4)
    
    for s in range(num_sessions):
        session_id = f"S{user}_{s}"
        
        device = np.random.choice(device_types, p=[0.6, 0.4])
        traffic = np.random.choice(traffic_sources, p=[0.5, 0.3, 0.2])
        
        start_date = datetime(2024, 1, 1)
        visit_date = start_date + timedelta(days=np.random.randint(0, 180))
        
        homepage = 1
        product_view = np.random.binomial(1, 0.85)
        add_to_cart = np.random.binomial(1, 0.6) if product_view else 0
        checkout = np.random.binomial(1, 0.5) if add_to_cart else 0
        payment = np.random.binomial(1, 0.7) if checkout else 0
        
        revenue = np.random.randint(500, 5000) if payment else 0
        
        data.append([
            user, session_id, visit_date, device, traffic,
            homepage, product_view, add_to_cart,
            checkout, payment, revenue
        ])


columns = [
    "User_ID", "Session_ID", "Visit_Date", "Device_Type", "Traffic_Source",
    "Homepage", "Product_View", "Add_to_Cart",
    "Checkout", "Payment", "Revenue"
]


df = pd.DataFrame(data, columns=columns)

# Save dataset
df.to_csv("data/ecommerce_funnel_data.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
