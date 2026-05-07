import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('sales_data_sample.csv', encoding='latin1')  # This dataset needs latin1 encoding

print("=== Columns Available ===")
print(df.columns.tolist())
print()

# Group sales by month (sum all sales per month)
monthly_sales = df.groupby('MONTH_ID')['SALES'].sum().reset_index()

# Rename columns for clarity
monthly_sales.columns = ['Month', 'Sales']

print("=== Monthly Sales ===")
print(monthly_sales)
print()

# Map month numbers to names
month_names = {
    1: 'Jan', 2: 'Feb', 3: 'Mar', 4: 'Apr',
    5: 'May', 6: 'Jun', 7: 'Jul', 8: 'Aug',
    9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dec'
}
monthly_sales['Month'] = monthly_sales['Month'].map(month_names)

# ── Plot the Line Chart ──────────────────────────────
plt.figure(figsize=(12, 6))

plt.plot(monthly_sales['Month'],
         monthly_sales['Sales'],
         marker='o',
         color='steelblue',
         linewidth=2.5,
         markersize=8,
         markerfacecolor='red')

# Labels and Title
plt.xlabel('Month', fontsize=13)
plt.ylabel('Total Sales ($)', fontsize=13)
plt.title('Monthly Sales Trend Over the Year', fontsize=16, fontweight='bold')

# Extra styling
plt.grid(True, linestyle='--', alpha=0.6)
plt.xticks(fontsize=11)
plt.yticks(fontsize=11)
plt.tight_layout()

plt.show()

# ── Summary ─────────────────────────────────────────
print("=== Sales Summary ===")
print(f"Best Month  : {monthly_sales.loc[monthly_sales['Sales'].idxmax(), 'Month']}")
print(f"Highest Sale: ${monthly_sales['Sales'].max():,.2f}")
print(f"Lowest Sale : ${monthly_sales['Sales'].min():,.2f}")
print(f"Total Sales : ${monthly_sales['Sales'].sum():,.2f}")