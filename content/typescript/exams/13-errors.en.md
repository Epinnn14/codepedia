---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. Why must you narrow `e` in `catch (e)` before reading `e.message`?
   - [x] `e` is `unknown`, because anything can be thrown
   - [ ] `message` is private
   - [ ] Errors have no message
   > Use `e instanceof Error`.
2. What does `new Error("x", { cause: e })` keep?
   - [x] The original error, as `cause`
   - [ ] Nothing extra
   - [ ] A stack of all errors ever thrown
   > It helps when wrapping low-level errors.
3. When is returning a result union better than throwing?
   - [x] For expected failures the caller should handle
   - [ ] For programming bugs
   - [ ] Never
   > The failure becomes part of the type.
<!-- /quiz -->

<!-- task -->
## Parse a date

Write `parseDate(text): Result<{ y: number; m: number; d: number }>` for `YYYY-MM-DD` text. Errors: `bad format` if it does not match, `bad month` if the month is not 1 to 12, `bad day` if the day is not valid for that month (use 29 days for February in leap years). Print `ok y/m/d` (no zero padding) or `error: <msg>` per line.

```typescript starter
type Result<T> = { ok: true; value: T } | { ok: false; error: string };
type Ymd = { y: number; m: number; d: number };

function parseDate(text: string): Result<Ymd> {
  // your code here
  return { ok: false, error: "bad format" };
}

let line: string | null;
while ((line = prompt()) !== null) {
  const r = parseDate(line);
  console.log(r.ok ? `ok ${r.value.y}/${r.value.m}/${r.value.d}` : `error: ${r.error}`);
}
```

```typescript solution
type Result<T> = { ok: true; value: T } | { ok: false; error: string };
type Ymd = { y: number; m: number; d: number };

function parseDate(text: string): Result<Ymd> {
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(text);
  if (!match) return { ok: false, error: "bad format" };
  const [y, m, d] = match.slice(1).map(Number);
  if (m < 1 || m > 12) return { ok: false, error: "bad month" };
  const leap = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
  const days = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
  if (d < 1 || d > days) return { ok: false, error: "bad day" };
  return { ok: true, value: { y, m, d } };
}

let line: string | null;
while ((line = prompt()) !== null) {
  const r = parseDate(line);
  console.log(r.ok ? `ok ${r.value.y}/${r.value.m}/${r.value.d}` : `error: ${r.error}`);
}
```

```tests
in:
2026-08-17
out:
ok 2026/8/17
---
in:
2024-02-29
2026-02-29
2026-13-01
out:
ok 2024/2/29
error: bad day
error: bad month
---
in:
17/08/2026
1900-02-29
2000-02-29
out:
error: bad format
error: bad day
ok 2000/2/29
```

<!-- explain -->
**Theory.** A discriminated `Result` makes failure an ordinary value: the caller checks `r.ok`, and inside each branch the checker allows only `value` or only `error`.

**Practice.** Validate in order (shape, month, day) and return at the first problem. Leap years: divisible by 4, except centuries, unless divisible by 400; so 1900 is not leap and 2000 is.
<!-- /task -->

<!-- task -->
## Custom errors

Define `class StockError extends Error` with a readonly `item`. `take(stock, item, n)` throws `StockError` with message `only <k> left` when there are fewer than `n`, and a plain `Error("unknown item")` when the item is missing. The first line is the stock as `item=qty` pairs; each later line is `item n`. Print `took n item`, `stock error (item): message` or `other error: message`.

```typescript starter
class StockError extends Error {
  readonly item: string = "";
}

function take(stock: Map<string, number>, item: string, n: number): void {
  // your code here
}

const stock = new Map<string, number>();
for (const pair of (prompt() ?? "").split(" ")) {
  const [item, qty] = pair.split("=");
  stock.set(item, Number(qty));
}
let line: string | null;
while ((line = prompt()) !== null) {
  const [item, n] = line.split(" ");
  try {
    take(stock, item, Number(n));
    console.log(`took ${n} ${item}`);
  } catch (e) {
    if (e instanceof StockError) console.log(`stock error (${e.item}): ${e.message}`);
    else if (e instanceof Error) console.log(`other error: ${e.message}`);
    else throw e;
  }
}
```

```typescript solution
class StockError extends Error {
  override name = "StockError";
  constructor(readonly item: string, message: string) {
    super(message);
  }
}

function take(stock: Map<string, number>, item: string, n: number): void {
  const have = stock.get(item);
  if (have === undefined) throw new Error("unknown item");
  if (have < n) throw new StockError(item, `only ${have} left`);
  stock.set(item, have - n);
}

const stock = new Map<string, number>();
for (const pair of (prompt() ?? "").split(" ")) {
  const [item, qty] = pair.split("=");
  stock.set(item, Number(qty));
}
let line: string | null;
while ((line = prompt()) !== null) {
  const [item, n] = line.split(" ");
  try {
    take(stock, item, Number(n));
    console.log(`took ${n} ${item}`);
  } catch (e) {
    if (e instanceof StockError) console.log(`stock error (${e.item}): ${e.message}`);
    else if (e instanceof Error) console.log(`other error: ${e.message}`);
    else throw e;
  }
}
```

```tests
in:
tea=5 cake=1
tea 3
tea 3
out:
took 3 tea
stock error (tea): only 2 left
---
in:
rice=2
milk 1
rice 2
out:
other error: unknown item
took 2 rice
---
in:
a=0
a 1
out:
stock error (a): only 0 left
```

<!-- explain -->
**Theory.** A subclass of `Error` is a type the caller can test with `instanceof`, which also narrows `e` so `e.item` is available. Unrecognised values are rethrown rather than silenced.

**Practice.** `stock.get` returns `number | undefined`; checking `undefined` first narrows `have` to `number` for the comparison. Change the stock only after every check has passed.
<!-- /task -->
