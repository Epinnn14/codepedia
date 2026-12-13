---
title: pandas: tables of data
level: data
minutes: 35
summary: Series and DataFrames, reading a CSV, choosing columns and rows with loc and iloc, filtering with conditions, sorting, and adding calculated columns.
---

## Series and DataFrame

pandas adds labelled tables to Python. A **Series** is one column of values with a label for each row (the **index**). A **DataFrame** is a table: several Series that share the same index, one per column. Under the hood each column is a NumPy array.

```python run
import pandas as pd

temps = pd.Series([31, 24, 33], index=["Jakarta", "Bandung", "Surabaya"])
print(temps)
print(temps["Bandung"])

cities = pd.DataFrame({
    "city": ["Jakarta", "Bandung", "Surabaya"],
    "temp": [31, 24, 33],
    "rain_mm": [180, 210, 95],
})
print(cities)
print(cities.shape)
```
```output
Jakarta     31
Bandung     24
Surabaya    33
dtype: int64
24
       city  temp  rain_mm
0   Jakarta    31      180
1   Bandung    24      210
2  Surabaya    33       95
(3, 3)
```

## Reading a CSV

Real data usually arrives as a file. `pd.read_csv` reads one into a DataFrame, guessing the type of each column. Here the CSV text is in the program; with a file you would pass its name instead.

```python run
import io
import pandas as pd

csv = """date,product,qty,price
2026-01-03,tea,2,5000
2026-01-03,coffee,1,8000
2026-01-04,tea,3,5000
2026-01-05,cake,1,18000
2026-01-05,coffee,2,8000
"""
sales = pd.read_csv(io.StringIO(csv))
print(sales.head(3))
print(sales.dtypes)
print(len(sales), "rows")
```
```output
         date product  qty  price
0  2026-01-03     tea    2   5000
1  2026-01-03  coffee    1   8000
2  2026-01-04     tea    3   5000
date         str
product      str
qty        int64
price      int64
dtype: object
5 rows
```

`head()` shows the first rows, `dtypes` the type of each column and `describe()` a quick statistical summary. Look at all three before trusting new data.

## Choosing columns and rows

One column name in brackets gives a Series; a list of names gives a smaller DataFrame. For rows, `loc` selects by **label** and `iloc` by **position**.

```python run
import pandas as pd

cities = pd.DataFrame({
    "city": ["Jakarta", "Bandung", "Surabaya", "Medan"],
    "temp": [31, 24, 33, 30],
    "rain_mm": [180, 210, 95, 160],
}).set_index("city")
print(cities["temp"])
print(cities[["temp", "rain_mm"]].iloc[:2])
print(cities.loc["Medan"])
print(cities.loc["Bandung", "rain_mm"])
```
```output
city
Jakarta     31
Bandung     24
Surabaya    33
Medan       30
Name: temp, dtype: int64
         temp  rain_mm
city                  
Jakarta    31      180
Bandung    24      210
temp        30
rain_mm    160
Name: Medan, dtype: int64
210
```

`set_index("city")` makes the city names the row labels, so `loc["Medan"]` can find a row by name.

## Filtering with conditions

Filtering works like NumPy's boolean masks: a condition on a column gives one `True` or `False` per row, and indexing with it keeps the matching rows.

```python run
import pandas as pd

cities = pd.DataFrame({
    "city": ["Jakarta", "Bandung", "Surabaya", "Medan"],
    "temp": [31, 24, 33, 30],
    "rain_mm": [180, 210, 95, 160],
})
print(cities[cities["temp"] >= 30])
print(cities[(cities["temp"] > 25) & (cities["rain_mm"] > 150)]["city"].tolist())
print(cities.query("rain_mm < 200 and temp > 30"))
```
```output
       city  temp  rain_mm
0   Jakarta    31      180
2  Surabaya    33       95
3     Medan    30      160
['Jakarta', 'Medan']
       city  temp  rain_mm
0   Jakarta    31      180
2  Surabaya    33       95
```

`query` lets you write the condition as text, which is easier to read for longer conditions.

## Sorting and new columns

`sort_values` orders rows by one or more columns. Assigning to a new column name adds a column, calculated for every row at once.

```python run
import io
import pandas as pd

sales = pd.read_csv(io.StringIO("""product,qty,price
tea,2,5000
coffee,1,8000
cake,1,18000
coffee,2,8000
"""))
sales["total"] = sales["qty"] * sales["price"]
sales["big"] = sales["total"] >= 15000
print(sales.sort_values("total", ascending=False))
print(sales["total"].sum())
```
```output
  product  qty  price  total    big
2    cake    1  18000  18000   True
3  coffee    2   8000  16000   True
0     tea    2   5000  10000  False
1  coffee    1   8000   8000  False
52000
```

<!-- quiz -->
1. What is the difference between `loc` and `iloc`?
   - [ ] `loc` is faster
   - [x] `loc` selects by label, `iloc` by position
   - [ ] `iloc` only works on columns
   > `loc["Medan"]` finds the row labelled Medan; `iloc[0]` takes the first row whatever its label.
2. What does `df[["a", "b"]]` return?
   - [ ] A Series
   - [x] A DataFrame with columns a and b
   - [ ] The rows named a and b
   > A list of column names gives a DataFrame; a single name gives a Series.
3. How do you keep the rows where both `x > 1` and `y < 5`?
   - [x] `df[(df["x"] > 1) & (df["y"] < 5)]`
   - [ ] `df[df["x"] > 1 and df["y"] < 5]`
   - [ ] `df.loc[1:5]`
   > Like NumPy, conditions combine with `&` and each needs parentheses.
4. What does `df["total"] = df["qty"] * df["price"]` do?
   - [ ] It loops over the rows one by one in Python
   - [x] It adds a column computed for all rows at once
   - [ ] It changes the qty column
   > Column arithmetic is vectorised, and assigning to a new name adds the column.
<!-- /quiz -->
