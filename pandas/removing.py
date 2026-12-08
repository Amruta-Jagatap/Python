import pandas as pd
data ={
    "Name" :['Ram','Shyam','Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,34,22,30,29,40,25],
    "Salary" :[20000, 50000, 3000,4000,50000,60000,700000],
    "score" :[20000, 50000, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)
print(df)

#drop column df.drop(columns =["column_name"], implace = True)
df.drop(columns=['score','Age'], inplace=True)
print(df)