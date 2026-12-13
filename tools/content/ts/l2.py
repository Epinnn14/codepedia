import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'typescript'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Printing with console.log, formatting numbers, reading lines with prompt() and dealing with string | null, and parsing input safely.',
   'Mencetak dengan console.log, memformat angka, membaca baris dengan prompt() dan menangani string | null, serta mengurai input dengan aman.'),
  20, [
  M('''
  ## Output

  `console.log` prints its arguments separated by spaces; objects and arrays are shown the way Node.js shows them. `console.error` writes to the error stream. For exact layouts build the string yourself with template literals, `padStart`/`padEnd` and `toFixed`.
  ''', '''
  ## Output

  `console.log` mencetak argumennya dipisah spasi; objek dan array ditampilkan seperti cara Node.js menampilkannya. `console.error` menulis ke aliran error. Untuk tata letak yang persis, bangun string-nya sendiri dengan template literal, `padStart`/`padEnd`, dan `toFixed`.
  '''),
  R('''
  const items: [string, number][] = [["Coffee", 18_000], ["Croissant", 22_500], ["Water", 5_000]];
  for (const [name, price] of items) {
    console.log(`${name.padEnd(10)}${price.toLocaleString("id-ID").padStart(8)}`);
  }
  const total = items.reduce((sum, [, price]) => sum + price, 0);
  console.log("-".repeat(18));
  console.log(`${"Total".padEnd(10)}${total.toLocaleString("id-ID").padStart(8)}`);
  console.log({ total, count: items.length });
  '''),
  M('''
  `toLocaleString("id-ID")` groups thousands with dots, the Indonesian way; `"en-US"` uses commas. `Intl.NumberFormat` does the same with more options, such as currency.

  ## Reading input

  On this page `prompt()` reads the next line of the program's input (the box under the editor), and returns `null` when there are no more lines. Its type is `string | null`, so TypeScript makes you handle the `null` case before using the text.
  ''', '''
  `toLocaleString("id-ID")` mengelompokkan ribuan dengan titik, cara Indonesia; `"en-US"` memakai koma. `Intl.NumberFormat` melakukan hal yang sama dengan lebih banyak pilihan, seperti mata uang.

  ## Membaca input

  Di halaman ini `prompt()` membaca baris berikutnya dari input program (kotak di bawah editor), dan mengembalikan `null` ketika tidak ada baris lagi. Tipenya `string | null`, sehingga TypeScript memaksamu menangani kasus `null` sebelum memakai teksnya.
  '''),
  R('''
  const name = prompt("Your name?");
  console.log(name.toUpperCase());
  ''', 'Sari\n'),
  R('''
  const name = prompt("Your name?") ?? "friend";
  const ageText = prompt("Your age?") ?? "";
  const age = Number(ageText);
  if (Number.isNaN(age)) {
    console.log(`Hi ${name}, "${ageText}" is not a number`);
  } else {
    console.log(`Hi ${name}, next year you will be ${age + 1}`);
  }
  ''', 'Sari\n24\n'),
  M('''
  When a question is passed, `prompt` prints it first, as a terminal program would (the answer itself comes from the input box, so it is not printed). In real programs: browsers have `prompt()` too (a dialog), while Node.js reads lines with the `readline` module, Deno also offers `prompt()`, and Bun reads `console` as an async iterator of lines.

  ## Reading until the input ends

  `while ((line = prompt()) !== null)` reads every line. Inside the loop `line` is a `string`, because the condition has ruled out `null`.
  ''', '''
  Ketika sebuah pertanyaan dioper, `prompt` mencetaknya lebih dulu, seperti program terminal (jawabannya sendiri berasal dari kotak input, jadi tidak ikut tercetak). Di program sungguhan: browser juga punya `prompt()` (sebuah dialog), sementara Node.js membaca baris dengan modul `readline`, Deno juga menyediakan `prompt()`, dan Bun membaca `console` sebagai async iterator berisi baris.

  ## Membaca sampai input habis

  `while ((line = prompt()) !== null)` membaca setiap baris. Di dalam loop `line` bertipe `string`, karena kondisinya sudah menyingkirkan `null`.
  '''),
  R('''
  let line: string | null;
  let count = 0;
  let sum = 0;
  while ((line = prompt()) !== null) {
    for (const word of line.split(" ")) {
      const n = Number(word);
      if (word !== "" && !Number.isNaN(n)) {
        sum += n;
        count++;
      }
    }
  }
  console.log(`${count} numbers, sum ${sum}, average ${count ? (sum / count).toFixed(2) : "-"}`);
  ''', '4 8 15\n16 23\nforty-two 42\n'),
  M('''
  ## Parsing a structured line

  Splitting and destructuring turn a line such as `Sari 85 92` into named values. Give the result a type so the rest of the program knows what it is working with.
  ''', '''
  ## Mengurai baris yang terstruktur

  Memecah dan destructuring mengubah baris seperti `Sari 85 92` menjadi nilai-nilai bernama. Beri tipe pada hasilnya agar bagian program lainnya tahu apa yang sedang dikerjakan.
  '''),
  R('''
  type Student = { name: string; scores: number[] };

  function parseStudent(line: string): Student {
    const [name, ...rest] = line.trim().split(/\\s+/);
    return { name, scores: rest.map(Number) };
  }

  const s = parseStudent(prompt() ?? "");
  const avg = s.scores.reduce((a, b) => a + b, 0) / s.scores.length;
  console.log(s);
  console.log(`${s.name}: ${avg.toFixed(1)}`);
  ''', 'Sari 85 92 78\n'),
], [
  Q(('What type does `prompt()` return on this page?', 'Tipe apa yang dikembalikan `prompt()` di halaman ini?'),
    [('`string`', '`string`'), ('`string | null`', '`string | null`'), ('`any`', '`any`')], 1,
    ('It returns `null` when the input has no more lines.', 'Ia mengembalikan `null` ketika input tidak punya baris lagi.')),
  Q(('Why does `prompt().toUpperCase()` fail to compile?', 'Mengapa `prompt().toUpperCase()` gagal dikompilasi?'),
    [('`toUpperCase` does not exist', '`toUpperCase` tidak ada'), ('The value may be `null`', 'Nilainya mungkin `null`'), ('`prompt` needs an argument', '`prompt` butuh argumen')], 1,
    ('Handle `null` first, for example with `?? ""`.', 'Tangani `null` lebih dulu, misalnya dengan `?? ""`.')),
  Q(('What does `(1234.5).toLocaleString("id-ID")` give?', 'Apa hasil `(1234.5).toLocaleString("id-ID")`?'),
    [('`1,234.5`', '`1,234.5`'), ('`1.234,5`', '`1.234,5`'), ('`1234.5`', '`1234.5`')], 1,
    ('Indonesian uses a dot for thousands and a comma for decimals.', 'Bahasa Indonesia memakai titik untuk ribuan dan koma untuk desimal.')),
  Q(('Inside `while ((line = prompt()) !== null) { … }`, what is the type of `line`?', 'Di dalam `while ((line = prompt()) !== null) { … }`, apa tipe `line`?'),
    [('`string | null`', '`string | null`'), ('`string`', '`string`'), ('`unknown`', '`unknown`')], 1,
    ('The condition narrows away `null`.', 'Kondisinya mempersempit dengan menyingkirkan `null`.')),
])

lesson(L, 'conditionals', ('Making decisions', 'Percabangan'),
  ('if and else, switch, narrowing union types with typeof, in and equality checks, discriminated unions, and exhaustiveness with never.',
   'if dan else, switch, mempersempit union type dengan typeof, in, dan pemeriksaan kesamaan, discriminated union, serta kelengkapan dengan never.'),
  25, [
  M('''
  ## if, else if, else

  Conditions work as in JavaScript: any value counts as true or false ("truthy" or "falsy"; `0`, `""`, `null`, `undefined` and `NaN` are falsy). The ternary `cond ? a : b` picks between two values.
  ''', '''
  ## if, else if, else

  Kondisi bekerja seperti di JavaScript: nilai apa pun dianggap benar atau salah ("truthy" atau "falsy"; `0`, `""`, `null`, `undefined`, dan `NaN` bernilai falsy). Ternary `kondisi ? a : b` memilih di antara dua nilai.
  '''),
  R('''
  function grade(score: number): string {
    if (score >= 85) return "A";
    else if (score >= 70) return "B";
    else if (score >= 55) return "C";
    return "D";
  }
  for (const s of [92, 70, 54]) console.log(s, grade(s), s >= 55 ? "pass" : "fail");
  '''),
  M('''
  ## Narrowing

  This is where TypeScript shines. When a value has a union type, a check inside `if` **narrows** it: in each branch the checker knows the more precise type, and lets you use only what that type has.

  - `typeof x === "string"` for primitives,
  - `x === null`, `x !== undefined` or just `if (x)` for missing values,
  - `"prop" in x` for objects with different properties,
  - `x instanceof Date` for class instances,
  - `Array.isArray(x)` for arrays.
  ''', '''
  ## Mempersempit tipe

  Di sinilah TypeScript bersinar. Ketika sebuah nilai bertipe union, pemeriksaan di dalam `if` **mempersempit** tipenya: di setiap cabang pemeriksa tahu tipe yang lebih tepat, dan hanya mengizinkan apa yang dimiliki tipe itu.

  - `typeof x === "string"` untuk tipe primitif,
  - `x === null`, `x !== undefined`, atau cukup `if (x)` untuk nilai yang tidak ada,
  - `"prop" in x` untuk objek dengan properti berbeda,
  - `x instanceof Date` untuk instance class,
  - `Array.isArray(x)` untuk array.
  '''),
  R('''
  function describe(value: string | number | string[] | null): string {
    if (value === null) return "nothing";
    if (typeof value === "number") return `number ${value.toFixed(1)}`;
    if (Array.isArray(value)) return `list of ${value.length}`;
    return `text "${value.toUpperCase()}"`;   // only string is left
  }
  console.log(describe(3), describe("hi"), describe(["a", "b"]), describe(null));
  '''),
  M('''
  ## Discriminated unions

  The most useful pattern: each member of a union has a common **tag** property with a different literal value. Checking the tag narrows the whole object.
  ''', '''
  ## Discriminated union

  Pola yang paling berguna: setiap anggota union punya properti **tag** yang sama dengan nilai literal berbeda. Memeriksa tag mempersempit seluruh objeknya.
  '''),
  R('''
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
  '''),
  M('''
  The function needs no final `return`: the checker sees that the `switch` covers every `kind`. Inside `case "circle"` only `radius` is available; `s.width` there would be an error.

  ## Exhaustiveness with never

  When a new member is added to the union later, you want every `switch` that handles it to complain. Assigning the leftover value to `never` does that: if any case is missing, the leftover is not `never` and the code stops compiling.
  ''', '''
  Fungsinya tidak butuh `return` di akhir: pemeriksa melihat bahwa `switch` mencakup setiap `kind`. Di dalam `case "circle"` hanya `radius` yang tersedia; `s.width` di sana akan menjadi error.

  ## Kelengkapan dengan never

  Ketika anggota baru ditambahkan ke union nanti, kamu ingin setiap `switch` yang menanganinya protes. Memberikan nilai sisa ke `never` melakukan hal itu: jika ada case yang terlewat, nilai sisanya bukan `never` dan kodenya berhenti terkompilasi.
  '''),
  R('''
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
  '''),
  M('''
  The error names the missing case, `"archived"`. Add `case "archived": return "Archived";` and it compiles.

  ## switch with ranges

  `switch` compares with `===`, so it suits fixed values. For ranges use `if`/`else if`, or the `switch (true)` idiom, which TypeScript also narrows.
  ''', '''
  Error-nya menyebut case yang terlewat, `"archived"`. Tambahkan `case "archived": return "Archived";` dan kodenya terkompilasi.

  ## switch dengan rentang

  `switch` membandingkan dengan `===`, jadi cocok untuk nilai tetap. Untuk rentang, pakai `if`/`else if`, atau idiom `switch (true)`, yang juga dipersempit oleh TypeScript.
  '''),
  R('''
  function bmiClass(bmi: number): string {
    switch (true) {
      case bmi < 18.5: return "underweight";
      case bmi < 25: return "normal";
      case bmi < 30: return "overweight";
      default: return "obese";
    }
  }
  console.log([17.2, 22, 27.5, 31].map(bmiClass));
  '''),
], [
  Q(('After `if (typeof x === "number") return;`, what is left of `x: string | number`?', 'Setelah `if (typeof x === "number") return;`, apa yang tersisa dari `x: string | number`?'),
    [('`string | number`', '`string | number`'), ('`string`', '`string`'), ('`never`', '`never`')], 1,
    ('The number case returned, so only string remains.', 'Kasus number sudah return, jadi hanya string yang tersisa.')),
  Q(('What makes a union "discriminated"?', 'Apa yang membuat sebuah union "discriminated"?'),
    [('Every member has a common property with a different literal value', 'Setiap anggota punya properti yang sama dengan nilai literal berbeda'), ('It has more than two members', 'Punya lebih dari dua anggota'), ('It uses classes', 'Memakai class')], 0,
    ('Checking that tag narrows the object.', 'Memeriksa tag itu mempersempit objeknya.')),
  Q(('Why assign the leftover value to `never` in a `default` branch?', 'Mengapa memberikan nilai sisa ke `never` di cabang `default`?'),
    [('To make it faster', 'Agar lebih cepat'), ('So a forgotten case becomes a compile error', 'Agar case yang terlupa menjadi error kompilasi'), ('It is required by `switch`', 'Diwajibkan oleh `switch`')], 1,
    ('Only an empty leftover fits `never`.', 'Hanya sisa yang kosong yang cocok dengan `never`.')),
  Q(('Which check narrows an object union by property name?', 'Pemeriksaan mana yang mempersempit union objek berdasarkan nama properti?'),
    [('`"radius" in s`', '`"radius" in s`'), ('`typeof s === "radius"`', '`typeof s === "radius"`'), ('`s instanceof radius`', '`s instanceof radius`')], 0,
    ('`in` checks whether the property exists.', '`in` memeriksa apakah propertinya ada.')),
])

lesson(L, 'loops', ('Loops', 'Perulangan'),
  ('for, for…of, while and do…while, break and continue, labels, and iterating arrays, strings, maps and object entries with types intact.',
   'for, for…of, while dan do…while, break dan continue, label, serta mengiterasi array, string, map, dan entri objek dengan tipe tetap terjaga.'),
  20, [
  M('''
  ## Counting loops

  The classic `for (init; condition; step)` loop counts. `let i` is a `number`, scoped to the loop.
  ''', '''
  ## Loop menghitung

  Loop klasik `for (awal; kondisi; langkah)` menghitung. `let i` bertipe `number`, dengan cakupan hanya di dalam loop.
  '''),
  R('''
  for (let i = 1; i <= 5; i++) {
    console.log(`${i} x 7 = ${i * 7}`);
  }
  const evens: number[] = [];
  for (let i = 10; i > 0; i -= 2) evens.push(i);
  console.log(evens);
  '''),
  M('''
  ## for…of

  `for (const x of items)` visits every element; the element type comes from the array, so `x` here is a `string` without any annotation. Use `entries()` when you also need the index.
  ''', '''
  ## for…of

  `for (const x of items)` mengunjungi setiap elemen; tipe elemennya berasal dari array, jadi `x` di sini bertipe `string` tanpa anotasi apa pun. Pakai `entries()` jika kamu juga butuh indeksnya.
  '''),
  R('''
  const fruits = ["mango", "salak", "durian"];
  for (const fruit of fruits) console.log(fruit.toUpperCase());
  for (const [i, fruit] of fruits.entries()) console.log(i + 1, fruit);
  for (const ch of "Hai!") console.log(ch);
  '''),
  M('''
  ## Objects and maps

  `Object.entries(obj)` gives `[key, value]` pairs. With a `Map`, iterate it directly. Note that `for…in` loops over keys as strings and also visits inherited keys; prefer `Object.entries` or `Object.keys`.
  ''', '''
  ## Objek dan map

  `Object.entries(obj)` menghasilkan pasangan `[kunci, nilai]`. Untuk `Map`, iterasi langsung. Perhatikan bahwa `for…in` mengulang kunci sebagai string dan juga mengunjungi kunci warisan; utamakan `Object.entries` atau `Object.keys`.
  '''),
  R('''
  const stock: Record<string, number> = { rice: 25, salt: 4, coffee: 7 };
  for (const [item, qty] of Object.entries(stock)) {
    console.log(item.padEnd(8), qty);
  }
  const prices = new Map<string, number>([["tea", 5000], ["milk", 8000]]);
  for (const [item, price] of prices) console.log(`${item}: ${price}`);
  '''),
  M('''
  `Record<string, number>` is "an object whose keys are strings and values are numbers" (lesson 10 covers it).

  ## while and do…while

  `while` repeats while its condition holds and may run zero times. `do…while` runs the body first, so it runs at least once.
  ''', '''
  `Record<string, number>` berarti "objek dengan kunci string dan nilai number" (dibahas di pelajaran 10).

  ## while dan do…while

  `while` mengulang selama kondisinya terpenuhi dan bisa saja berjalan nol kali. `do…while` menjalankan isinya lebih dulu, jadi berjalan minimal sekali.
  '''),
  R('''
  let n = 27;
  let steps = 0;
  while (n !== 1) {
    n = n % 2 === 0 ? n / 2 : 3 * n + 1;
    steps++;
  }
  console.log("Collatz steps for 27:", steps);

  let tries = 0;
  do {
    tries++;
  } while (tries < 0);
  console.log("do…while ran", tries, "time");
  '''),
  M('''
  ## break, continue and labels

  `break` leaves the loop, `continue` skips to the next round. A **label** (`outer:`) lets `break` or `continue` act on an outer loop from inside an inner one.
  ''', '''
  ## break, continue, dan label

  `break` keluar dari loop, `continue` melompat ke putaran berikutnya. **Label** (`outer:`) memungkinkan `break` atau `continue` bekerja pada loop luar dari dalam loop dalam.
  '''),
  R('''
  const grid = [
    [3, 8, 1],
    [9, -2, 7],
    [4, 6, 5],
  ];
  let found: [number, number] | null = null;
  outer: for (const [r, row] of grid.entries()) {
    for (const [c, value] of row.entries()) {
      if (value < 0) {
        found = [r, c];
        break outer;
      }
    }
  }
  console.log("first negative at", found);

  for (let i = 1; i <= 10; i++) {
    if (i % 3 !== 0) continue;
    console.log(i);
  }
  '''),
  M('''
  ## Loops or array methods?

  For transforming or filtering arrays, `map`, `filter` and `reduce` (lesson 16) are usually clearer than a loop, and the checker infers their result types. Use loops when you need `break`, several results at once, or step-by-step state.
  ''', '''
  ## Loop atau method array?

  Untuk mengubah atau menyaring array, `map`, `filter`, dan `reduce` (pelajaran 16) biasanya lebih jelas daripada loop, dan pemeriksa menyimpulkan tipe hasilnya. Pakai loop ketika kamu butuh `break`, beberapa hasil sekaligus, atau keadaan yang berubah langkah demi langkah.
  '''),
], [
  Q(('In `for (const fruit of ["mango", "salak"])`, what type is `fruit`?', 'Di `for (const fruit of ["mango", "salak"])`, apa tipe `fruit`?'),
    [('`any`', '`any`'), ('`string`', '`string`'), ('`string[]`', '`string[]`')], 1,
    ('The element type comes from the array.', 'Tipe elemennya berasal dari array.')),
  Q(('Which loop always runs its body at least once?', 'Loop mana yang selalu menjalankan isinya minimal sekali?'),
    [('`while`', '`while`'), ('`do…while`', '`do…while`'), ('`for…of`', '`for…of`')], 1,
    ('The condition is checked after the body.', 'Kondisinya diperiksa setelah isinya.')),
  Q(('How do you leave two nested loops at once?', 'Bagaimana keluar dari dua loop bersarang sekaligus?'),
    [('`break break`', '`break break`'), ('A label on the outer loop and `break label`', 'Label di loop luar dan `break label`'), ('`return` is the only way', 'Hanya bisa dengan `return`')], 1,
    ('Labels name a loop for `break` and `continue`.', 'Label menamai loop untuk `break` dan `continue`.')),
  Q(('Why prefer `Object.entries` over `for…in`?', 'Mengapa memilih `Object.entries` daripada `for…in`?'),
    [('It gives typed `[key, value]` pairs and skips inherited keys', 'Ia memberi pasangan `[kunci, nilai]` bertipe dan melewati kunci warisan'), ('`for…in` does not exist in TypeScript', '`for…in` tidak ada di TypeScript'), ('It is the only way to get keys', 'Itu satu-satunya cara mendapat kunci')], 0,
    ('`for…in` also walks the prototype chain.', '`for…in` juga menelusuri rantai prototype.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Parameter and return types, optional and default parameters, rest parameters, arrow functions, function types, overloads and closures.',
   'Tipe parameter dan nilai kembali, parameter opsional dan bawaan, rest parameter, arrow function, tipe fungsi, overload, dan closure.'),
  25, [
  M('''
  ## Typing a function

  Parameters need types (TypeScript cannot guess what callers will pass). The return type is inferred, but writing it documents the intent and catches a wrong `return` inside the function.
  ''', '''
  ## Memberi tipe pada fungsi

  Parameter butuh tipe (TypeScript tidak bisa menebak apa yang akan dioper pemanggil). Tipe nilai kembali disimpulkan, tetapi menuliskannya mendokumentasikan maksud dan menangkap `return` yang salah di dalam fungsi.
  '''),
  D('call-stack'),
  R('''
  function bmi(weightKg: number, heightM: number): number {
    return weightKg / heightM ** 2;
  }
  console.log(bmi(60, 1.65).toFixed(1));
  '''),
  M('''
  Calls are checked against the parameter types, so passing text where a number belongs is caught before running:
  ''', '''
  Pemanggilan diperiksa terhadap tipe parameter, jadi mengoper teks di tempat angka akan tertangkap sebelum berjalan:
  '''),
  R('''
  function bmi(weightKg: number, heightM: number): number {
    return weightKg / heightM ** 2;
  }
  console.log(bmi("60", 1.65));
  '''),
  M('''
  ## Optional, default and rest parameters

  `name?: T` makes a parameter optional (its type includes `undefined`). `name = value` gives a default, and the type is inferred from it. `...rest: T[]` collects the remaining arguments into an array.
  ''', '''
  ## Parameter opsional, bawaan, dan rest

  `nama?: T` membuat parameter opsional (tipenya mencakup `undefined`). `nama = nilai` memberi nilai bawaan, dan tipenya disimpulkan dari nilai itu. `...rest: T[]` mengumpulkan sisa argumen ke dalam array.
  '''),
  R('''
  function greet(name: string, greeting = "Hello", punctuation?: string): string {
    return `${greeting}, ${name}${punctuation ?? "!"}`;
  }
  function total(...prices: number[]): number {
    return prices.reduce((sum, p) => sum + p, 0);
  }
  console.log(greet("Sari"), greet("Budi", "Hi"), greet("Cici", "Hey", "?"));
  console.log(total(), total(5000, 12_500, 2500));
  '''),
  M('''
  ## Arrow functions and function types

  `(a: number) => a * 2` is an arrow function. The same arrow notation, written as a type, describes a function: `(n: number) => string`. When a function is passed as an argument, its parameters get their types from the context, so no annotations are needed there.
  ''', '''
  ## Arrow function dan tipe fungsi

  `(a: number) => a * 2` adalah arrow function. Notasi panah yang sama, ditulis sebagai tipe, menggambarkan sebuah fungsi: `(n: number) => string`. Ketika fungsi dioper sebagai argumen, parameternya mendapat tipe dari konteksnya, jadi tidak perlu anotasi di sana.
  '''),
  R('''
  type Formatter = (n: number) => string;

  const rupiah: Formatter = (n) => "Rp" + n.toLocaleString("id-ID");
  const percent: Formatter = (n) => `${(n * 100).toFixed(0)}%`;

  function showAll(values: number[], format: Formatter): string {
    return values.map(format).join(", ");
  }
  console.log(showAll([15000, 250000], rupiah));
  console.log(showAll([0.25, 0.5], percent));
  console.log([3, 1, 2].map((n) => n * 10));
  '''),
  M('''
  ## void and never

  A function that returns nothing has return type `void`. A function that never returns normally (it always throws, or loops forever) has return type `never`; the checker then knows that code after a call to it cannot run.
  ''', '''
  ## void dan never

  Fungsi yang tidak mengembalikan apa pun bertipe kembali `void`. Fungsi yang tidak pernah kembali secara normal (selalu melempar error, atau loop selamanya) bertipe kembali `never`; pemeriksa lalu tahu bahwa kode setelah memanggilnya tidak bisa berjalan.
  '''),
  R('''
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
  '''),
  M('''
  ## Overloads

  Sometimes the result type depends on the argument type. **Overload signatures** list the allowed combinations above one implementation, and callers see only the signatures.
  ''', '''
  ## Overload

  Kadang tipe hasil bergantung pada tipe argumen. **Signature overload** mendaftar kombinasi yang diizinkan di atas satu implementasi, dan pemanggil hanya melihat signature-signature itu.
  '''),
  R('''
  function double(x: number): number;
  function double(x: string): string;
  function double(x: number | string): number | string {
    return typeof x === "number" ? x * 2 : x.repeat(2);
  }
  const a = double(21);     // number
  const b = double("ha");   // string
  console.log(a.toFixed(1), b.toUpperCase());
  '''),
  M('''
  Often a union parameter or a generic (lesson 12) is simpler than overloads; use them when callers really benefit from the precise result type.

  ## Closures

  A function keeps access to the variables around it when it was created, even after the outer function has returned. That is how the counter below keeps its own `count`.
  ''', '''
  Sering kali parameter union atau generic (pelajaran 12) lebih sederhana daripada overload; pakai overload ketika pemanggil benar-benar diuntungkan oleh tipe hasil yang tepat.

  ## Closure

  Sebuah fungsi tetap punya akses ke variabel di sekitarnya saat ia dibuat, bahkan setelah fungsi luarnya selesai. Begitulah penghitung di bawah menyimpan `count` miliknya sendiri.
  '''),
  R('''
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
  '''),
], [
  Q(('Which part of a function usually needs an explicit type?', 'Bagian mana dari fungsi yang biasanya butuh tipe eksplisit?'),
    [('The parameters', 'Parameternya'), ('The return value only', 'Hanya nilai kembalinya'), ('Nothing ever', 'Tidak pernah ada')], 0,
    ('The return type can be inferred; parameters cannot.', 'Tipe nilai kembali bisa disimpulkan; parameter tidak.')),
  Q(('What is the type of `p` in `function f(p?: string)`?', 'Apa tipe `p` di `function f(p?: string)`?'),
    [('`string`', '`string`'), ('`string | undefined`', '`string | undefined`'), ('`string | null`', '`string | null`')], 1,
    ('An optional parameter may be left out.', 'Parameter opsional boleh tidak diberikan.')),
  Q(('What return type fits a function that always throws?', 'Tipe kembali apa yang cocok untuk fungsi yang selalu melempar error?'),
    [('`void`', '`void`'), ('`never`', '`never`'), ('`undefined`', '`undefined`')], 1,
    ('It never returns normally.', 'Ia tidak pernah kembali secara normal.')),
  Q(('Why does `[1, 2].map((n) => n * 2)` need no type on `n`?', 'Mengapa `[1, 2].map((n) => n * 2)` tidak butuh tipe pada `n`?'),
    [('`n` is `any`', '`n` bertipe `any`'), ('Its type comes from the context: `map` on a `number[]`', 'Tipenya berasal dari konteks: `map` pada `number[]`'), ('Arrow functions are untyped', 'Arrow function tidak bertipe')], 1,
    ('This is called contextual typing.', 'Ini disebut contextual typing.')),
])
