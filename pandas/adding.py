import pandas as pd
data ={
    "Name" :['Ram','Shyam','Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,34,22,30,29,40,25],
    "Salary" :[20000, 50000, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)

# To add new column- df['Column_name'] = Data
print(df)
df['Bonus'] = df['Salary'] * 0.1
print(df)

# using insert[] - df.insert(loc,"Column_name", some_data) - loc-location
df.insert(0, "Employee ID", [12,20,30,40,50,60,70])
print(df)
