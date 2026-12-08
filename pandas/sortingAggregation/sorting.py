import pandas as pd
data ={
    "Name" :['Ram',None,'Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,None,22,22,29,40,25],
    "Salary" :[20000, None, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)
print(df)
#Sort single column
# df.sort_values(by='Age', ascending=False, inplace=True)
#Sort multiple columns
df.sort_values(by=['Age','Salary'], ascending=[False, True], inplace=True)
print(df)