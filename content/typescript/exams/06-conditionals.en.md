---
title: Exam: Making decisions
---

<!-- quiz -->
1. After `if (x === null) return;` with `x: string | null`, what is `x`?
   - [ ] `string | null`
   - [x] `string`
   - [ ] `null`
   > The null branch returned.
2. What is the `kind` property in `{ kind: "circle"; r: number } | { kind: "square"; side: number }`?
   - [ ] A comment
   - [x] The discriminant that narrows the union
   - [ ] A method
   > Checking it tells the checker which member you have.
3. What happens when a `switch` forgets a case and the `default` assigns to `never`?
   - [ ] It runs normally
   - [x] A compile error names the missing case
   - [ ] It throws at run time
   > That is exhaustiveness checking.
<!-- /quiz -->

<!-- task -->
## Ticket price

Each line is `age day` where day is `weekday` or `weekend`. Price: under 3 free (`0`), 3 to 12 is 20000, 60 and over is 25000, otherwise 40000. On weekends add 10000 to any non-free ticket. Print the price, or `invalid` for an age that is not a whole number from 0 to 130 or an unknown day.

```typescript starter
type Day = "weekday" | "weekend";

function price(age: number, day: Day): number {
  // your code here
  return 0;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [ageText, day] = line.split(" ");
  const age = Number(ageText);
  if (!Number.isInteger(age) || age < 0 || age > 130 || (day !== "weekday" && day !== "weekend")) console.log("invalid");
  else console.log(price(age, day));
}
```

```typescript solution
type Day = "weekday" | "weekend";

function price(age: number, day: Day): number {
  let base: number;
  if (age < 3) return 0;
  else if (age <= 12) base = 20000;
  else if (age >= 60) base = 25000;
  else base = 40000;
  return day === "weekend" ? base + 10000 : base;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [ageText, day] = line.split(" ");
  const age = Number(ageText);
  if (!Number.isInteger(age) || age < 0 || age > 130 || (day !== "weekday" && day !== "weekend")) console.log("invalid");
  else console.log(price(age, day));
}
```

```tests
in:
2 weekend
out:
0
---
in:
12 weekday
13 weekend
60 weekday
out:
20000
50000
25000
---
in:
30 holiday
-1 weekday
7.5 weekday
out:
invalid
invalid
invalid
```

<!-- explain -->
**Theory.** The checks in the main loop narrow `day` from `string` to `"weekday" | "weekend"`, which is why it can be passed to `price` without a cast.

**Practice.** Order the conditions so each range is decided once: free first (returning early), then children, then seniors, then everyone else. Apply the weekend surcharge at one place at the end.
<!-- /task -->

<!-- task -->
## Shapes

Each line describes a shape: `circle r`, `rect w h` or `triangle b h`. Parse it into a discriminated union `Shape` and print the area to 2 decimals with a `switch` on `kind`. For anything else print `unknown shape`.

```typescript starter
type Shape =
  | { kind: "circle"; r: number }
  | { kind: "rect"; w: number; h: number }
  | { kind: "triangle"; b: number; h: number };

function parse(line: string): Shape | null {
  const [kind, x, y] = line.split(" ");
  // your code here
  return null;
}

function area(s: Shape): number {
  // your code here
  return 0;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const s = parse(line);
  console.log(s ? area(s).toFixed(2) : "unknown shape");
}
```

```typescript solution
type Shape =
  | { kind: "circle"; r: number }
  | { kind: "rect"; w: number; h: number }
  | { kind: "triangle"; b: number; h: number };

function parse(line: string): Shape | null {
  const [kind, x, y] = line.split(" ");
  if (kind === "circle") return { kind, r: Number(x) };
  if (kind === "rect") return { kind, w: Number(x), h: Number(y) };
  if (kind === "triangle") return { kind, b: Number(x), h: Number(y) };
  return null;
}

function area(s: Shape): number {
  switch (s.kind) {
    case "circle": return Math.PI * s.r ** 2;
    case "rect": return s.w * s.h;
    case "triangle": return (s.b * s.h) / 2;
  }
}

let line: string | null;
while ((line = prompt()) !== null) {
  const s = parse(line);
  console.log(s ? area(s).toFixed(2) : "unknown shape");
}
```

```tests
in:
circle 1
out:
3.14
---
in:
rect 2 3
triangle 4 5
out:
6.00
10.00
---
in:
hexagon 2
circle 2
out:
unknown shape
12.57
```

<!-- explain -->
**Theory.** In each `case`, the checker knows exactly which member `s` is, so `s.r` is only allowed for circles. Because every `kind` is handled, the function needs no final `return`.

**Practice.** In `parse`, comparing `kind` with a literal narrows it, so `{ kind, r }` has the literal type the union needs. Returning `Shape | null` makes the caller handle unknown input.
<!-- /task -->
