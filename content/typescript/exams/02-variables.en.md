---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. What type does `const city = "Bandung"` have?
   - [ ] `string`
   - [x] The literal type `"Bandung"`
   - [ ] `any`
   > A `const` keeps its exact literal type.
2. Which is safer for data whose shape you do not know yet?
   - [ ] `any`
   - [x] `unknown`
   - [ ] `object`
   > `unknown` must be narrowed before use.
3. What does `Number("12px")` give?
   - [ ] `12`
   - [x] `NaN`
   - [ ] An error
   > `parseInt("12px")` would give 12.
4. Which assignment fails for `let size: "s" | "m" | "l"`?
   - [ ] `size = "m"`
   - [x] `size = "xl"`
   - [ ] `size = "s"`
   > Only the listed literals are allowed.
<!-- /quiz -->

<!-- task -->
## Safe number

Each line holds some text. Print `<n> doubled is <2n>` when the line is a number, otherwise `"<text>" is not a number`. Use `Number` and `Number.isNaN`; treat an empty line as not a number.

```typescript starter
let line: string | null;
while ((line = prompt()) !== null) {
  // your code here
}
```

```typescript solution
let line: string | null;
while ((line = prompt()) !== null) {
  const n = Number(line);
  if (line.trim() === "" || Number.isNaN(n)) console.log(`"${line}" is not a number`);
  else console.log(`${n} doubled is ${n * 2}`);
}
```

```tests
in:
21
out:
21 doubled is 42
---
in:
abc
3.5
out:
"abc" is not a number
3.5 doubled is 7
---
in:
-4
12px
out:
-4 doubled is -8
"12px" is not a number
```

<!-- explain -->
**Theory.** Converting never changes a type by itself: `Number(text)` returns a `number`, which may be `NaN`. `NaN` is the one value not equal to itself, so test it with `Number.isNaN`.

**Practice.** `Number("")` is `0`, not `NaN`, which is why an empty line needs its own check. Inside the loop `line` is `string`, because the condition removed `null`.
<!-- /task -->

<!-- task -->
## Describe the value

Write `describe(value: unknown): string` returning `number <v>`, `string "<v>"` (with quotes), `boolean <v>`, `null` or `other` for anything else. The program parses each input line as JSON and prints the description.

```typescript starter
function describe(value: unknown): string {
  // your code here
  return "other";
}

let line: string | null;
while ((line = prompt()) !== null) console.log(describe(JSON.parse(line)));
```

```typescript solution
function describe(value: unknown): string {
  if (value === null) return "null";
  if (typeof value === "number") return `number ${value}`;
  if (typeof value === "string") return `string "${value}"`;
  if (typeof value === "boolean") return `boolean ${value}`;
  return "other";
}

let line: string | null;
while ((line = prompt()) !== null) console.log(describe(JSON.parse(line)));
```

```tests
in:
42
out:
number 42
---
in:
"hi"
true
null
out:
string "hi"
boolean true
null
---
in:
[1,2]
{"a":1}
-0.5
out:
other
other
number -0.5
```

<!-- explain -->
**Theory.** `unknown` allows nothing until you check it. `typeof` narrows to `number`, `string` or `boolean`; `typeof null` is `"object"`, so `null` needs an equality check.

**Practice.** Check `null` first, then each primitive, and let everything else fall through to `other`. This is exactly how you should treat parsed JSON in real code.
<!-- /task -->
