---
title: Exam: pandas: tables of data
---

<!-- quiz -->
1. What does `df["score"]` return?
   - [x] A Series
   - [ ] A DataFrame
   - [ ] A list
   > One column name gives a Series; a list of names, `df[["score"]]`, gives a DataFrame.
2. Which selects the first row whatever its label?
   - [ ] `df.loc[0]`
   - [x] `df.iloc[0]`
   - [ ] `df[0]`
   > `iloc` works by position. `loc[0]` looks for the label 0, which only exists with the default index.
3. How do you sort rows by `score`, highest first?
   - [x] `df.sort_values("score", ascending=False)`
   - [ ] `df.sort("score")`
   - [ ] `sorted(df)`
   > `sort_values` sorts by one or more columns; `ascending=False` reverses the order.
4. What does `pd.read_csv` do with each column?
   - [ ] Keeps everything as text
   - [x] Guesses a type such as int, float or text
   - [ ] Drops columns with text
   > It infers a type per column, which is why checking `dtypes` after reading is a good habit.
<!-- /quiz -->

<!-- task -->
## Who passed

The input is a CSV with a header `name,city,score`. Read it with `pd.read_csv(sys.stdin)`. Print the students with a score of at least 70, one per line as `name score`, sorted by score from high to low and, for equal scores, by name. Then print `passed N of M`.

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
ok = df[df["score"] >= 70].sort_values(["score", "name"], ascending=[False, True])
for row in ok.itertuples():
    print(row.name, row.score)
print(f"passed {len(ok)} of {len(df)}")
```

```tests
in:
name,city,score
Ana,Jakarta,82
Budi,Bandung,64
Cici,Medan,91
Dedi,Jakarta,70
out:
Cici 91
Ana 82
Dedi 70
passed 3 of 4
---
in:
name,city,score
zed,A,75
amy,B,75
bob,C,40
out:
amy 75
zed 75
passed 2 of 3
---
in:
name,city,score
x,A,10
out:
passed 0 of 1
```

<!-- explain -->
**Theory.** A condition on a column gives a boolean mask over the rows, and indexing with it keeps the matching rows. `sort_values` with a list of columns and a list for `ascending` sorts by score descending and then by name ascending.

**Practice.** "At least 70" means `>=`. `itertuples` gives one row at a time with the columns as attributes, which is convenient for printing; `len` of a DataFrame is its number of rows.
<!-- /task -->

<!-- task -->
## Biggest order line

The input is a CSV with a header `product,qty,price`. Add a column `total = qty * price`. Print `revenue R` (the sum of all totals), then `largest P T` for the line with the largest total (the first one if equal), then `lines over 20000: N`.

```python starter
import sys
import pandas as pd

sales = pd.read_csv(sys.stdin)
# your code here
```

```python solution
import sys
import pandas as pd

sales = pd.read_csv(sys.stdin)
sales["total"] = sales["qty"] * sales["price"]
print("revenue", sales["total"].sum())
top = sales.loc[sales["total"].idxmax()]
print("largest", top["product"], top["total"])
print("lines over 20000:", (sales["total"] > 20000).sum())
```

```tests
in:
product,qty,price
tea,2,5000
coffee,3,8000
cake,1,18000
out:
revenue 52000
largest coffee 24000
lines over 20000: 1
---
in:
product,qty,price
book,1,50000
pen,10,5000
out:
revenue 100000
largest book 50000
lines over 20000: 2
---
in:
product,qty,price
x,1,1
out:
revenue 1
largest x 1
lines over 20000: 0
```

<!-- explain -->
**Theory.** Column arithmetic works on all rows at once, and assigning to a new name adds the column. `idxmax` returns the label of the largest value, and `loc` fetches that row.

**Practice.** Summing a boolean Series counts the Trues, a short way to count rows that meet a condition. `idxmax` keeps the first row on a tie.
<!-- /task -->
