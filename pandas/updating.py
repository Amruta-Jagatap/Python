import pandas as pd
data ={
    "Name" :['Ram','Shyam','Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,34,22,30,29,40,25],
    "Salary" :[20000, 50000, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)
print(df)

# .loc[]
#df.loc[row_index, "Column_Name"] = new-value
df.loc[0, 'Salary'] = 55000
print(df)

#updte salary
df['Salary'] = df['Salary']*1.05
print(df)