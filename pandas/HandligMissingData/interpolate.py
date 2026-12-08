import pandas as pd
data ={
    "Name" :['Ram','radha','Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,None,22,30,29,40,25],
    "Salary" :[20000, None, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)
print(df)
# linear, polynomial, time

# df.interpolate(method ="linear", axis =0 , inplace = True)
df[df.select_dtypes(include="number").columns] = df.select_dtypes(include="number").interpolate(
    method="linear",
    axis=0
)
print(df)