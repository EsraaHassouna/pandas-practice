#Pandas
#groupby

import pandas as pd

df = pd.DataFrame({
    "name": ["Ahmed", "Sara", "Omar", "Mona", "Ali", "Nour"],
    "age": [25, None, 31, 28, None, 35],
    "salary": [5000, 7000, None, 6500, 4800, 9000],
    "dept": ["IT", "HR", "IT", "HR", "IT", "Sales"]
})



# Highest salary per department, sorted from highest to lowest
print(df.groupby("dept")["salary"].max().sort_values(ascending=False))

# Total salaries per department
print(df.groupby("dept")["salary"].sum())

# Average salary and age per department (double brackets return a DataFrame)
print(df.groupby("dept")[["salary", "age"]].mean())

# Mean, min and max salary per department in one call
print(df.groupby("dept")["salary"].agg(["mean", "min", "max"]))

# Group by two columns: department and age group
df["senior"] = df["age"] > 30
df["salary"] = df["salary"].fillna(df["salary"].median())
print(df.groupby(["dept", "senior"])["salary"].mean())