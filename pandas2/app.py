import pandas as pd

# df = pd.read_csv("Indian_Employee_Data.csv", encoding="latin1")
# df = pd.read_excel("Project-Management-Sample-Data.xlsx")
df = pd.read_json("simple-user.json", orient="records")
print(df)