''' shape n columns
'''
import pandas as pd

data = {
  "name": ['John Doe','Amruta','Jane Smith', 'Bob Johnson', 'Alice Brown'],
  "age": [28, 30, 25, 35, 29],
  "city": ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix'],
  "salary": [70000, 80000, 75000, 90000, 85000] ,
  "performance_score": [85, 90, 88, 92, 87]
}
df = pd.DataFrame(data)
print(df)
print(f'shape:{df.shape}')
print(f'columns: {df.columns}')