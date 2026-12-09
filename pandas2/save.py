import pandas as pd

data = {
  "name": ['John Doe','Amruta','Jane Smith'],
  "age": [28, 30, 25],
  "city": ['New York', 'Los Angeles', 'Chicago']
}

df = pd.DataFrame(data)
print(df)

#save data frame in csv
# df.to_csv("output.csv", index=False)
# df.to_excel("output.xlsx", index=False)
df.to_json("output.json", orient="records")
