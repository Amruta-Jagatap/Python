 # describe method in pandas is used to generate descriptive statistics of a DataFrame or Series. 
# It provides a summary of the central tendency,
#  dispersion, and shape of the dataset's distribution, excluding NaN values.
#   The output includes measures such as count, mean, standard deviation, minimum, maximum,
#    and various percentiles (25th, 50th, and 75th). 
#   This method is particularly useful for quickly understanding the characteristics of numerical data 
#   and identifying potential outliers or anomalies.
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

print("\nDescriptive Statistics:")
print(df.describe()) 

#single column returns series
name = df['name']
print(name)

#selecting mutiple columns returns dataframe
subset = df[["name","salary"]]
print('subset dataframe')
print(subset)