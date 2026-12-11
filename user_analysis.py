import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Create sample data
data = { 
    "user_id": range(1, 11),
    "daily_minutes": [20, 35, 45, 60, 15, 80, 90, 25, 50, 70],
    "purchase_amounts": [0, 10, 15, 30, 0, 50, 60, 5, 20, 40]
}

df = pd.DataFrame(data)
print(df)

# Extract the daily_minutes column as a numpy array
minutes = df['daily_minutes'].to_numpy()

# Calculate statistics
average_minutes = np.mean(minutes)
median_minutes = np.median(minutes)
std_dev_minutes = np.std(minutes)
maximum = np.max(minutes)
minimum = np.min(minutes)

# Print statistics
print(f"Average daily minutes: {average_minutes}")
print(f"Median daily minutes: {median_minutes}")
print(f"Standard deviation of daily minutes: {std_dev_minutes}")
print(f"Maximum daily minutes: {maximum}")
print(f"Minimum daily minutes: {minimum}")