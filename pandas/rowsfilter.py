import pandas as pd
data ={
    "Name" :['Ram','Shyam','Ghnashyam','Aditi','Amruta','Ananya','shradha'],
    "Age" : [28,34,22,30,29,40,25],
    "Salary" :[20000, 50000, 3000,4000,50000,60000,700000]
}

df = pd.DataFrame(data)

high_salary =df[df['Salary'] > 50000]
print('Employees with salary > 50000')
print(high_salary)

# filtering rows salary > 50 k and age > 30
filtered = df[(df['Age'] > 30) & (df['Salary'] > 50000)]
print('Employee list whose salary > 50 k and age > 30')
print(filtered)

#Using OR condition
filtered_or = df[(df['Age'] > 30) | (df['Salary'] > 50000)]
print('Employee list whose salary > 50 k or age > 30')
print(filtered_or)