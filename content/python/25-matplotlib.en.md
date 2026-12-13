---
title: Charts with matplotlib
level: data
minutes: 30
summary: Line, bar, scatter and histogram charts, titles and labels, several charts in one figure, and choosing the right chart for the question.
---

## Your first chart

matplotlib draws charts. The usual way in is `pyplot`, imported as `plt`. You add things to a figure (a line, labels, a title) and the figure is shown below the output when the program ends. Here every example also prints the numbers it plots, so you can compare.

```python run
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
visitors = [120, 135, 160, 150, 190]
plt.plot(months, visitors, marker="o")
plt.title("Visitors per month")
plt.xlabel("month")
plt.ylabel("visitors")
print(max(visitors), "in", months[visitors.index(max(visitors))])
```
```output
190 in May
```

Always label the axes and give a title: a chart without them makes the reader guess.

## Bar charts and scatter plots

A **bar chart** compares amounts between categories. A **scatter plot** shows the relationship between two numbers, one dot per example.

```python run
import matplotlib.pyplot as plt
import numpy as np

products = ["tea", "coffee", "cake"]
sold = [42, 35, 12]
plt.figure()
plt.bar(products, sold, color="#3572a5")
plt.title("Units sold")

rng = np.random.default_rng(1)
hours = rng.uniform(0, 10, 40)
score = 50 + 4 * hours + rng.normal(0, 5, 40)
plt.figure()
plt.scatter(hours, score)
plt.title("Study hours and test score")
plt.xlabel("hours")
plt.ylabel("score")
print(round(np.corrcoef(hours, score)[0, 1], 2))
```
```output
0.95
```

`plt.figure()` starts a new figure, so this program draws two separate charts. The printed number is the correlation between hours and score: close to 1 means the dots lie close to a rising line.

## Histograms

A **histogram** shows how values are spread: it cuts the range into bins and counts how many values fall in each. It is the first chart to draw for any new numeric column.

```python run
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(7)
heights = rng.normal(165, 7, 500)
plt.hist(heights, bins=20, color="#ce422b", edgecolor="white")
plt.title("Heights of 500 people")
plt.xlabel("cm")
counts, edges = np.histogram(heights, bins=5)
print(counts)
```
```output
[  7  99 231 133  30]
```

## Several charts in one figure

`plt.subplots(rows, cols)` makes a figure with a grid of charts (called axes). You then draw on each one with methods such as `ax.plot` and `ax.set_title`. This object style is also what you use for anything beyond a quick chart.

```python run
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2 * np.pi, 100)
fig, (left, right) = plt.subplots(1, 2, figsize=(8, 3))
left.plot(x, np.sin(x))
left.set_title("sin")
right.plot(x, np.cos(x), color="orange")
right.set_title("cos")
fig.tight_layout()
print(len(fig.axes), "charts")
```
```output
2 charts
```

## Which chart for which question

- How does something change over time? A **line** chart.
- How do categories compare? A **bar** chart, sorted if the order does not matter.
- Are two numbers related? A **scatter** plot.
- How are the values spread, and are there odd ones? A **histogram**.

Charts are not decoration. In data and machine learning work they are how you find broken data, check that a model learns, and explain a result.

<!-- quiz -->
1. Which chart shows how one numeric column is spread out?
   - [ ] A line chart
   - [x] A histogram
   - [ ] A bar chart of the categories
   > A histogram counts how many values fall into each range of values.
2. What does `plt.figure()` do?
   - [x] Starts a new, separate figure
   - [ ] Shows the chart immediately
   - [ ] Deletes the previous chart
   > Everything drawn afterwards goes into the new figure.
3. Which chart fits "is spending related to income?"
   - [ ] A pie chart
   - [x] A scatter plot
   - [ ] A histogram of spending
   > A scatter plot puts one number on each axis, one dot per person, so a relationship shows as a pattern.
4. What does `fig, axes = plt.subplots(2, 2)` give you?
   - [ ] Two figures
   - [x] One figure with a 2 by 2 grid of charts
   - [ ] Four separate programs
   > `axes` holds the four charts; draw on each with `axes[row, col].plot(...)`.
<!-- /quiz -->
