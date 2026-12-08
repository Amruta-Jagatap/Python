import pandas as pd
data ={
    "Name" :['Ram',None,'Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,None,22,30,29,40,25],
    "Salary" :[20000, None, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)
print(df)

# df.fillna("0",inplace=True)
# print(df)

# Fill missing values in each column
df["Name"] = df["Name"].fillna("Unknown")
# df["Age"] = df["Age"].fillna(0)
df["Age"] = df["Age"].fillna(df['Age'].mean(), inplace=True)
df["Salary"] = df["Salary"].fillna(0)

print("\nAfter filling missing values:")
print(df)