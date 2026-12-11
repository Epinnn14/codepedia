---
title: String dan teks
level: beginner
minutes: 20
summary: Template literal, method string yang paling berguna, Unicode, dan template literal type yang menggambarkan bentuk sebuah string.
---

## Menulis string

Tanda kutip tunggal, ganda, dan backtick semuanya membuat `string`. Backtick (template literal) bisa terdiri dari beberapa baris dan menyisipkan nilai dengan `${…}`. String tidak bisa diubah: setiap method mengembalikan string baru.

```typescript run
const name = "Sari";
const items: number = 3;
const line: string = `${name} bought ${items} item${items === 1 ? "" : "s"}`;
console.log(line, line.length);
console.log(line[0], line.at(-1), line.toUpperCase());
```
```output
Sari bought 3 items 19
S s SARI BOUGHT 3 ITEMS
```

## Method yang berguna

| Method | Fungsinya |
| --- | --- |
| `trim()`, `trimStart()`, `trimEnd()` | membuang spasi di sekelilingnya |
| `toLowerCase()`, `toUpperCase()` | mengubah huruf besar kecil |
| `includes(s)`, `startsWith(s)`, `endsWith(s)` | menguji keberadaan potongan teks |
| `indexOf(s)` | posisi `s`, atau `-1` |
| `slice(start, end)` | sebagian string; posisi negatif dihitung dari belakang |
| `split(sep)`, `array.join(sep)` | teks menjadi array dan sebaliknya |
| `replace(a, b)`, `replaceAll(a, b)` | mengganti teks |
| `padStart(n, c)`, `padEnd(n, c)` | menambah isi sampai lebar tertentu |
| `repeat(n)` | mengulang teks |

Pemeriksa tahu parameter dan hasil setiap method, sehingga `"a,b".split(",")` bertipe `string[]` dan nama method yang salah ketik tertangkap sebelum berjalan.

```typescript run
const raw = "  Nasi Goreng, Mie Ayam, Sate  ";
const menu: string[] = raw.trim().split(", ");
console.log(menu);
console.log(menu.join(" | "));
console.log(raw.includes("Sate"), raw.trim().slice(0, 4), raw.trim().slice(-4));
console.log("7".padStart(3, "0"), "ab".repeat(3), "a-b-c".replaceAll("-", "/"));
```
```output
[ 'Nasi Goreng', 'Mie Ayam', 'Sate' ]
Nasi Goreng | Mie Ayam | Sate
true Nasi Sate
007 ababab a/b/c
```

```typescript run
const city = "Bandung";
console.log(city.toUppercase());
```
```output
main.ts:2:18 - error TS2551: Property 'toUppercase' does not exist on type '"Bandung"'. Did you mean 'toUpperCase'?
```

Error-nya bahkan menyarankan nama yang benar (`toUpperCase`).

## Membandingkan dan mengurutkan teks

`===` membandingkan secara persis. Untuk urutan yang wajar bagi manusia, pakai `a.localeCompare(b)`, yang mengembalikan angka negatif, nol, atau positif dan menangani huruf besar kecil serta aksen dengan masuk akal. Berikan locale seperti `"id"` jika bahasanya penting.

```typescript run
const names = ["budi", "Ana", "Zaki", "élodie"];
console.log(names.toSorted());
console.log(names.toSorted((a, b) => a.localeCompare(b)));
console.log("a".localeCompare("B"), "same" === "same");
```
```output
[ 'Ana', 'Zaki', 'budi', 'élodie' ]
[ 'Ana', 'budi', 'élodie', 'Zaki' ]
-1 true
```

## Unicode

String JavaScript adalah rangkaian unit kode UTF-16. Sebagian besar karakter memakai satu unit, tetapi emoji dan beberapa karakter lain memakai dua, sehingga `length` bisa mengejutkan. Sebar string-nya (`[...teks]`) untuk menghitung karakter menurut code point.

## Template literal type

Tipe juga bisa menggambarkan **bentuk** sebuah string. Template literal type seperti `` `#${string}` `` menerima string apa pun yang diawali `#`, dan union di dalamnya diperluas menjadi setiap kombinasi.

```typescript run
const word = "kopi🍵";
console.log(word.length, [...word].length);

type Tag = `#${string}`;
type Size = "s" | "m";
type Variant = `${Size}-${"red" | "blue"}`;   // "s-red" | "s-blue" | "m-red" | "m-blue"

const tag: Tag = "#home";
const variant: Variant = "m-blue";
console.log(tag, variant);
```
```output
6 5
#home m-blue
```

<!-- quiz -->
1. Apa hasil `"Nasi Goreng".slice(-6)`?
   - [ ] `"Nasi G"`
   - [x] `"Goreng"`
   - [ ] `" Goreng"`
   > Posisi negatif dihitung dari belakang.
2. Apa tipe `"a,b".split(",")`?
   - [ ] `string`
   - [x] `string[]`
   - [ ] `any[]`
   > Pustaka standar mendeklarasikan tipe hasil setiap method.
3. Mana yang mengurutkan nama seperti yang diharapkan orang?
   - [ ] `names.sort()`
   - [x] `names.sort((a, b) => a.localeCompare(b))`
   - [ ] `names.reverse()`
   > Pengurutan bawaan membandingkan kode UTF-16, sehingga huruf kapital lebih dulu.
4. Nilai mana yang cocok dengan tipe `` `#${string}` ``?
   - [ ] `"home"`
   - [x] `"#home"`
   - [ ] `42`
   > Harus string yang diawali `#`.
<!-- /quiz -->
