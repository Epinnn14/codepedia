---
title: Making decisions
level: beginner
minutes: 20
summary: if and else, truthy and falsy values, switch and its fall-through, the ternary, and replacing long chains with lookup objects.
---

## if, else if, else

Conditions go in brackets, blocks in braces. Only the first true branch runs.

```javascript run stdin="72\n"
const score = Number(prompt());
let grade;
if (score >= 85) {
  grade = "A";
} else if (score >= 70) {
  grade = "B";
} else if (score >= 55) {
  grade = "C";
} else {
  grade = "D";
}
console.log(score, grade);
```
```output
72 B
```

## Truthy and falsy

An `if` accepts any value. Exactly these are **falsy**: `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined` and `NaN`. Everything else is truthy, including `"0"`, `"false"`, `[]` and `{}`.

```javascript run
const samples = [["0", 0], ['""', ""], ['"0"', "0"], ["[]", []], ["null", null], ['"text"', "text"], ["NaN", NaN], ["{}", {}]];
for (const [label, value] of samples) {
  console.log(label.padEnd(7), value ? "truthy" : "falsy");
}
const cart = [];
if (cart.length === 0) console.log("cart is empty");
if (!cart) console.log("never printed: an empty array is truthy");
```
```output
0       falsy
""      falsy
"0"     truthy
[]      truthy
null    falsy
"text"  truthy
NaN     falsy
{}      truthy
cart is empty
```

Check what you mean: an empty array is truthy, so test `cart.length === 0`, not `!cart`.

## switch

`switch` compares one value with several cases using `===`. Each case needs a `break`, otherwise execution **falls through** into the next case. That is occasionally useful for grouping cases, and a classic bug when forgotten.

```javascript run
function dayType(day) {
  switch (day) {
    case "sat":
    case "sun":
      return "weekend";
    case "fri":
      console.log("  (almost there)");
    // falls through
    default:
      return "weekday";
  }
}
for (const d of ["sun", "fri", "mon"]) console.log(d, dayType(d));
```
```output
sun weekend
  (almost there)
fri weekday
mon weekday
```

Inside a function, `return` leaves the `switch` too, so no `break` is needed there.

## The ternary and lookup objects

`cond ? a : b` chooses between two values in an expression. When you map many fixed values to results, an object is shorter and easier to extend than a long `if` or `switch`.

```javascript run
const stock = 3;
console.log(stock > 0 ? `${stock} left` : "sold out");
const shipping = { jakarta: 10000, bandung: 15000, medan: 25000 };
for (const city of ["bandung", "papua"]) {
  const cost = shipping[city] ?? 50000;
  console.log(city, cost);
}
```
```output
3 left
bandung 15000
papua 50000
```

<!-- quiz -->
1. Which of these values is truthy?
   - [ ] `0`
   - [ ] `""`
   - [x] `[]`
   > Every object, including an empty array, is truthy.
2. What happens in a `switch` case without `break` or `return`?
   - [ ] Nothing else runs
   - [x] Execution continues into the next case
   - [ ] A syntax error
   > This fall-through groups cases on purpose, or causes bugs by accident.
3. How does `switch` compare values?
   - [ ] With `==`
   - [x] With `===`
   - [ ] By converting both to strings
   > `switch (x)` with `case "1":` does not match the number 1.
4. What does `shipping[city] ?? 50000` do for a city not in the object?
   - [ ] Throws an error
   - [x] Gives 50000, because the lookup is `undefined`
   - [ ] Adds the city to the object
   > A missing property is `undefined`, which `??` replaces with the default.
<!-- /quiz -->
