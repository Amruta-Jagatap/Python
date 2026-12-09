#head and tail method provides a way to view the first few and last few rows of a DataFrame, respectively.
# head(n) returns the first n rows of the DataFrame, 
# while tail(n) returns the last n rows. By default,
#  both methods return 5 rows if no argument is provided.

import pandas as pd
df= pd.read_json("simple-user.json", orient="records")

print("First 3 rows of the DataFrame:")
print(df.head(3))

print("\nLast 2 rows of the DataFrame:")
print(df.tail(2))