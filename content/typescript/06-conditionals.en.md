---
title: Making decisions
level: beginner
minutes: 25
summary: if and else, switch, narrowing union types with typeof, in and equality checks, discriminated unions, and exhaustiveness with never.
---

## if, else if, else

Conditions work as in JavaScript: any value counts as true or false ("truthy" or "falsy"; `0`, `""`, `null`, `undefined` and `NaN` are falsy). The ternary `cond ? a : b` picks between two values.

```typescript run
function grade(score: number): string {
  if (score >= 85) return "A";
  else if (score >= 70) return "B";
  else if (score >= 55) return "C";
  return "D";
}
for (const s of [92, 70, 54]) console.log(s, grade(s), s >= 55 ? "pass" : "fail");
```
```output
92 A pass
70 B pass
54 D fail
```

## Narrowing

This is where TypeScript shines. When a value has a union type, a check inside `if` **narrows** it: in each branch the checker knows the more precise type, and lets you use only what that type has.

- `typeof x === "string"` for primitives,
- `x === null`, `x !== undefined` or just `if (x)` for missing values,
- `"prop" in x` for objects with different properties,
- `x instanceof Date` for class instances,
- `Array.isArray(x)` for arrays.

```typescript run
function describe(value: string | number | string[] | null): string {
  if (value === null) return "nothing";
  if (typeof value === "number") return `number ${value.toFixed(1)}`;
  if (Array.isArray(value)) return `list of ${value.length}`;
  return `text "${value.toUpperCase()}"`;   // only string is left
}
console.log(describe(3), describe("hi"), describe(["a", "b"]), describe(null));
```
```output
number 3.0 text "HI" list of 2 nothing
```

## Discriminated unions

The most useful pattern: each member of a union has a common **tag** property with a different literal value. Checking the tag narrows the whole object.

```typescript run
type Shape =
  | { kind: "circle"; radius: number }
  | { kind: "rect"; width: number; height: number }
  | { kind: "square"; side: number };

function area(s: Shape): number {
  switch (s.kind) {
    case "circle":
      return Math.PI * s.radius ** 2;
    case "rect":
      return s.width * s.height;
    case "square":
      return s.side ** 2;
  }
}

const shapes: Shape[] = [{ kind: "circle", radius: 1 }, { kind: "rect", width: 2, height: 3 }, { kind: "square", side: 4 }];
for (const s of shapes) console.log(s.kind, area(s).toFixed(2));
```
```output
circle 3.14
rect 6.00
square 16.00
```

The function needs no final `return`: the checker sees that the `switch` covers every `kind`. Inside `case "circle"` only `radius` is available; `s.width` there would be an error.

## Exhaustiveness with never

When a new member is added to the union later, you want every `switch` that handles it to complain. Assigning the leftover value to `never` does that: if any case is missing, the leftover is not `never` and the code stops compiling.

```typescript run
type Status = "draft" | "published" | "archived";

function label(status: Status): string {
  switch (status) {
    case "draft":
      return "Draft";
    case "published":
      return "Live";
    default: {
      const unhandled: never = status;
      return unhandled;
    }
  }
}
console.log(label("draft"));
```
```output
main.ts:10:13 - error TS2322: Type '"archived"' is not assignable to type 'never'.
```

The error names the missing case, `"archived"`. Add `case "archived": return "Archived";` and it compiles.

## switch with ranges

`switch` compares with `===`, so it suits fixed values. For ranges use `if`/`else if`, or the `switch (true)` idiom, which TypeScript also narrows.

```typescript run
function bmiClass(bmi: number): string {
  switch (true) {
    case bmi < 18.5: return "underweight";
    case bmi < 25: return "normal";
    case bmi < 30: return "overweight";
    default: return "obese";
  }
}
console.log([17.2, 22, 27.5, 31].map(bmiClass));
```
```output
[ 'underweight', 'normal', 'overweight', 'obese' ]
```

<!-- quiz -->
1. After `if (typeof x === "number") return;`, what is left of `x: string | number`?
   - [ ] `string | number`
   - [x] `string`
   - [ ] `never`
   > The number case returned, so only string remains.
2. What makes a union "discriminated"?
   - [x] Every member has a common property with a different literal value
   - [ ] It has more than two members
   - [ ] It uses classes
   > Checking that tag narrows the object.
3. Why assign the leftover value to `never` in a `default` branch?
   - [ ] To make it faster
   - [x] So a forgotten case becomes a compile error
   - [ ] It is required by `switch`
   > Only an empty leftover fits `never`.
4. Which check narrows an object union by property name?
   - [x] `"radius" in s`
   - [ ] `typeof s === "radius"`
   - [ ] `s instanceof radius`
   > `in` checks whether the property exists.
<!-- /quiz -->
