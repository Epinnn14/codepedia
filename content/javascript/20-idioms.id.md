---
title: Idiom JavaScript
level: advanced
minutes: 30
summary: Kebiasaan JavaScript modern: const dan ===, destructuring dan spread, optional chaining dan ??, method array alih-alih loop indeks, guard clause, dan daftar periksa gaya.
---

## JavaScript modern dalam satu kalimat

Pakai `const` secara bawaan, selalu `===`, template literal untuk teks, destructuring dan spread untuk data, `?.` dan `??` untuk nilai yang hilang, method array untuk transformasi, dan fungsi kecil yang kembali lebih awal. Formatter (Prettier) dan linter (ESLint) menegakkan sebagian besar hal ini secara otomatis.

## Sebelum dan sesudah: mengolah data

```javascript run
const user = { name: "Ana", address: { city: "Solo" }, tags: ["admin"] };
// sebelum
var city = user && user.address && user.address.city ? user.address.city : "tidak diketahui";
var zip = user && user.address && user.address.zip !== undefined ? user.address.zip : "-";
console.log("Nama: " + user.name + ", kota: " + city + ", kode pos: " + zip);
// sesudah
const { name, address: { city: town = "tidak diketahui", zip: postcode = "-" } = {} } = user;
console.log(`Nama: ${name}, kota: ${town}, kode pos: ${postcode}`);
console.log(user.address?.zip ?? "-", user.phone?.mobile ?? "tidak ada telepon");
const updated = { ...user, tags: [...user.tags, "editor"], name: "Ana S." };
console.log(updated.tags, user.tags, updated.name);
```
```output
Nama: Ana, kota: Solo, kode pos: -
Nama: Ana, kota: Solo, kode pos: -
- tidak ada telepon
[ 'admin', 'editor' ] [ 'admin' ] Ana S.
```

Menyebar ke objek atau array baru ("memperbarui dengan menyalin") menjaga aslinya tetap utuh, sehingga perubahan keadaan mudah diikuti; framework seperti React bergantung pada cara ini.

## Sebelum dan sesudah: loop

```javascript run
const products = [
  { name: "teh", price: 4500, stock: 10 },
  { name: "beras", price: 72000, stock: 0 },
  { name: "telur", price: 2500, stock: 30 },
];
// sebelum
const names1 = [];
for (let i = 0; i < products.length; i++) {
  if (products[i].stock > 0) names1.push(products[i].name.toUpperCase());
}
// sesudah
const names2 = products.filter((p) => p.stock > 0).map((p) => p.name.toUpperCase());
console.log(names1, names2);
const total = products.reduce((sum, { price, stock }) => sum + price * stock, 0);
const cheapest = products.toSorted((a, b) => a.price - b.price)[0];
const byName = Object.fromEntries(products.map((p) => [p.name, p]));
console.log(total, cheapest.name, byName.beras.price, products.some((p) => p.stock === 0));
for (const [i, { name }] of products.entries()) console.log(`${i + 1}. ${name}`);
```
```output
[ 'TEH', 'TELUR' ] [ 'TEH', 'TELUR' ]
120000 telur 72000 true
1. teh
2. beras
3. telur
```

## Guard clause

Tangani kasus khusus lebih dulu lalu kembali lebih awal; jalur utamanya lalu terbaca lurus ke bawah.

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

## Hal kecil yang berpengaruh

- Namai boolean seperti pertanyaan (`isPaid`, `hasStock`) dan fungsi seperti tindakan (`loadUser`).
- Utamakan `Number()` daripada `+` unary, dan `String()` daripada `"" + x`, agar mudah dibaca.
- Pakai `Object.entries` / `Object.fromEntries` untuk mengubah objek.
- Hindari `==`, `var`, `for…in` pada array, dan mengubah objek yang kamu terima sebagai argumen.
- Buat fungsi tetap pendek; pisahkan menjadi fungsi bantu bernama ketika sebuah blok butuh komentar untuk menjelaskannya.
- Biarkan formatter mengatur spasi dan tanda kutip, agar review membahas logika.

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
1. Mana cara idiomatik membaca `user.address.city` ketika `address` mungkin tidak ada?
   - [ ] `user.address.city || "-"`
   - [x] `user.address?.city ?? "-"`
   - [ ] `try { user.address.city } catch {}`
   > `?.` menghindari `TypeError`; `??` memberi nilai bawaan hanya untuk `null`/`undefined`.
2. Apa yang dilakukan `{ ...user, name: "X" }`?
   - [ ] Mengubah `user`
   - [x] Membuat objek baru dengan nama berbeda dan sisanya disalin
   - [ ] Melempar error
   > Properti yang belakangan menimpa yang sebelumnya; aslinya tidak tersentuh (salinan dangkal).
3. Apa itu guard clause?
   - [x] Return atau throw lebih awal untuk kasus khusus
   - [ ] Fitur keamanan
   - [ ] Blok `try`
   > Ini menjaga jalur utama tetap rata, tidak bersarang.
4. Alat mana yang menegakkan format secara otomatis?
   - [x] Prettier
   - [ ] Node.js
   - [ ] npm audit
   > Prettier memformat; ESLint menemukan kemungkinan bug dan masalah gaya.
<!-- /quiz -->
