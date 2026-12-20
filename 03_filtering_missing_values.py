#DS
#pandas
#Revesion (Add, filtering, missing values)


import pandas as pd
import numpy as np

df = pd.DataFrame({
    "name": ["Ali", "Sara", "Omar", "Mona", "Hany", "Nour", "Youssef", "Laila"],
    "age": [22, 25, np.nan, 31, 28, 24, 35, np.nan],
    "city": ["Cairo", "Giza", "Cairo", "Alex", "Giza", "Cairo", "Alex", "Cairo"],
    "salary": [8000, 12000, 9500, np.nan, 15000, 7000, 20000, 11000],
    "department": ["IT", "HR", "IT", "Sales", "IT", "HR", "Sales", "IT"],
})
# 1 -
#filtering get all names of cairo employees
df.loc[df["city"]=="Cairo","name"]

# 2 -
#filtering all the employees with salary more that 10000
df.loc[df["salary"] > 10000]

# 3 -
#filtring IT with salary larger than 9000
df.loc[(df["department"]=="IT") & (df["salary"]>9000)]

# 4 -
#filtering all in Giza and Alex
df.loc[(df["city"]=="Alex")|(df["city"]=="Giza"),"name"]

##OR
# 5 -
# same 4 with isin
df.loc[df["city"].isin(["Giza","Alex"]),["name"]]

# 6 -
#name and salary with age >25
df.loc[df["age"]>25,["name","salary"]]

# 7 - 
#name start with A or start with M
df.loc[df["name"].str.startswith(("A","M"))]


######Missing Values########33

# 8 -
#isna().sum()
df[["name","age","city","salary","department"]].isna().sum()

# 9 -
#rows with missing age
df["age"].isna() ## return mask true or false
df[df["age"].isna()]

# 10 -
#fill not avaliable
df["age"]=df["age"].fillna(df["age"].mean())
df["salary"]=df["salary"].fillna(df["salary"].median())


print(df.isna().sum())
df_clean = df.copy()
print(df_clean)
