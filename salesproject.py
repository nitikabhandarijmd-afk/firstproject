# Simple Data Analysis Example
# You can run this on Google Colab or from GitHub

import pandas as pd
import matplotlib.pyplot as plt

# Create a small dataset
data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Sales': [120, 150, 170, 160, 180, 200]
}

# Convert to DataFrame
df = pd.DataFrame(data)

# Show the data
print("📊 Sales Data:")
print(df)

# Calculate average sales
average_sales = df['Sales'].mean()
print(f"\n✅ Average Sales: {average_sales:.2f}")

# Plot the data
plt.figure(figsize=(6,4))
plt.plot(df['Month'], df['Sales'], marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(True)
plt.show()
