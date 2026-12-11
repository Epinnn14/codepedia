# JavaScript reference

One short, complete snippet per concept. The Reference page shows these side by side with other languages.

## hello
```javascript
console.log("hello what can we build now?");
```

## comment
```javascript
// a comment runs to the end of the line
const total = 3; // it can follow code
/* a block comment
   can span lines */

/** JSDoc documents a function for editors. */
function area(w, h) {
  return w * h;
}
```

## variable
```javascript
let count = 3;
count = count + 1;
const name = "Sari";
console.log(count, name);
```

## constant
```javascript
const MAX_USERS = 100; // cannot be reassigned
const config = Object.freeze({ taxRate: 0.11 }); // properties cannot change either
console.log(MAX_USERS, config.taxRate);
```

## types
```javascript
const age = 25;          // number (64-bit float)
const big = 2n ** 64n;   // bigint
const name = "Sari";     // string
const ok = true;         // boolean
let nothing = null;      // null; a missing value is undefined
console.log(typeof age, typeof big, typeof name, typeof ok, typeof undefined);
```

## convert
```javascript
const n = Number("42");
const x = parseFloat("3.5kg");
const s = String(99);
console.log(n + 1, x * 2, s + "!", Math.trunc(7.9), Math.round(7.9), Number("abc"));
```

## arithmetic
```javascript
console.log(7 + 2, 7 - 2, 7 * 2);
console.log(7 / 2, Math.floor(7 / 2), 7 % 2, 2 ** 10);
```

## logic
```javascript
const a = 5, b = 9;
console.log(a < b, a === b, a !== b);
console.log(a > 0 && b > 0, a > 6 || b > 6, !a);
console.log(null ?? "default", 0 || "fallback");
```

## format
```javascript
const name = "tea", price = 4500.5;
console.log(`${name.padEnd(8)}|${price.toFixed(2).padStart(10)}|`);
console.log(price.toLocaleString("en-US"), (0.257 * 100).toFixed(1) + "%", String(42).padStart(5, "0"));
```

## string-ops
```javascript
const s = "  Hello, World  ";
const t = s.trim();
console.log(t.toLowerCase(), t.toUpperCase(), t.length);
console.log(t.split(", "), ["a", "b"].join("-"));
console.log(t.replace("World", "JS"), t.includes("World"), t.slice(0, 5));
```

## read-line
```javascript
// In the browser, prompt() reads a line; in Node.js use the readline module.
const name = prompt("Name: ");
const age = Number(prompt("Age: "));
console.log(`Hi ${name}, next year you will be ${age + 1}`);
```

## if
```javascript
const score = 72;
let grade;
if (score >= 80) {
  grade = "A";
} else if (score >= 70) {
  grade = "B";
} else {
  grade = "C";
}
console.log(grade);
```

## match
```javascript
const command = "stop";
switch (command) {
  case "start":
  case "go":
    console.log("starting");
    break;
  case "stop":
    console.log("stopping");
    break;
  default:
    console.log("unknown");
}
```

## for-range
```javascript
const up = [];
for (let i = 1; i <= 5; i++) up.push(i);
const down = [];
for (let i = 10; i > 0; i -= 3) down.push(i);
console.log(up.join(" "));
console.log(down.join(" "));
```

## for-each
```javascript
const fruits = ["mango", "salak", "durian"];
for (const fruit of fruits) console.log(fruit);
for (const [i, fruit] of fruits.entries()) console.log(i + 1, fruit);
```

## while
```javascript
let n = 1;
while (n < 100) {
  n *= 2;
}
console.log(n);
```

## function
```javascript
function greet(name, greeting = "Hello") {
  return `${greeting}, ${name}!`;
}

console.log(greet("Sari"));
console.log(greet("Budi", "Hi"));
```

## lambda
```javascript
const square = (x) => x * x;
const words = ["kiwi", "fig", "banana"];
console.log(square(7), words.toSorted((a, b) => a.length - b.length));
```

## list
```javascript
const items = [3, 1, 2];
items.push(5);
items.unshift(9);
items.splice(items.indexOf(1), 1);
console.log(items, items[0], items.at(-1), items.length);
```

## list-ops
```javascript
const nums = [5, 2, 8, 1];
console.log(nums.toSorted((a, b) => a - b), nums.toSorted((a, b) => b - a));
console.log(nums.length, nums.reduce((a, b) => a + b, 0), Math.max(...nums));
console.log(nums.slice(1, 3), nums.toReversed(), nums.includes(8));
```

## map
```javascript
const stock = new Map([["rice", 25], ["salt", 4]]);
stock.set("coffee", 7);
stock.set("salt", stock.get("salt") - 1);
console.log(stock.get("tea") ?? 0, stock.has("rice"));
for (const [item, qty] of stock) console.log(item, qty);
```

## set
```javascript
const a = new Set(["red", "green", "blue"]);
const b = new Set(["blue", "yellow"]);
a.add("black");
console.log(a.intersection(b), a.union(b), a.difference(b), a.has("red"));
```

## class
```javascript
class Account {
  #balance;
  constructor(owner, balance = 0) {
    this.owner = owner;
    this.#balance = balance;
  }
  deposit(amount) {
    this.#balance += amount;
  }
  get balance() {
    return this.#balance;
  }
}

const a = new Account("Nina", 50_000);
a.deposit(25_000);
console.log(a.owner, a.balance);
```

## interface
```javascript
// No interface keyword: any object with an area() method works (duck typing).
class Square {
  constructor(side) { this.side = side; }
  area() { return this.side ** 2; }
}
const circle = { r: 1, area() { return Math.PI * this.r ** 2; } };

const totalArea = (shapes) => shapes.reduce((sum, s) => sum + s.area(), 0);
console.log(totalArea([new Square(2), new Square(3)]).toFixed(1), totalArea([circle]).toFixed(2));
```

## generic
```javascript
// Any function already works with any type; TypeScript adds checked generics.
/** @template T @param {T[]} items @returns {T | undefined} */
const first = (items) => items[0];
console.log(first([3, 4]), first(["a"]), first([]));
```

## error
```javascript
try {
  JSON.parse("{bad json");
} catch (e) {
  console.log("not valid:", e.name);
} finally {
  console.log("done");
}
```

## raise
```javascript
class OutOfStock extends Error {
  name = "OutOfStock";
}

function take(stock, n) {
  if (n > stock) throw new OutOfStock(`only ${stock} left`);
  return stock - n;
}

try {
  take(2, 5);
} catch (e) {
  if (e instanceof OutOfStock) console.log("error:", e.message);
  else throw e;
}
```

## import
```javascript
// ES modules, at the top of a file:
import { readFile } from "node:fs/promises";
import express from "express";
import { total, TAX_RATE } from "./cart.js";

// in cart.js:
export const TAX_RATE = 0.11;
export function total(prices) { return prices.reduce((a, b) => a + b, 0); }
```

## file
```javascript
// Node.js; browsers have no file system.
import { readFile, writeFile } from "node:fs/promises";

await writeFile("notes.txt", "first line\nsecond line\n", "utf8");
const text = await readFile("notes.txt", "utf8");
for (const line of text.split("\n").filter(Boolean)) console.log(line);
```

## json
```javascript
const data = { name: "Sari", tags: ["a", "b"], active: true };
const text = JSON.stringify(data);
console.log(text);
console.log(JSON.parse(text).tags);
```

## map-filter
```javascript
const nums = [1, 2, 3, 4, 5, 6];
console.log(nums.filter((n) => n % 2 === 0).map((n) => n * n));
console.log(nums.map(String), nums.filter((n) => n > 3));
console.log(nums.reduce((sum, n) => sum + n * n, 0));
```

## reference
```javascript
const a = [[1, 2], [3]];
const b = a;                    // shares the same array
const c = [...a];               // new outer array, shared inner arrays
const d = structuredClone(a);   // fully independent
a[0].push(9);
console.log(b, c, d);
```

## concurrent
```javascript
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function fetchItem(name, ms) {
  await sleep(ms);
  return `${name} done`;
}

console.log(await Promise.all([fetchItem("a", 200), fetchItem("b", 100)]));
```

## assert
```javascript
function add(a, b) {
  return a + b;
}

console.assert(add(2, 3) === 5, "2 + 3 should be 5");
console.assert(add(-1, 1) === 0, "should cancel out");
console.log("all checks pass");
```
