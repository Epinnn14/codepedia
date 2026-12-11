---
title: Fungsi
level: beginner
minutes: 25
summary: Tipe parameter dan nilai kembali, parameter opsional dan bawaan, rest parameter, arrow function, tipe fungsi, overload, dan closure.
---

## Memberi tipe pada fungsi

Parameter butuh tipe (TypeScript tidak bisa menebak apa yang akan dioper pemanggil). Tipe nilai kembali disimpulkan, tetapi menuliskannya mendokumentasikan maksud dan menangkap `return` yang salah di dalam fungsi.

<!-- diagram: call-stack -->

```typescript run
function bmi(weightKg: number, heightM: number): number {
  return weightKg / heightM ** 2;
}
console.log(bmi(60, 1.65).toFixed(1));
```
```output
22.0
```

Pemanggilan diperiksa terhadap tipe parameter, jadi mengoper teks di tempat angka akan tertangkap sebelum berjalan:

```typescript run
function bmi(weightKg: number, heightM: number): number {
  return weightKg / heightM ** 2;
}
console.log(bmi("60", 1.65));
```
```output
main.ts:4:17 - error TS2345: Argument of type 'string' is not assignable to parameter of type 'number'.
```

## Parameter opsional, bawaan, dan rest

`nama?: T` membuat parameter opsional (tipenya mencakup `undefined`). `nama = nilai` memberi nilai bawaan, dan tipenya disimpulkan dari nilai itu. `...rest: T[]` mengumpulkan sisa argumen ke dalam array.

```typescript run
function greet(name: string, greeting = "Hello", punctuation?: string): string {
  return `${greeting}, ${name}${punctuation ?? "!"}`;
}
function total(...prices: number[]): number {
  return prices.reduce((sum, p) => sum + p, 0);
}
console.log(greet("Sari"), greet("Budi", "Hi"), greet("Cici", "Hey", "?"));
console.log(total(), total(5000, 12_500, 2500));
```
```output
Hello, Sari! Hi, Budi! Hey, Cici?
0 20000
```

## Arrow function dan tipe fungsi

`(a: number) => a * 2` adalah arrow function. Notasi panah yang sama, ditulis sebagai tipe, menggambarkan sebuah fungsi: `(n: number) => string`. Ketika fungsi dioper sebagai argumen, parameternya mendapat tipe dari konteksnya, jadi tidak perlu anotasi di sana.

```typescript run
type Formatter = (n: number) => string;

const rupiah: Formatter = (n) => "Rp" + n.toLocaleString("id-ID");
const percent: Formatter = (n) => `${(n * 100).toFixed(0)}%`;

function showAll(values: number[], format: Formatter): string {
  return values.map(format).join(", ");
}
console.log(showAll([15000, 250000], rupiah));
console.log(showAll([0.25, 0.5], percent));
console.log([3, 1, 2].map((n) => n * 10));
```
```output
Rp15.000, Rp250.000
25%, 50%
[ 30, 10, 20 ]
```

## void dan never

Fungsi yang tidak mengembalikan apa pun bertipe kembali `void`. Fungsi yang tidak pernah kembali secara normal (selalu melempar error, atau loop selamanya) bertipe kembali `never`; pemeriksa lalu tahu bahwa kode setelah memanggilnya tidak bisa berjalan.

```typescript run
function log(message: string): void {
  console.log(`[log] ${message}`);
}
function fail(message: string): never {
  throw new Error(message);
}
function parsePort(text: string): number {
  const port = Number(text);
  if (!Number.isInteger(port) || port < 1 || port > 65535) fail(`bad port: ${text}`);
  return port;
}
log("starting");
console.log(parsePort("8080"));
console.log(parsePort("http"));
```
```output
[log] starting
8080
Error: bad port: http
```

## Overload

Kadang tipe hasil bergantung pada tipe argumen. **Signature overload** mendaftar kombinasi yang diizinkan di atas satu implementasi, dan pemanggil hanya melihat signature-signature itu.

```typescript run
function double(x: number): number;
function double(x: string): string;
function double(x: number | string): number | string {
  return typeof x === "number" ? x * 2 : x.repeat(2);
}
const a = double(21);     // number
const b = double("ha");   // string
console.log(a.toFixed(1), b.toUpperCase());
```
```output
42.0 HAHA
```

Sering kali parameter union atau generic (pelajaran 12) lebih sederhana daripada overload; pakai overload ketika pemanggil benar-benar diuntungkan oleh tipe hasil yang tepat.

## Closure

Sebuah fungsi tetap punya akses ke variabel di sekitarnya saat ia dibuat, bahkan setelah fungsi luarnya selesai. Begitulah penghitung di bawah menyimpan `count` miliknya sendiri.

```typescript run
function makeCounter(start = 0): { next: () => number; reset: () => void } {
  let count = start;
  return {
    next: () => ++count,
    reset: () => { count = start; },
  };
}
const a = makeCounter();
const b = makeCounter(100);
console.log(a.next(), a.next(), b.next(), a.next());
a.reset();
console.log(a.next(), b.next());
```
```output
1 2 101 3
1 102
```

<!-- quiz -->
1. Bagian mana dari fungsi yang biasanya butuh tipe eksplisit?
   - [x] Parameternya
   - [ ] Hanya nilai kembalinya
   - [ ] Tidak pernah ada
   > Tipe nilai kembali bisa disimpulkan; parameter tidak.
2. Apa tipe `p` di `function f(p?: string)`?
   - [ ] `string`
   - [x] `string | undefined`
   - [ ] `string | null`
   > Parameter opsional boleh tidak diberikan.
3. Tipe kembali apa yang cocok untuk fungsi yang selalu melempar error?
   - [ ] `void`
   - [x] `never`
   - [ ] `undefined`
   > Ia tidak pernah kembali secara normal.
4. Mengapa `[1, 2].map((n) => n * 2)` tidak butuh tipe pada `n`?
   - [ ] `n` bertipe `any`
   - [x] Tipenya berasal dari konteks: `map` pada `number[]`
   - [ ] Arrow function tidak bertipe
   > Ini disebut contextual typing.
<!-- /quiz -->
