import pandas as pd

# Loading the CSV file
df = pd.read_csv('scores.csv')

print("=== Original Data ===")
print(df)
print()

# Calculating Average scores of each student
df['Average'] = df[['Maths', 'Physics', 'Chemistry']].mean(axis=1)

print("=== Data with Averages ===")
print(df.to_string(index=False))
print()

# Finding the student with the highest average
top_student = df.loc[df['Average'].idxmax()]

print("=== Student with Highest Average ===")
print(f"Name      : {top_student['Name']}")
print(f"Maths     : {top_student['Maths']}")
print(f"Physics   : {top_student['Physics']}")
print(f"Chemistry : {top_student['Chemistry']}")
print(f"Average   : {top_student['Average']:.2f}")

print()
print("=== Class Summary ===")
print(f"Highest Average : {df['Average'].max():.2f}")
print(f"Lowest Average  : {df['Average'].min():.2f}")
print(f"Class Average   : {df['Average'].mean():.2f}")