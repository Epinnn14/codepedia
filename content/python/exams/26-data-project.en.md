---
title: Exam: From data to an answer
---

<!-- quiz -->
1. What comes first in an analysis?
   - [x] A question the data should answer
   - [ ] A machine learning model
   - [ ] A chart
   > The question decides what to load, how to clean it and what to summarise.
2. When is filling a missing value reasonable?
   - [x] When the true value is known from elsewhere, such as a fixed price
   - [ ] Always, with 0
   - [ ] Never
   > Filling is fine when you know the value; guessing the very thing you measure distorts the answer.
3. One week of data shows Saturday as the busiest day. What is the honest conclusion?
   - [x] Saturday looks busiest; check again with more weeks
   - [ ] Saturday is always the busiest
   - [ ] The data is useless
   > A short period can make chance look like a pattern; say what the data shows and what it cannot.
4. What does ml-atlas, the next step after this track, add?
   - [x] Letting the computer learn patterns from data: machine learning, deep learning and AI
   - [ ] More Python syntax
   - [ ] Web design
   > It builds on NumPy and the data habits from this track and teaches models that learn from data.
<!-- /quiz -->

<!-- task -->
## Clean, then total

The input is a CSV with a header `product,qty`. Some quantities are not numbers. Turn `qty` into numbers with `pd.to_numeric(..., errors="coerce")`, drop the rows that could not be read, and print `rows kept N of M`. Then print the total quantity per product, one line per product as `product total`, in alphabetical order, with whole numbers.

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
total_rows = len(df)
df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
df = df.dropna(subset=["qty"])
print(f"rows kept {len(df)} of {total_rows}")
for product, qty in df.groupby("product")["qty"].sum().items():
    print(product, int(qty))
```

```tests
in:
product,qty
coffee,12
tea,7
coffee,five
cake,4
tea,11
out:
rows kept 4 of 5
cake 4
coffee 12
tea 18
---
in:
product,qty
x,?
y,2
out:
rows kept 1 of 2
y 2
---
in:
product,qty
b,1
a,2
b,3
out:
rows kept 3 of 3
a 2
b 4
```

<!-- explain -->
**Theory.** Coercing turns unreadable text into NaN, and `dropna(subset=["qty"])` removes exactly those rows. `groupby` sorts its groups by key, so the products come out in alphabetical order without an extra sort.

**Practice.** Count the rows before dropping, or the "of M" part is lost. After coercing, the column is float, so print the totals with `int`.
<!-- /task -->

<!-- task -->
## Busiest weekday

The input is a CSV with a header `date,amount` (dates like 2026-05-09). Print `busiest: DAY TOTAL`, the weekday name with the largest total amount (the first in alphabetical order if equal), and `days seen: N`, the number of different weekdays in the data.

```python starter
import sys
import pandas as pd

df = pd.read_csv(sys.stdin, parse_dates=["date"])
# your code here
```

```python solution
import sys
import pandas as pd

df = pd.read_csv(sys.stdin, parse_dates=["date"])
df["weekday"] = df["date"].dt.day_name()
by_day = df.groupby("weekday")["amount"].sum()
best = by_day.idxmax()
print("busiest:", best, by_day[best])
print("days seen:", by_day.size)
```

```tests
in:
date,amount
2026-05-08,215
2026-05-09,362
2026-05-10,176
2026-05-16,100
out:
busiest: Saturday 462
days seen: 3
---
in:
date,amount
2026-01-05,10
2026-01-06,10
out:
busiest: Monday 10
days seen: 2
---
in:
date,amount
2026-03-01,5
out:
busiest: Sunday 5
days seen: 1
```

<!-- explain -->
**Theory.** `parse_dates` reads the column as dates, and `.dt.day_name()` gives the weekday of each. Grouping by that name and summing gives one total per weekday; `idxmax` names the largest.

**Practice.** Groups come out sorted by name, and `idxmax` keeps the first maximum, so a tie goes to the alphabetically first day, as asked. `by_day.size` is the number of groups.
<!-- /task -->
