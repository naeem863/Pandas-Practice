import pandas as pd
import numpy as np

data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', None],
    'Age': [25, np.nan, 30, None, 28],
    'Salary': [50000, 60000, None, 45000, None]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df, "\n")

# Q1. Drop all rows that contain any missing value
q1 = df.dropna()
print("Q1 - Drop rows with any NaN:\n", q1, "\n")

# Q2. Drop only the rows where all values are missing
q2 = df.dropna(how='all')
print("Q2 - Drop rows where all values are NaN:\n", q2, "\n")

# Q3. Drop all columns that have at least one missing value
q3 = df.dropna(axis=1)
print("Q3 - Drop columns with any NaN:\n", q3, "\n")

# Q4. Keep only rows with at least 2 non-NaN values
q4 = df.dropna(thresh=2)
print("Q4 - Keep rows with at least 2 non-NaN:\n", q4, "\n")

# Q5. Fill all NaN values with 0
q5 = df.fillna(0)
print("Q5 - Fill NaN with 0:\n", q5, "\n")

# Q6. Fill missing values with column’s mean (Age column example)
q6 = df.copy()
q6['Age'] = q6['Age'].fillna(q6['Age'].mean())
print("Q6 - Fill NaN in Age with mean:\n", q6, "\n")

# Q7. Forward fill
q7 = df.fillna(method='ffill')
print("Q7 - Forward fill:\n", q7, "\n")

# Q8. Backward fill
q8 = df.fillna(method='bfill')
print("Q8 - Backward fill:\n", q8, "\n")

# Q9. Fill NaN values in different columns with different values
q9 = df.fillna({'Age': 25, 'Salary': 50000})
print("Q9 - Fill NaN using dict:\n", q9, "\n")

# Q10. Interpolation to fill NaN
q10 = df.interpolate()
print("Q10 - Interpolated values:\n", q10, "\n")