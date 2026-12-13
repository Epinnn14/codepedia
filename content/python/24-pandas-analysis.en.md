---
title: Cleaning and summarising data
level: data
minutes: 35
summary: Finding and handling missing values, fixing column types, grouping and aggregating, counting categories, and joining two tables.
---

## Missing values

Real data has gaps. pandas marks a missing value as `NaN` (not a number). `isna()` finds them, `dropna()` removes rows that have them, and `fillna()` replaces them. Which one is right depends on the data: a missing price might be filled with the median, a missing customer ID should probably not be guessed at all.

```python run
import io
import pandas as pd

df = pd.read_csv(io.StringIO("""name,age,city
Ana,31,Jakarta
Budi,,Bandung
Cici,25,
Dedi,40,Medan
"""))
print(df.isna().sum())
print(df.dropna())
df["age"] = df["age"].fillna(df["age"].median())
df["city"] = df["city"].fillna("unknown")
print(df)
```
```output
name    0
age     1
city    1
dtype: int64
   name   age     city
0   Ana  31.0  Jakarta
3  Dedi  40.0    Medan
   name   age     city
0   Ana  31.0  Jakarta
1  Budi  31.0  Bandung
2  Cici  25.0  unknown
3  Dedi  40.0    Medan
```

## Fixing types

A column that should be numbers sometimes arrives as text, for example because one cell says `closed` or uses a thousands separator. `pd.to_numeric(..., errors="coerce")` turns anything it cannot read into `NaN`, so you can see and handle the problem cells. Dates are read with `pd.to_datetime`.

```python run
import io
import pandas as pd

df = pd.read_csv(io.StringIO("""day,visitors
2026-03-01,120
2026-03-02,closed
2026-03-03,98
"""))
print(df.dtypes)
df["visitors"] = pd.to_numeric(df["visitors"], errors="coerce")
df["day"] = pd.to_datetime(df["day"])
print(df.dtypes)
print(df["visitors"].mean())
print(df["day"].dt.day_name().tolist())
```
```output
day         str
visitors    str
dtype: object
day         datetime64[us]
visitors           float64
dtype: object
109.0
['Sunday', 'Monday', 'Tuesday']
```

## Grouping and aggregating

`groupby` splits the rows into groups by the values of a column, applies a calculation to each group, and combines the results: the split-apply-combine pattern. `agg` computes several statistics at once.

```python run
import io
import pandas as pd

sales = pd.read_csv(io.StringIO("""region,product,qty,price
north,tea,2,5000
south,coffee,1,8000
north,coffee,3,8000
south,tea,5,5000
north,cake,1,18000
"""))
sales["total"] = sales["qty"] * sales["price"]
print(sales.groupby("region")["total"].sum())
print(sales.groupby("product").agg(units=("qty", "sum"), orders=("qty", "count")))
```
```output
region
north    52000
south    33000
Name: total, dtype: int64
         units  orders
product               
cake         1       1
coffee       4       2
tea          7       2
```

<!-- diagram: groupby -->

## Counting categories

`value_counts` counts how often each value appears in a column, sorted from most to least common. With `normalize=True` you get shares instead of counts.

```python run
import pandas as pd

answers = pd.Series(["yes", "no", "yes", "yes", "maybe", "no", "yes"])
print(answers.value_counts())
print(answers.value_counts(normalize=True).round(2))
```
```output
yes      4
no       2
maybe    1
Name: count, dtype: int64
yes      0.57
no       0.29
maybe    0.14
Name: proportion, dtype: float64
```

## Joining tables

Data often lives in more than one table: orders in one, customers in another. `merge` joins them on a shared column, like a join in SQL. `how="left"` keeps every row of the left table even when there is no match.

```python run
import pandas as pd

orders = pd.DataFrame({"order": [1, 2, 3, 4], "customer": ["c1", "c2", "c1", "c9"], "total": [50, 20, 35, 10]})
customers = pd.DataFrame({"customer": ["c1", "c2"], "name": ["Ana", "Budi"]})
joined = orders.merge(customers, on="customer", how="left")
print(joined)
print(joined.groupby("name")["total"].sum())
```
```output
   order customer  total  name
0      1       c1     50   Ana
1      2       c2     20  Budi
2      3       c1     35   Ana
3      4       c9     10   NaN
name
Ana     85
Budi    20
Name: total, dtype: int64
```

Order `4` has no customer in the second table, so its name is `NaN`, and `groupby` leaves it out. Checking for such gaps after a join is part of the job.

<!-- quiz -->
1. What does `df.isna().sum()` show?
   - [ ] The sum of every column
   - [x] How many values are missing in each column
   - [ ] The rows without missing values
   > `isna()` gives True for every missing cell, and summing counts the Trues per column.
2. Why use `pd.to_numeric(col, errors="coerce")`?
   - [ ] To round the numbers
   - [x] To turn the column into numbers, with unreadable cells becoming NaN
   - [ ] To delete the column
   > Coercing exposes the problem cells as NaN instead of failing on the first one.
3. What does `df.groupby("region")["total"].sum()` return?
   - [ ] The total of all rows
   - [x] One total per region
   - [ ] The rows sorted by region
   > The rows are split by region and each group's totals are added up.
4. In `left.merge(right, on="id", how="left")`, what happens to a left row with no match?
   - [ ] It is dropped
   - [x] It is kept, with NaN in the columns from the right table
   - [ ] It causes an error
   > A left join keeps every row of the left table.
<!-- /quiz -->
