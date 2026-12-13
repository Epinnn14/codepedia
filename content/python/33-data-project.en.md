---
title: From data to an answer
level: data
minutes: 35
summary: A complete small analysis of a coffee shop's sales, from a question to an answer: load, inspect, clean, summarise, chart, conclude. Then what comes next.
---

## Start with a question

An analysis starts with a question, not with the data. Here a small coffee shop wants to know: **which product brings in the most money, and on which day of the week should it have extra staff?** Every step below serves that question.

## Load and inspect

First look before doing anything else: how many rows, which columns, which types, and what is missing.

```python run
import io
import pandas as pd

csv = """date,product,qty,price
2026-05-04,coffee,12,8000
2026-05-04,tea,7,5000
2026-05-05,coffee,9,8000
2026-05-05,cake,4,
2026-05-06,coffee,15,8000
2026-05-06,tea,five,5000
2026-05-07,cake,6,18000
2026-05-08,coffee,20,8000
2026-05-08,tea,11,5000
2026-05-09,coffee,25,8000
2026-05-09,cake,9,18000
2026-05-10,coffee,22,8000
"""
sales = pd.read_csv(io.StringIO(csv))
print(sales.shape)
print(sales.dtypes)
print(sales.isna().sum())
```
```output
(12, 4)
date           str
product        str
qty            str
price      float64
dtype: object
date       0
product    0
qty        0
price      1
dtype: int64
```

Two problems show up: `qty` is text because one cell says `five` instead of `5`, and one cake has no price.

## Clean

Each fix is a decision, so write down why. A quantity we cannot read is dropped, because guessing sales would distort the answer. A missing price can be filled from the product's known price, because prices are fixed in this shop.

```python run
import io
import pandas as pd

csv = """date,product,qty,price
2026-05-04,coffee,12,8000
2026-05-04,tea,7,5000
2026-05-05,coffee,9,8000
2026-05-05,cake,4,
2026-05-06,coffee,15,8000
2026-05-06,tea,five,5000
2026-05-07,cake,6,18000
2026-05-08,coffee,20,8000
2026-05-08,tea,11,5000
2026-05-09,coffee,25,8000
2026-05-09,cake,9,18000
2026-05-10,coffee,22,8000
"""
sales = pd.read_csv(io.StringIO(csv))
sales["qty"] = pd.to_numeric(sales["qty"], errors="coerce")
sales = sales.dropna(subset=["qty"])
known = sales.groupby("product")["price"].max()
sales["price"] = sales["price"].fillna(sales["product"].map(known))
sales["date"] = pd.to_datetime(sales["date"])
sales["total"] = sales["qty"] * sales["price"]
print(len(sales), "rows left")
print(sales.isna().sum().sum(), "missing values")
```
```output
11 rows left
0 missing values
```

## Summarise and chart

Now the question can be answered: revenue per product, and revenue per day of the week.

```python run
import io
import pandas as pd
import matplotlib.pyplot as plt

csv = """date,product,qty,price
2026-05-04,coffee,12,8000
2026-05-04,tea,7,5000
2026-05-05,coffee,9,8000
2026-05-05,cake,4,18000
2026-05-07,cake,6,18000
2026-05-08,coffee,20,8000
2026-05-08,tea,11,5000
2026-05-09,coffee,25,8000
2026-05-09,cake,9,18000
2026-05-10,coffee,22,8000
"""
sales = pd.read_csv(io.StringIO(csv), parse_dates=["date"])
sales["total"] = sales["qty"] * sales["price"]
by_product = sales.groupby("product")["total"].sum().sort_values(ascending=False)
print(by_product)
sales["weekday"] = sales["date"].dt.day_name()
by_day = sales.groupby("weekday")["total"].sum().sort_values(ascending=False)
print(by_day.head(3))

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3))
a.bar(by_product.index, by_product.values)
a.set_title("Revenue per product")
b.bar(by_day.index, by_day.values, color="#ce422b")
b.set_title("Revenue per weekday")
b.tick_params(axis="x", rotation=45)
fig.tight_layout()
```
```output
product
coffee    704000
cake      342000
tea        90000
Name: total, dtype: int64
weekday
Saturday    362000
Friday      215000
Sunday      176000
Name: total, dtype: int64
```

## Conclude, honestly

The answer: coffee brings in the most money, and Saturday is clearly the busiest day, ahead of Friday and Sunday. Just as important is what the data cannot say: it covers one week, so a single busy day could be chance. A careful conclusion says both: "coffee leads clearly; Saturday looks busiest, check again after a month of data".

This loop (question, inspect, clean, summarise, chart, conclude) is the daily work of data analysis, and the first half of every machine learning project.

## Where to go next

You now know the Python that data science and machine learning are written in. The next step is to let the computer **learn** from data: predicting, classifying, finding patterns, and the neural networks behind modern AI. That is a subject of its own, so it lives on its own site, **ml-atlas**, linked below this chapter. It starts from the NumPy you just learnt.

<!-- quiz -->
1. What should an analysis start with?
   - [ ] Loading as much data as possible
   - [x] A clear question
   - [ ] A chart
   > The question decides which data, which cleaning and which summary you need.
2. A quantity cell says `five`. Why drop that row instead of filling in the average?
   - [ ] Averages are always wrong
   - [x] Inventing sales would distort an answer about sales
   - [ ] pandas cannot fill text
   > Filling is fine when you know the true value (like a fixed price); guessing the very thing you measure is not.
3. Why does the conclusion mention that the data covers one week?
   - [ ] To make the report longer
   - [x] A short period can make a pattern look stronger than it is
   - [ ] Because pandas requires it
   > Saying what the data cannot show is part of an honest answer.
4. Which step in this chapter is the first half of every machine learning project too?
   - [x] Inspecting and cleaning the data
   - [ ] Choosing chart colours
   - [ ] Printing the result
   > Models learn from whatever data they get, so broken data gives a broken model.
<!-- /quiz -->
