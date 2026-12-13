---
title: Exam: Cleaning and summarising data
---

<!-- quiz -->
1. What does `df.dropna()` do by default?
   - [x] Removes every row that has at least one missing value
   - [ ] Fills missing values with 0
   - [ ] Removes empty columns only
   > It drops rows with any NaN. `subset=[...]` limits the check to some columns.
2. A price column was read as text. What does `pd.to_numeric(col, errors="coerce")` do with a cell saying `free`?
   - [ ] Raises an error
   - [x] Turns it into NaN
   - [ ] Turns it into 0
   > Coercing makes unreadable cells NaN, so you can find and handle them on purpose.
3. What does `df["city"].value_counts()` return?
   - [ ] The number of different cities
   - [x] How often each city appears, most common first
   - [ ] The cities in alphabetical order
   > It counts each value and sorts from most to least common. `nunique()` would give the number of different values.
4. Why check for NaN after `merge(..., how="left")`?
   - [x] A left join keeps unmatched rows with NaN in the other columns
   - [ ] Merging always creates NaN
   - [ ] It is not needed
   > Rows without a match get NaN, and later `groupby` silently leaves them out.
<!-- /quiz -->

<!-- task -->
## Fill the missing ages

The input is a CSV with a header `name,age`; some ages are empty. Replace each missing age with the median of the known ages, then print every row as `name age` with the age as a whole number (round the median half to even, as Python's `round` does). Finish with `filled N`, the number of ages you filled in.

```python starter
import sys
import pandas as pd

df = pd.read_csv(sys.stdin)
# your code here
```

```python solution
import sys
import pandas as pd

df = pd.read_csv(sys.stdin)
missing = df["age"].isna().sum()
df["age"] = df["age"].fillna(df["age"].median())
for row in df.itertuples():
    print(row.name, round(row.age))
print("filled", missing)
```

```tests
in:
name,age
Ana,31
Budi,
Cici,25
Dedi,40
out:
Ana 31
Budi 31
Cici 25
Dedi 40
filled 1
---
in:
name,age
x,20
y,30
z,
out:
x 20
y 30
z 25
filled 1
---
in:
name,age
a,5
b,7
out:
a 5
b 7
filled 0
```

<!-- explain -->
**Theory.** `isna()` marks missing cells and summing counts them; do it before filling, or the count is gone. `fillna(median)` replaces only the missing values. The median is a safer fill than the mean when a few ages are extreme.

**Practice.** A column with a missing value is read as floats, so ages print as `31.0` unless you round them. Count first, fill second, print last.
<!-- /task -->

<!-- task -->
## Totals per region

The input is a CSV with a header `region,amount`. Print one line per region as `region total`, sorted by total from high to low (by name if equal). Then print `top share: P%`, the top region's share of the grand total, rounded to a whole percent.

```python starter
import sys
import pandas as pd

df = pd.read_csv(sys.stdin)
# your code here
```

```python solution
import sys
import pandas as pd

df = pd.read_csv(sys.stdin)
totals = df.groupby("region")["amount"].sum().reset_index()
totals = totals.sort_values(["amount", "region"], ascending=[False, True])
for row in totals.itertuples():
    print(row.region, row.amount)
share = totals["amount"].iloc[0] / totals["amount"].sum() * 100
print(f"top share: {share:.0f}%")
```

```tests
in:
region,amount
north,10
south,8
north,24
south,25
north,18
out:
north 52
south 33
top share: 61%
---
in:
region,amount
b,5
a,5
out:
a 5
b 5
top share: 50%
---
in:
region,amount
west,100
out:
west 100
top share: 100%
```

<!-- explain -->
**Theory.** `groupby("region")["amount"].sum()` splits the rows by region and adds up each group. `reset_index()` turns the result back into a table with a `region` column, which makes sorting by two columns easy.

**Practice.** Sort by total descending and then by name ascending to make ties predictable. After sorting, the top region is the first row, `iloc[0]`.
<!-- /task -->
