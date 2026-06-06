1. Introduction to Pandas

import pandas as pd
2. Key Data Structures
Series (1D Labeled Array)
import pandas as pd

s = pd.Series([10, 20, 30, 40])
print(s)

DataFrame (2D Table)
import pandas as pd

data = {
    "Name": ["Amit", "Priya", "Rahul"],
    "Age": [20, 21, 22]
}

df = pd.DataFrame(data)
print(df)

3. Creating Data Manually
pd.Series()
s = pd.Series(["Python", "Java", "C++"])
print(s)
pd.DataFrame()
df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Marks": [80, 90, 85]
})

print(df)
4. Data Operations
Selecting Column
print(df["Name"])
iloc() (Index Based)
print(df.iloc[0])


5. Data Cleaning
isnull()
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", None, "C"]
})

print(df.isnull())
dropna()
df = df.dropna()
print(df)
fillna()
df = pd.DataFrame({
    "Name": ["A", None, "C"]
})

df["Name"] = df["Name"].fillna("Unknown")
print(df)
6. Renaming Columns
df = pd.DataFrame({
    "Name": ["A", "B"],
    "Marks": [80, 90]
})

df = df.rename(columns={"Marks": "Score"})
print(df)


7. Filtering Data
df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Marks": [80, 40, 90]
})

print(df[df["Marks"] > 50])


8. Aggregation and Grouping
GroupBy
df = pd.DataFrame({
    "Department": ["IT", "HR", "IT", "HR"],
    "Salary": [50000, 40000, 60000, 45000]
})

print(df.groupby("Department").sum())
sum()
print(df["Salary"].sum())
mean()
print(df["Salary"].mean())
count()
print(df["Salary"].count())
9. Merging and Joining
merge()
df1 = pd.DataFrame({
    "ID": [1, 2],
    "Name": ["A", "B"]
})

df2 = pd.DataFrame({
    "ID": [1, 2],
    "Marks": [80, 90]
})

result = pd.merge(df1, df2, on="ID")
print(result)

concat()
df1 = pd.DataFrame({"A": [1, 2]})
df2 = pd.DataFrame({"A": [3, 4]})

result = pd.concat([df1, df2])

print(result)


10. File I/O
Read CSV
df = pd.read_csv("data.csv")
print(df)
Save CSV
df.to_csv("output.csv", index=False)
Read Excel
df = pd.read_excel("data.xlsx")
print(df)
Save Excel
df.to_excel("output.xlsx", index=False)

11. Time Series
to_datetime()
import pandas as pd

dates = pd.to_datetime([
    "2025-01-01",
    "2025-02-01"
])

print(dates)
resample()
import pandas as pd

df = pd.DataFrame({
    "Sales": [100, 200, 300]
},
index=pd.date_range("2025-01-01",
periods=3,
freq="D"))

print(df.resample("M").sum())

12. Visualization
Basic Plot
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Sales": [100, 200, 300]
})

df.plot()

plt.show()

13. Conditional Selection
AND Condition
df = pd.DataFrame({
    "Age": [20, 25, 30],
    "Marks": [80, 50, 90]
})

print(df[(df["Age"] > 20) & (df["Marks"] > 60)])
OR Condition
print(df[(df["Age"] > 20) | (df["Marks"] > 80)])

Practice Examples

Example 1
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", "B", "C"],
    "Marks": [70, 85, 90]
})

print(df[df["Marks"] > 80])

Example 2
import pandas as pd

s = pd.Series([5, 10, 15, 20])

print(s.mean())
Example 3
import pandas as pd

df = pd.DataFrame({
    "City": ["Pune", "Mumbai", "Pune"],
    "Sales": [100, 200, 300]
})

print(df.groupby("City").sum())

Example 4
import pandas as pd

df = pd.DataFrame({
    "Name": ["A", None, "C"]
})

print(df.fillna("Unknown"))

Example 5
import pandas as pd

df = pd.DataFrame({
    "Age": [18, 25, 30]
})

print(df[df["Age"] >= 21])