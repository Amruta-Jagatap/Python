# info() in pandas is a method that provides a concise summary of a DataFrame. It displays information about the DataFrame's structure, including the number of non-null entries, data types of each column, memory usage, and more. This method is particularly useful for quickly understanding the composition of your data and identifying any potential issues such as missing values or incorrect data types.
import pandas as pd

df = pd.read_json("simple-user.json", orient="records")
print("\nDataFrame Information:")
print(df.info())