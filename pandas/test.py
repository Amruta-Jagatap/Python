import pandas as pd
data ={
    "Name" :['Ram','Shyam','Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,34,22,30,29,40,25],
    "Salary" :[20000, 50000, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)

#display dattaframe
print("Sample Dataframe")
print(df)
print("Names (Single column return series)")
name = df["Name"]
print(name)

#selecting multiple columns
subset = df[["Name","Salary"]]
print('\n Subset with Name and Salary')