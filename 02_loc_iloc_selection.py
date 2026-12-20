#DS
#DataFrame
#loc(label based selection)
#iloc(integer position based selection)
#slicing

import pandas as pd

data = {
    "Math": [80, 95, 70, 60, 92],
    "English": [90, 85, 80, 75, 95],
    "Science": [75, 90, 88, 65, 98]
}

df = pd.DataFrame(
    data,
    index=["Sara", "Omar", "Ali", "Mona", "Lina"]
)

print(df)
'''
############loc#############use labels
#sara grades in both math and science
#output seriece of 2 columns 
#with indexies Math and science
print(df.loc["Sara", ["Math", "Science"]])

############iloc################use position
#output sara row(the first row) 
print(df.iloc[0])

#Math grade for sara first student
print(df.iloc[0,0])


############Excercise#########
#all omar grades using loc
print(df.loc["Omar"])

#iloc third student grades
print(df.iloc[2])

#loc Lina science grade 
print(df.loc["Lina","Science"])

#iloc Ali's English grade
print(df.iloc[2,1])
'''
'''
#####################slicing#################
#iloc integer positioning slicing 
#with open interval the last position Excluded
#Sara Omar Ali, Math English 
print(df.iloc[0:3, 0:2])

#loc label slicing
#with closed interval the last label is included
#Sara Omar Ali, Math English
print(df.loc["Sara":"Ali", "Math":"English"])

'''

############Boolean filtering#############

#data frame output with all the data that matchs the filter
#retuns the true rows only 
print(df[df["Math"]>=90])

#Boolean seriece of true and false values with matches the condition 
print(df["Math"]>=90)

print(df[(df["Math"]>=80) & (df["Science"]>85)])

print(df[(df["Math"]>=90) | (df["Science"]>95)])

print(df[(df['Math']>80) | (df['Science']<70)])
