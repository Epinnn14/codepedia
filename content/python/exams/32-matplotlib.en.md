---
title: Exam: Charts with matplotlib
---

<!-- quiz -->
1. You want to see whether delivery time depends on distance. Which chart?
   - [x] A scatter plot
   - [ ] A pie chart
   - [ ] A histogram of times
   > One number on each axis and one dot per delivery shows whether the two move together.
2. What does `plt.hist(values, bins=10)` draw?
   - [x] Ten bars, each counting the values in one range
   - [ ] The first ten values
   - [ ] A line through ten points
   > The range of the values is cut into 10 equal bins and each bar is the count in one bin.
3. Which line gives a chart its title in the object style?
   - [x] `ax.set_title("Sales")`
   - [ ] `ax.title = "Sales"`
   - [ ] `plt.figure("Sales")`
   > Axes objects use `set_` methods: `set_title`, `set_xlabel`, `set_ylabel`.
4. Why label the axes of every chart?
   - [x] Without labels the reader has to guess what and which units are shown
   - [ ] matplotlib requires it
   - [ ] It makes the chart faster
   > A chart is for a reader; the labels say what the numbers mean.
<!-- /quiz -->

<!-- task -->
## Histogram counts

The first line holds numbers, the second line the number of bins `k`. Draw a histogram of the numbers with `k` bins, and print the count in each bin, separated by spaces, using `np.histogram` with the same bins. The chart is for you; the tests check the counts.

```python starter
import numpy as np
import matplotlib.pyplot as plt

values = np.array(input().split(), dtype=float)
k = int(input())
# your code here
```

```python solution
import numpy as np
import matplotlib.pyplot as plt

values = np.array(input().split(), dtype=float)
k = int(input())
counts, edges = np.histogram(values, bins=k)
plt.hist(values, bins=k)
plt.title("Histogram")
print(" ".join(map(str, counts)))
```

```tests
in:
1 2 2 3 3 3 4 4 5
4
out:
1 2 3 3
---
in:
10 20 30 40
2
out:
2 2
---
in:
5 5 5 5
3
out:
0 4 0
```

<!-- explain -->
**Theory.** A histogram cuts the range from the smallest to the largest value into equal bins and counts the values in each. `np.histogram` returns those counts and the bin edges; `plt.hist` draws the same thing.

**Practice.** The last bin includes its right edge, so the largest value is counted. When all values are equal NumPy builds a small range around them; just trust `np.histogram` rather than computing bins by hand.
<!-- /task -->

<!-- task -->
## Biggest rise

The input is a CSV with a header `month,value`. Draw a line chart of value per month with a title. Print `biggest rise: MONTH +N`, the month whose value rose most compared with the month before (the first one if equal), or `no rise` if no month rose.

```python starter
import sys
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(sys.stdin)
# your code here
```

```python solution
import sys
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(sys.stdin)
plt.plot(df["month"], df["value"], marker="o")
plt.title("Value per month")
change = df["value"].diff()
if change.max() > 0:
    i = change.idxmax()
    print(f"biggest rise: {df.loc[i, 'month']} +{int(change[i])}")
else:
    print("no rise")
```

```tests
in:
month,value
Jan,120
Feb,135
Mar,160
Apr,150
May,190
out:
biggest rise: May +40
---
in:
month,value
Jan,50
Feb,40
Mar,30
out:
no rise
---
in:
month,value
A,1
B,6
C,11
out:
biggest rise: B +5
```

<!-- explain -->
**Theory.** `diff()` subtracts each value from the one before it; the first row has no previous value and becomes NaN. The largest difference is the biggest rise, and `idxmax` finds its row (skipping NaN).

**Practice.** If no difference is positive there was no rise at all, so check `change.max() > 0` before using `idxmax`. The difference is a float because of the NaN, so convert it with `int` for printing.
<!-- /task -->
