#DS
#Pandas
#seiries
#dataframe


import pandas as pd
import numpy as np

#series## one dimintinal labeled data structre

#DataFrame## Two-dimintional labeled data  structre



data = {
    "Math": [80, 95, 70, 60, 92],
    "English": [90, 85, 80, 75, 95],
    "Science": [75, 90, 88, 65, 98]
}


df = pd.DataFrame(data)
print(df)

##column labels == dectionary kes (Math,English,Science)
#metadata only for the meaning of each column 
#not counted with column number
##Index 0 1 2 3 4 pandas auto generated
##Index can be changed to be more valuable
df.index = ["Sara", "Omar", "Ali", "Mona", "Lina"]
print(df)

#set_index() for change the indexing to be column
#reset_index() to be back

##added name to be new column
df["Name"] = ["Sara", "Omar", "Ali", "Mona", "Lina"]

print(df)
print(df.columns)
print(df.shape)
print(df.index)

##returnable series
math=df['Math']
print(math)
print(type(math))#series not dataframe

##returanle dataframe
mathDf=df[["Math"]]
print(mathDf)
print(type(mathDf)) #DataFrame

