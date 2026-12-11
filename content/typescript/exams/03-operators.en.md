---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `7 % 3`?
   - [ ] `2.33`
   - [x] `1`
   - [ ] `2`
   > `%` is the remainder.
2. What does `"" ?? "x"` give?
   - [x] `""`
   - [ ] `"x"`
   - [ ] `null`
   > `??` only replaces `null` and `undefined`.
3. Why does TypeScript reject `count === "5"` when `count: number`?
   - [ ] `===` is not allowed on numbers
   - [x] The comparison can never be true
   - [ ] Strings need `==`
   > Types with no overlap cannot be equal.
<!-- /quiz -->

<!-- task -->
## Change in coins

Read an amount of rupiah (a whole number). Using as many 1000 coins as possible, then 500, then 100, print one line per coin type used, `<coin> x <count>`, largest first, then `rest <r>` for what is left (always printed).

```typescript starter
let amount = Number(prompt());
const coins: number[] = [1000, 500, 100];
// your code here
console.log(`rest ${amount}`);
```

```typescript solution
let amount = Number(prompt());
const coins: number[] = [1000, 500, 100];
for (const coin of coins) {
  const count = Math.floor(amount / coin);
  if (count > 0) console.log(`${coin} x ${count}`);
  amount %= coin;
}
console.log(`rest ${amount}`);
```

```tests
in:
2750
out:
1000 x 2
500 x 1
100 x 2
rest 50
---
in:
99
out:
rest 99
---
in:
600
out:
500 x 1
100 x 1
rest 0
```

<!-- explain -->
**Theory.** `Math.floor(a / b)` is whole-number division and `a % b` the remainder; together they split an amount. `%=` updates the variable in place.

**Practice.** Work from the largest coin down, skip coins with a count of 0, and print the remainder last. `let` is needed because `amount` changes.
<!-- /task -->

<!-- task -->
## Display name

Each line is a JSON object with `name` and optionally `nickname` and `city`. Print `<display> (<city>)` where display is the nickname if present (even if empty) else the name, and city is `unknown` when missing. Use `??`.

```typescript starter
type Person = { name: string; nickname?: string; city?: string };

function display(p: Person): string {
  // your code here
  return p.name;
}

let line: string | null;
while ((line = prompt()) !== null) console.log(display(JSON.parse(line) as Person));
```

```typescript solution
type Person = { name: string; nickname?: string; city?: string };

function display(p: Person): string {
  return `${p.nickname ?? p.name} (${p.city ?? "unknown"})`;
}

let line: string | null;
while ((line = prompt()) !== null) console.log(display(JSON.parse(line) as Person));
```

```tests
in:
{"name":"Ana","city":"Medan"}
out:
Ana (Medan)
---
in:
{"name":"Budi","nickname":"Bud"}
out:
Bud (unknown)
---
in:
{"name":"Cici","nickname":"","city":"Solo"}
out:
 (Solo)
```

<!-- explain -->
**Theory.** Optional properties have type `T | undefined`. `a ?? b` keeps `a` unless it is `null` or `undefined`, so an empty nickname is kept, unlike with `||`.

**Practice.** One template literal with two `??` expressions does the job. The `as Person` cast trusts the input; lesson 15 shows how to check it instead.
<!-- /task -->
