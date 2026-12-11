---
title: Idiomatic JavaScript
level: advanced
minutes: 30
summary: The habits of modern JavaScript: const and ===, destructuring and spread, optional chaining and ??, array methods over index loops, guard clauses, and a style checklist.
---

## Modern JavaScript in one sentence

Use `const` by default, `===` always, template literals for text, destructuring and spread for data, `?.` and `??` for missing values, array methods for transformations, and small functions that return early. Formatters (Prettier) and linters (ESLint) enforce most of this automatically.

## Before and after: data handling

```javascript run
const user = { name: "Ana", address: { city: "Solo" }, tags: ["admin"] };
// before
var city = user && user.address && user.address.city ? user.address.city : "unknown";
var zip = user && user.address && user.address.zip !== undefined ? user.address.zip : "-";
console.log("Name: " + user.name + ", city: " + city + ", zip: " + zip);
// after
const { name, address: { city: town = "unknown", zip: postcode = "-" } = {} } = user;
console.log(`Name: ${name}, city: ${town}, zip: ${postcode}`);
console.log(user.address?.zip ?? "-", user.phone?.mobile ?? "no phone");
const updated = { ...user, tags: [...user.tags, "editor"], name: "Ana S." };
console.log(updated.tags, user.tags, updated.name);
```
```output
Name: Ana, city: Solo, zip: -
Name: Ana, city: Solo, zip: -
- no phone
[ 'admin', 'editor' ] [ 'admin' ] Ana S.
```

Spreading into a new object or array ("update by copying") keeps the original intact, which makes state changes easy to follow; frameworks such as React depend on it.

## Before and after: loops

```javascript run
const products = [
  { name: "tea", price: 4500, stock: 10 },
  { name: "rice", price: 72000, stock: 0 },
  { name: "eggs", price: 2500, stock: 30 },
];
// before
const names1 = [];
for (let i = 0; i < products.length; i++) {
  if (products[i].stock > 0) names1.push(products[i].name.toUpperCase());
}
// after
const names2 = products.filter((p) => p.stock > 0).map((p) => p.name.toUpperCase());
console.log(names1, names2);
const total = products.reduce((sum, { price, stock }) => sum + price * stock, 0);
const cheapest = products.toSorted((a, b) => a.price - b.price)[0];
const byName = Object.fromEntries(products.map((p) => [p.name, p]));
console.log(total, cheapest.name, byName.rice.price, products.some((p) => p.stock === 0));
for (const [i, { name }] of products.entries()) console.log(`${i + 1}. ${name}`);
```
```output
[ 'TEA', 'EGGS' ] [ 'TEA', 'EGGS' ]
120000 eggs 72000 true
1. tea
2. rice
3. eggs
```

## Guard clauses

Handle the special cases first and return early; the main path then reads straight down.

```javascript run
function shippingCost(order) {
  if (!order) throw new Error("no order");
  if (order.items.length === 0) throw new Error("empty order");
  if (order.total >= 100000) return 0;
  return 15000;
}
for (const total of [50000, 250000]) console.log(total, shippingCost({ items: ["book"], total }));
try {
  shippingCost({ items: [], total: 0 });
} catch (err) {
  console.log(err.message);
}
```
```output
50000 15000
250000 0
empty order
```

## Small things that add up

- Name booleans as questions (`isPaid`, `hasStock`) and functions as actions (`loadUser`).
- Prefer `Number()` over unary `+`, and `String()` over `"" + x`, for readability.
- Use `Object.entries` / `Object.fromEntries` to transform objects.
- Avoid `==`, `var`, `for…in` on arrays, and modifying objects you received as arguments.
- Keep functions short; extract a named helper when a block needs a comment to explain it.
- Let a formatter decide spacing and quotes, so reviews discuss logic.

```javascript run
const prices = { tea: 4500, rice: 72000, eggs: 2500 };
const withTax = Object.fromEntries(Object.entries(prices).map(([k, v]) => [k, Math.round(v * 1.11)]));
console.log(withTax);
const isExpensive = (price) => price > 10000;
const expensive = Object.keys(prices).filter((k) => isExpensive(prices[k]));
console.log(expensive, Number("42") === +"42", String(7) === "" + 7);
```
```output
{ tea: 4995, rice: 79920, eggs: 2775 }
[ 'rice' ] true true
```

<!-- quiz -->
1. Which is the idiomatic way to read `user.address.city` when `address` may be missing?
   - [ ] `user.address.city || "-"`
   - [x] `user.address?.city ?? "-"`
   - [ ] `try { user.address.city } catch {}`
   > `?.` avoids the `TypeError`; `??` supplies a default only for `null`/`undefined`.
2. What does `{ ...user, name: "X" }` do?
   - [ ] Changes `user`
   - [x] Creates a new object with a different name and the rest copied
   - [ ] Throws
   > Later properties override earlier ones; the original is untouched (shallow copy).
3. What is a guard clause?
   - [x] An early return or throw for a special case
   - [ ] A security feature
   - [ ] A `try` block
   > It keeps the main path flat instead of nested.
4. Which tool enforces formatting automatically?
   - [x] Prettier
   - [ ] Node.js
   - [ ] npm audit
   > Prettier formats; ESLint finds likely bugs and style problems.
<!-- /quiz -->
