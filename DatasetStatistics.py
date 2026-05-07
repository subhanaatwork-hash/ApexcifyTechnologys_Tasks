import pandas as pd
import seaborn as sns

# Load built-in Titanic dataset
df = sns.load_dataset('titanic')

print("=== Dataset Shape ===")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}\n")

print("=== First 5 Rows ===")
print(df.head())
print()

# Full Descriptive Statistics
print("=== Descriptive Statistics (describe()) ===")
print(df.describe())
print()

# Manual Stats on Key Numeric Columns
numeric_cols = ['age', 'fare', 'pclass']

print("=== Manual Statistics ===")
for col in numeric_cols:
    print(f"\n── {col.upper()} ──")
    print(f"  Mean    : {df[col].mean():.2f}")
    print(f"  Median  : {df[col].median():.2f}")
    print(f"  Min     : {df[col].min():.2f}")
    print(f"  Max     : {df[col].max():.2f}")
    print(f"  Std Dev : {df[col].std():.2f}")

# BONUS: Missing Values
print("\n=== Missing Values (isnull().sum()) ===")
missing = df.isnull().sum()
missing_percent = (df.isnull().sum() / len(df)) * 100

missing_df = pd.DataFrame({
    'Missing Count'  : missing,
    'Missing Percent': missing_percent.round(2)
})

# Only show columns that actually have missing values
print(missing_df[missing_df['Missing Count'] > 0])