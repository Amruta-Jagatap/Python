import pandas as pd

dfRegion = pd.DataFrame({
    'CustomerID' : [1,2],
    'Name' : ['Gopal', 'Raju']
})

dfRegion2 = pd.DataFrame({
    'CustomerID' : [3, 4],
    'Name' : ['Nisha', 'Rohan']
})

df_concat = pd.concat([dfRegion, dfRegion2], axis= 1,  ignore_index=True)
print(df_concat)