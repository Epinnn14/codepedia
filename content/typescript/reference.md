# TypeScript reference

One short, complete snippet per concept. The Reference page shows these side by side with other languages.

## hello
```typescript
const greeting: string = "hello what can we build now?";
console.log(greeting);
```

## comment
```typescript
// a comment runs to the end of the line
const total = 3; // it can follow code
/* a block comment
   can span lines */

/** JSDoc shows up when you hover over the name. */
function area(w: number, h: number): number {
  return w * h;
}
```

## variable
```typescript
let count = 3;            // inferred: number
count = count + 1;
const name: string = "Sari";
console.log(count, name);
```

## constant
```typescript
const MAX_USERS = 100;                          // cannot be reassigned
const config = { taxRate: 0.11 } as const;      // readonly, literal types
console.log(MAX_USERS, config.taxRate);
```

## types
```typescript
const age: number = 25;
const big: bigint = 2n ** 64n;
const name: string = "Sari";
const ok: boolean = true;
let nickname: string | null = null;   // a union type
const size: "s" | "m" | "l" = "m";    // literal types
console.log(typeof age, typeof big, name, ok, nickname, size);
```

## convert
```typescript
const n: number = Number("42");
const x: number = parseFloat("3.5kg");
const s: string = String(99);
const raw: unknown = JSON.parse("7");
const safe = typeof raw === "number" ? raw : 0;   // narrow unknown before use
console.log(n + 1, x * 2, s + "!", Math.trunc(7.9), safe);
```

## arithmetic
```typescript
console.log(7 + 2, 7 - 2, 7 * 2);
console.log(7 / 2, Math.floor(7 / 2), 7 % 2, 2 ** 10);
```

## logic
```typescript
const a: number = 5, b: number = 9;
console.log(a < b, a === b, a !== b);
console.log(a > 0 && b > 0, a > 6 || b > 6, !a);
const user: { nickname?: string } = {};
console.log(user.nickname ?? "default", user.nickname?.length);
```

## format
```typescript
const name = "tea", price = 4500.5;
console.log(`${name.padEnd(8)}|${price.toFixed(2).padStart(10)}|`);
console.log(price.toLocaleString("en-US"), (0.257 * 100).toFixed(1) + "%", String(42).padStart(5, "0"));
```

## string-ops
```typescript
const s = "  Hello, World  ";
const t: string = s.trim();
console.log(t.toLowerCase(), t.toUpperCase(), t.length);
console.log(t.split(", "), ["a", "b"].join("-"));
console.log(t.replace("World", "TS"), t.includes("World"), t.slice(0, 5));
```

## read-line
```typescript
// prompt() returns string | null; Node.js uses the readline module instead.
const name = prompt("Name: ") ?? "friend";
const age = Number(prompt("Age: ") ?? "0");
console.log(`Hi ${name}, next year you will be ${age + 1}`);
```

## if
```typescript
const score: number = 72;
let grade: string;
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
```typescript
type Command = "start" | "go" | "stop";
function run(command: Command): string {
  switch (command) {
    case "start":
    case "go":
      return "starting";
    case "stop":
      return "stopping";
  }
}
console.log(run("stop"));
```

## for-range
```typescript
const up: number[] = [];
for (let i = 1; i <= 5; i++) up.push(i);
const down: number[] = [];
for (let i = 10; i > 0; i -= 3) down.push(i);
console.log(up.join(" "));
console.log(down.join(" "));
```

## for-each
```typescript
const fruits: string[] = ["mango", "salak", "durian"];
for (const fruit of fruits) console.log(fruit);
for (const [i, fruit] of fruits.entries()) console.log(i + 1, fruit);
```

## while
```typescript
let n = 1;
while (n < 100) {
  n *= 2;
}
console.log(n);
```

## function
```typescript
function greet(name: string, greeting = "Hello"): string {
  return `${greeting}, ${name}!`;
}

console.log(greet("Sari"));
console.log(greet("Budi", "Hi"));
```

## lambda
```typescript
const square = (x: number): number => x * x;
const words = ["kiwi", "fig", "banana"];
console.log(square(7), words.toSorted((a, b) => a.length - b.length));
```

## list
```typescript
const items: number[] = [3, 1, 2];
items.push(5);
items.unshift(9);
items.splice(items.indexOf(1), 1);
const pair: [string, number] = ["age", 30];   // a tuple
console.log(items, items[0], items.at(-1), items.length, pair);
```

## list-ops
```typescript
const nums: readonly number[] = [5, 2, 8, 1];
console.log(nums.toSorted((a, b) => a - b), nums.toSorted((a, b) => b - a));
console.log(nums.length, nums.reduce((a, b) => a + b, 0), Math.max(...nums));
console.log(nums.slice(1, 3), nums.toReversed(), nums.includes(8));
```

## map
```typescript
const stock = new Map<string, number>([["rice", 25], ["salt", 4]]);
stock.set("coffee", 7);
stock.set("salt", (stock.get("salt") ?? 0) - 1);
console.log(stock.get("tea") ?? 0, stock.has("rice"));
for (const [item, qty] of stock) console.log(item, qty);
const prices: Record<string, number> = { tea: 5000 };   // an object as a dictionary
console.log(prices.tea);
```

## set
```typescript
const a = new Set<string>(["red", "green", "blue"]);
const b = new Set<string>(["blue", "yellow"]);
a.add("black");
console.log(a.intersection(b), a.union(b), a.difference(b), a.has("red"));
```

## class
```typescript
class Account {
  #balance: number;
  constructor(readonly owner: string, balance = 0) {
    this.#balance = balance;
  }
  deposit(amount: number): void {
    this.#balance += amount;
  }
  get balance(): number {
    return this.#balance;
  }
}

const a = new Account("Nina", 50_000);
a.deposit(25_000);
console.log(a.owner, a.balance);
```

## interface
```typescript
interface Shape {
  area(): number;
}

class Square implements Shape {
  constructor(private side: number) {}
  area() { return this.side ** 2; }
}
const circle: Shape = { area: () => Math.PI };   // any matching object fits

const totalArea = (shapes: Shape[]) => shapes.reduce((sum, s) => sum + s.area(), 0);
console.log(totalArea([new Square(2), new Square(3)]).toFixed(1), totalArea([circle]).toFixed(2));
```

## generic
```typescript
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}
console.log(first([3, 4]), first(["a"]), first([]));
console.log(pluck([{ name: "Ana", age: 31 }], "name"));
```

## error
```typescript
try {
  JSON.parse("{bad json");
} catch (e) {                 // e is unknown
  if (e instanceof Error) console.log("not valid:", e.name);
} finally {
  console.log("done");
}
```

## raise
```typescript
class OutOfStock extends Error {
  override name = "OutOfStock";
}

function take(stock: number, n: number): number {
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
```typescript
// ES modules, at the top of a file:
import { readFile } from "node:fs/promises";
import express from "express";
import { total, TAX_RATE } from "./cart.js";
import type { Item } from "./cart.js";        // types only, erased

// in cart.ts:
export const TAX_RATE = 0.11;
export interface Item { name: string; price: number }
export function total(items: Item[]): number { return items.reduce((a, i) => a + i.price, 0); }
```

## file
```typescript
// Node.js; browsers have no file system.
import { readFile, writeFile } from "node:fs/promises";

await writeFile("notes.txt", "first line\nsecond line\n", "utf8");
const text: string = await readFile("notes.txt", "utf8");
for (const line of text.split("\n").filter(Boolean)) console.log(line);
```

## json
```typescript
interface Profile { name: string; tags: string[]; active: boolean }
const data: Profile = { name: "Sari", tags: ["a", "b"], active: true };
const text = JSON.stringify(data);
console.log(text);
const back: unknown = JSON.parse(text);   // check the shape before trusting it
console.log(typeof back === "object" && back !== null && "tags" in back ? back.tags : []);
```

## map-filter
```typescript
const nums: number[] = [1, 2, 3, 4, 5, 6];
console.log(nums.filter((n) => n % 2 === 0).map((n) => n * n));
console.log(nums.map(String), nums.filter((n) => n > 3));
console.log(nums.reduce((sum, n) => sum + n * n, 0));
```

## reference
```typescript
const a: number[][] = [[1, 2], [3]];
const b = a;                    // shares the same array
const c = [...a];               // new outer array, shared inner arrays
const d = structuredClone(a);   // fully independent
a[0].push(9);
console.log(b, c, d);
```

## concurrent
```typescript
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

async function fetchItem(name: string, ms: number): Promise<string> {
  await sleep(ms);
  return `${name} done`;
}

console.log(await Promise.all([fetchItem("a", 200), fetchItem("b", 100)]));
```

## assert
```typescript
function add(a: number, b: number): number {
  return a + b;
}

console.assert(add(2, 3) === 5, "2 + 3 should be 5");
console.assert(add(-1, 1) === 0, "should cancel out");
console.log("all checks pass");
```
