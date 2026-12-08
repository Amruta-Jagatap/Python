import pandas as pd
data ={
    "Name" :['Ram',None,'Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,None,22,30,29,40,25],
    "Salary" :[20000, None, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)
print(df)

df.dropna(axis=0, inplace = True)
print(df)
# axis 0 means rows 1 means column