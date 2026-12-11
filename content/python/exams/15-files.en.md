---
title: Exam: Files and data formats
---

<!-- quiz -->
1. What does opening an existing file with mode `"a"` do?
   - [ ] Empties it
   - [x] Adds new text at the end
   - [ ] Raises an error
   > `"a"` appends; `"w"` would empty the file first.
2. Why pass `encoding="utf-8"` to `open`?
   - [ ] It makes files smaller
   - [x] The default encoding differs between computers
   - [ ] It is required for binary files
   > Without it, the same program can read accented text differently on Windows and Linux.
3. What type does `json.loads("[1, 2]")` return?
   - [ ] `tuple`
   - [x] `list`
   - [ ] `str`
   > JSON arrays become lists, objects become dicts, `null` becomes `None`.
4. Why use the `csv` module instead of `line.split(",")`?
   - [x] Values may contain commas inside quotes
   - [ ] `split` is slower
   - [ ] CSV files are binary
   > `"Rice, 5 kg",72000` has two fields; `split(",")` would give three.
<!-- /quiz -->

<!-- task -->
## Save and reload

Read lines until the input ends and write them, unchanged, to a file named `notes.txt` (UTF-8). Then open the file again and print how many lines it has, how many of them are non-empty, and the longest line (the first one on ties).

```python starter
import sys

text = sys.stdin.read()
# your code here
```

```python solution
import sys

text = sys.stdin.read()
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write(text)

with open("notes.txt", encoding="utf-8") as f:
    lines = f.read().splitlines()

print(len(lines))
print(sum(1 for line in lines if line.strip()))
print(max(lines, key=len) if lines else "")
```

```tests
in:
first

the longest line
end
out:
4
3
the longest line
---
in:
only
out:
1
1
only
---
in:
ab

cd
out:
3
2
ab
---
in:
Café crème
out:
1
1
Café crème
```

<!-- explain -->
**Theory.** `with open(...)` closes the file when the block ends, which flushes the written text to disk before you read it back. Mode `"w"` creates or empties the file; reading with `splitlines()` gives the lines without their `\n`.

**Practice.** Write and read with the same `encoding="utf-8"`, or "Café" can come back garbled. `max(lines, key=len)` returns the first longest line, and guarding the empty case avoids `ValueError` on empty input.
<!-- /task -->

<!-- task -->
## CSV to JSON

The input is a CSV table with a header row `name,city,score`. Values may be quoted and contain commas. Print one JSON array with an object per row, with `score` as a number, using `json.dumps` with default settings.

```text
input:  name,city,score              output: [{"name": "Ana", "city": "Bandung", "score": 90}]
        Ana,Bandung,90
```

```python starter
import csv
import json
import sys

rows = list(csv.DictReader(sys.stdin))
# your code here
```

```python solution
import csv
import json
import sys

rows = list(csv.DictReader(sys.stdin))
for row in rows:
    row["score"] = int(row["score"])
print(json.dumps(rows))
```

```tests
in:
name,city,score
Ana,Bandung,90
out:
[{"name": "Ana", "city": "Bandung", "score": 90}]
---
in:
name,city,score
"Lee, Jr.",Medan,75
Budi,"Jakarta, Pusat",80
out:
[{"name": "Lee, Jr.", "city": "Medan", "score": 75}, {"name": "Budi", "city": "Jakarta, Pusat", "score": 80}]
---
in:
name,city,score
out:
[]
```

<!-- explain -->
**Theory.** `csv.DictReader` reads the header and turns each row into a dictionary, handling quotes and commas inside values. `json.dumps` turns lists and dicts into JSON text; numbers stay numbers only if they are numbers in Python.

**Practice.** CSV gives every value as a string, so convert `score` with `int()` before dumping, or the JSON shows `"90"` in quotes. Both modules accept any file-like object, including `sys.stdin`.
<!-- /task -->
