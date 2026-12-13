import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'javascript'

lesson(L, 'input-output', ('Input and output', 'Input dan output'),
  ('Reading input with prompt() here and readline in Node.js, parsing numbers, formatting output with toFixed, padStart and Intl, and console helpers.',
   'Membaca input dengan prompt() di sini dan readline di Node.js, mengurai angka, memformat output dengan toFixed, padStart, dan Intl, serta fungsi bantu console.'),
  25, [
  M('''
  ## Reading input on this page

  JavaScript has no single standard way to read typed input: browsers have `prompt()`, Node.js reads `process.stdin`. On codepedia, `prompt()` returns the **next line** of the input box (or `null` when there are no lines left), so the same code works for every example and exam. Values arrive as strings.
  ''', '''
  ## Membaca input di halaman ini

  JavaScript tidak punya satu cara standar untuk membaca input yang diketik: browser punya `prompt()`, Node.js membaca `process.stdin`. Di codepedia, `prompt()` mengembalikan **baris berikutnya** dari kotak input (atau `null` jika baris sudah habis), sehingga kode yang sama berlaku untuk setiap contoh dan ujian. Nilainya datang sebagai string.
  '''),
  R(('''
  const name = prompt();
  const age = Number(prompt());
  console.log(`Hello ${name}! Next year you will be ${age + 1}.`);
  ''', '''
  const name = prompt();
  const age = Number(prompt());
  console.log(`Halo ${name}! Tahun depan umurmu ${age + 1}.`);
  '''), stdin='Sari\n19\n'),
  M('''
  ## Several values on one line, and every line

  `split` breaks a line into pieces and `map(Number)` converts them. To read until the input ends, loop while `prompt()` is not `null`.
  ''', '''
  ## Beberapa nilai dalam satu baris, dan setiap baris

  `split` memecah satu baris menjadi potongan dan `map(Number)` mengonversinya. Untuk membaca sampai input habis, lakukan loop selama `prompt()` tidak `null`.
  '''),
  R('''
  const [a, b, c] = prompt().split(" ").map(Number);
  console.log(a + b + c);
  let line;
  let total = 0;
  while ((line = prompt()) !== null) {
    total += Number(line);
  }
  console.log("sum of the rest:", total);
  ''', stdin='3 8 1\n10\n20\n30\n'),
  M('''
  ## In Node.js

  Outside the browser you read the standard input stream. For small programs, read it all at once; for line-by-line work, use the `readline` module.
  ''', '''
  ## Di Node.js

  Di luar browser kamu membaca aliran input standar. Untuk program kecil, baca semuanya sekaligus; untuk memproses baris demi baris, pakai modul `readline`.
  '''),
  S('''
  // all input at once (Node.js)
  import { readFileSync } from "node:fs";
  const lines = readFileSync(0, "utf8").trim().split("\\n");

  // line by line (Node.js)
  import * as readline from "node:readline/promises";
  const rl = readline.createInterface({ input: process.stdin });
  for await (const line of rl) {
    console.log(line.toUpperCase());
  }
  '''),
  M('''
  ## Formatting numbers

  `toFixed(n)` rounds to `n` decimals for display and returns a string. `Intl.NumberFormat` (and `toLocaleString`) adds thousands separators and currency in any language. `padStart` and `padEnd` line up columns.
  ''', '''
  ## Memformat angka

  `toFixed(n)` membulatkan ke `n` desimal untuk tampilan dan mengembalikan string. `Intl.NumberFormat` (dan `toLocaleString`) menambahkan pemisah ribuan dan mata uang dalam bahasa apa pun. `padStart` dan `padEnd` meratakan kolom.
  '''),
  R(('''
  const items = [["tea", 4500], ["bread", 12000], ["coffee", 18000]];
  const rupiah = new Intl.NumberFormat("id-ID", { style: "currency", currency: "IDR", maximumFractionDigits: 0 });
  for (const [name, price] of items) {
    console.log(name.padEnd(8) + String(price).padStart(7));
  }
  const total = items.reduce((sum, [, price]) => sum + price, 0);
  console.log("-".repeat(15));
  console.log("TOTAL".padEnd(8) + String(total).padStart(7));
  console.log(rupiah.format(total), (total / 3).toFixed(2), (0.257).toLocaleString("en-US", { style: "percent", minimumFractionDigits: 1 }));
  ''', '''
  const items = [["teh", 4500], ["roti", 12000], ["kopi", 18000]];
  const rupiah = new Intl.NumberFormat("id-ID", { style: "currency", currency: "IDR", maximumFractionDigits: 0 });
  for (const [name, price] of items) {
    console.log(name.padEnd(8) + String(price).padStart(7));
  }
  const total = items.reduce((sum, [, price]) => sum + price, 0);
  console.log("-".repeat(15));
  console.log("TOTAL".padEnd(8) + String(total).padStart(7));
  console.log(rupiah.format(total), (total / 3).toFixed(2), (0.257).toLocaleString("en-US", { style: "percent", minimumFractionDigits: 1 }));
  ''')),
  M('''
  ## More of console

  `console.error` writes to the error stream, `console.table` and `console.dir` show structures, and `console.group` indents related lines. In a browser, the developer tools show these with extra formatting. Here the error stream is shown after the normal output, so the warning appears last.
  ''', '''
  ## Lebih jauh dengan console

  `console.error` menulis ke aliran error, `console.table` dan `console.dir` menampilkan struktur, dan `console.group` mengindentasi baris yang berkaitan. Di browser, developer tools menampilkannya dengan format tambahan. Di sini aliran error ditampilkan setelah output biasa, sehingga peringatannya muncul paling akhir.
  '''),
  R('''
  console.group("order 17");
  console.log("2 items");
  console.log("paid");
  console.groupEnd();
  console.error("warning: stock low");
  console.log({ id: 17, items: ["tea", "bread"], paid: true });
  '''),
], [
  Q(('On codepedia, what does `prompt()` return when the input has no lines left?', 'Di codepedia, apa yang dikembalikan `prompt()` ketika input sudah tidak punya baris lagi?'),
    [('An empty string', 'String kosong'), ('`null`', '`null`'), ('It throws an error', 'Melempar error')], 1,
    ('Loop with `while ((line = prompt()) !== null)` to read everything.', 'Lakukan loop dengan `while ((line = prompt()) !== null)` untuk membaca semuanya.')),
  Q(('What type is `(2.5).toFixed(1)`?', 'Apa tipe `(2.5).toFixed(1)`?'),
    [('number', 'number'), ('string', 'string'), ('bigint', 'bigint')], 1,
    ('`toFixed` is for display and returns a string.', '`toFixed` untuk tampilan dan mengembalikan string.')),
  Q(('How do you convert the line `"3 8 1"` into numbers?', 'Bagaimana mengubah baris `"3 8 1"` menjadi angka?'),
    [('`Number("3 8 1")`', '`Number("3 8 1")`'), ('`"3 8 1".split(" ").map(Number)`', '`"3 8 1".split(" ").map(Number)`'), ('`parseInt("3 8 1")`', '`parseInt("3 8 1")`')], 1,
    ('`Number` on the whole line gives `NaN`; `parseInt` stops at the first space and gives only 3.', '`Number` pada seluruh baris menghasilkan `NaN`; `parseInt` berhenti di spasi pertama dan hanya memberi 3.')),
  Q(('Which call right-aligns `42` in 6 characters?', 'Panggilan mana yang meratakan `42` ke kanan dalam 6 karakter?'),
    [('`String(42).padEnd(6)`', '`String(42).padEnd(6)`'), ('`String(42).padStart(6)`', '`String(42).padStart(6)`'), ('`(42).toFixed(6)`', '`(42).toFixed(6)`')], 1,
    ('`padStart` adds spaces on the left; `padEnd` on the right.', '`padStart` menambah spasi di kiri; `padEnd` di kanan.')),
])

lesson(L, 'conditionals', ('Making decisions', 'Percabangan'),
  ('if and else, truthy and falsy values, switch and its fall-through, the ternary, and replacing long chains with lookup objects.',
   'if dan else, nilai truthy dan falsy, switch beserta fall-through-nya, operator ternary, dan mengganti rangkaian panjang dengan objek pencarian.'),
  20, [
  M('''
  ## if, else if, else

  Conditions go in brackets, blocks in braces. Only the first true branch runs.
  ''', '''
  ## if, else if, else

  Kondisi ditulis di dalam kurung, blok di dalam kurung kurawal. Hanya cabang pertama yang benar yang dijalankan.
  '''),
  R('''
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
  ''', stdin='72\n'),
  M('''
  ## Truthy and falsy

  An `if` accepts any value. Exactly these are **falsy**: `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined` and `NaN`. Everything else is truthy, including `"0"`, `"false"`, `[]` and `{}`.
  ''', '''
  ## Truthy dan falsy

  `if` menerima nilai apa pun. Tepatnya nilai-nilai ini bersifat **falsy**: `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, dan `NaN`. Semua yang lain truthy, termasuk `"0"`, `"false"`, `[]`, dan `{}`.
  '''),
  R('''
  const samples = [["0", 0], ['""', ""], ['"0"', "0"], ["[]", []], ["null", null], ['"text"', "text"], ["NaN", NaN], ["{}", {}]];
  for (const [label, value] of samples) {
    console.log(label.padEnd(7), value ? "truthy" : "falsy");
  }
  const cart = [];
  if (cart.length === 0) console.log("cart is empty");
  if (!cart) console.log("never printed: an empty array is truthy");
  '''),
  M('''
  Check what you mean: an empty array is truthy, so test `cart.length === 0`, not `!cart`.

  ## switch

  `switch` compares one value with several cases using `===`. Each case needs a `break`, otherwise execution **falls through** into the next case. That is occasionally useful for grouping cases, and a classic bug when forgotten.
  ''', '''
  Periksa maksudmu: array kosong bersifat truthy, jadi uji `cart.length === 0`, bukan `!cart`.

  ## switch

  `switch` membandingkan satu nilai dengan beberapa case memakai `===`. Setiap case butuh `break`, jika tidak eksekusi **jatuh** ke case berikutnya (fall-through). Kadang berguna untuk mengelompokkan case, dan menjadi bug klasik ketika lupa.
  '''),
  R('''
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
  '''),
  M('''
  Inside a function, `return` leaves the `switch` too, so no `break` is needed there.

  ## The ternary and lookup objects

  `cond ? a : b` chooses between two values in an expression. When you map many fixed values to results, an object is shorter and easier to extend than a long `if` or `switch`.
  ''', '''
  Di dalam fungsi, `return` juga keluar dari `switch`, jadi tidak perlu `break` di sana.

  ## Ternary dan objek pencarian

  `kondisi ? a : b` memilih di antara dua nilai di dalam sebuah ekspresi. Ketika kamu memetakan banyak nilai tetap ke hasil, objek lebih ringkas dan lebih mudah ditambah daripada `if` atau `switch` yang panjang.
  '''),
  R('''
  const stock = 3;
  console.log(stock > 0 ? `${stock} left` : "sold out");
  const shipping = { jakarta: 10000, bandung: 15000, medan: 25000 };
  for (const city of ["bandung", "papua"]) {
    const cost = shipping[city] ?? 50000;
    console.log(city, cost);
  }
  '''),
], [
  Q(('Which of these values is truthy?', 'Nilai mana yang truthy?'),
    [('`0`', '`0`'), ('`""`', '`""`'), ('`[]`', '`[]`')], 2,
    ('Every object, including an empty array, is truthy.', 'Setiap objek, termasuk array kosong, bersifat truthy.')),
  Q(('What happens in a `switch` case without `break` or `return`?', 'Apa yang terjadi pada case `switch` tanpa `break` atau `return`?'),
    [('Nothing else runs', 'Tidak ada lagi yang berjalan'), ('Execution continues into the next case', 'Eksekusi berlanjut ke case berikutnya'), ('A syntax error', 'Error sintaks')], 1,
    ('This fall-through groups cases on purpose, or causes bugs by accident.', 'Fall-through ini sengaja dipakai untuk mengelompokkan case, atau menimbulkan bug jika tidak sengaja.')),
  Q(('How does `switch` compare values?', 'Bagaimana `switch` membandingkan nilai?'),
    [('With `==`', 'Dengan `==`'), ('With `===`', 'Dengan `===`'), ('By converting both to strings', 'Dengan mengubah keduanya menjadi string')], 1,
    ('`switch (x)` with `case "1":` does not match the number 1.', '`switch (x)` dengan `case "1":` tidak cocok dengan angka 1.')),
  Q(('What does `shipping[city] ?? 50000` do for a city not in the object?', 'Apa yang dilakukan `shipping[city] ?? 50000` untuk kota yang tidak ada di objek?'),
    [('Throws an error', 'Melempar error'), ('Gives 50000, because the lookup is `undefined`', 'Memberi 50000, karena hasil pencariannya `undefined`'), ('Adds the city to the object', 'Menambahkan kota ke objek')], 1,
    ('A missing property is `undefined`, which `??` replaces with the default.', 'Properti yang tidak ada bernilai `undefined`, yang diganti `??` dengan nilai bawaan.')),
])

lesson(L, 'loops', ('Loops', 'Perulangan'),
  ('for, while and do…while, for…of over values, for…in over keys, break and continue, labels, and forEach.',
   'for, while, dan do…while, for…of atas nilai, for…in atas kunci, break dan continue, label, dan forEach.'),
  25, [
  M('''
  ## The counting for

  The classic `for` has three parts: setup, condition and step. Declare the counter with `let` so each round gets its own copy (this matters for closures, lesson 16).
  ''', '''
  ## for untuk menghitung

  `for` klasik punya tiga bagian: persiapan, kondisi, dan langkah. Deklarasikan penghitung dengan `let` agar setiap putaran punya salinannya sendiri (penting untuk closure, pelajaran 16).
  '''),
  R('''
  for (let i = 1; i <= 5; i++) {
    console.log(i, "squared is", i * i);
  }
  for (let i = 10; i > 0; i -= 3) console.log("countdown", i);
  '''),
  M('''
  ## for…of and for…in

  `for…of` walks the **values** of anything iterable: arrays, strings, maps, sets. `for…in` walks the **keys** of an object (as strings). Do not use `for…in` on arrays: it gives indexes as strings and includes extra properties.
  ''', '''
  ## for…of dan for…in

  `for…of` menelusuri **nilai** dari apa pun yang iterable: array, string, map, set. `for…in` menelusuri **kunci** sebuah objek (sebagai string). Jangan pakai `for…in` pada array: ia memberi indeks sebagai string dan ikut menyertakan properti tambahan.
  '''),
  R('''
  const fruits = ["mango", "salak", "durian"];
  for (const fruit of fruits) console.log(fruit);
  for (const [i, fruit] of fruits.entries()) console.log(i, fruit);
  for (const ch of "hey") console.log(ch);
  const prices = { tea: 4500, bread: 12000 };
  for (const key in prices) console.log(key, prices[key]);
  for (const [key, value] of Object.entries(prices)) console.log(`${key}=${value}`);
  '''),
  M('''
  ## while and do…while

  `while` checks before each round, so it may run zero times. `do…while` checks after, so it runs at least once.
  ''', '''
  ## while dan do…while

  `while` memeriksa sebelum setiap putaran, jadi bisa saja tidak berjalan sama sekali. `do…while` memeriksa sesudahnya, jadi berjalan minimal sekali.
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

  `break` leaves the loop, `continue` skips to the next round. To leave an outer loop from an inner one, label the outer loop.
  ''', '''
  ## break, continue, dan label

  `break` keluar dari loop, `continue` melompat ke putaran berikutnya. Untuk keluar dari loop luar dari dalam loop dalam, beri label pada loop luar.
  '''),
  R('''
  for (let i = 1; i <= 10; i++) {
    if (i % 2 === 0) continue;
    if (i > 7) break;
    console.log("odd", i);
  }
  const grid = [[1, 2], [3, 42], [5, 6]];
  search: for (const [r, row] of grid.entries()) {
    for (const [c, value] of row.entries()) {
      if (value === 42) {
        console.log("found 42 at", r, c);
        break search;
      }
    }
  }
  '''),
  M('''
  ## forEach

  Arrays also have `forEach(callback)`. It reads well for side effects, but you cannot `break` out of it and it ignores `await`; prefer `for…of` when you need either.
  ''', '''
  ## forEach

  Array juga punya `forEach(callback)`. Enak dibaca untuk efek samping, tetapi kamu tidak bisa `break` darinya dan ia mengabaikan `await`; utamakan `for…of` jika butuh salah satunya.
  '''),
  R('''
  ["a", "b", "c"].forEach((letter, i) => console.log(i, letter));
  let total = 0;
  [5, 10, 15].forEach((x) => (total += x));
  console.log("total", total);
  '''),
], [
  Q(('Which loop gives the values of an array?', 'Loop mana yang memberi nilai-nilai sebuah array?'),
    [('`for…in`', '`for…in`'), ('`for…of`', '`for…of`'), ('Both the same', 'Keduanya sama')], 1,
    ('`for…of` gives values; `for…in` gives keys as strings.', '`for…of` memberi nilai; `for…in` memberi kunci sebagai string.')),
  Q(('How many times does `do { } while (false)` run its body?', 'Berapa kali `do { } while (false)` menjalankan isinya?'),
    [('0', '0'), ('1', '1'), ('Forever', 'Selamanya')], 1,
    ('The condition is checked after the first round.', 'Kondisinya diperiksa setelah putaran pertama.')),
  Q(('How do you leave an outer loop from inside an inner loop?', 'Bagaimana keluar dari loop luar dari dalam loop dalam?'),
    [('`break` twice', '`break` dua kali'), ('Label the outer loop and use `break label`', 'Beri label loop luar lalu pakai `break label`'), ('It is impossible', 'Tidak mungkin')], 1,
    ('A labelled `break` exits the named loop. Often a function with `return` reads even better.', '`break` berlabel keluar dari loop yang dinamai. Sering kali fungsi dengan `return` malah lebih mudah dibaca.')),
  Q(('Why is `for (let i ...)` preferred over `for (var i ...)`?', 'Mengapa `for (let i ...)` lebih disukai daripada `for (var i ...)`?'),
    [('`let` is faster', '`let` lebih cepat'), ('`let` creates a new binding per round, so closures capture the right value', '`let` membuat ikatan baru di setiap putaran, sehingga closure menangkap nilai yang benar'), ('`var` is not allowed in loops', '`var` tidak boleh dipakai di loop')], 1,
    ('With `var`, callbacks created in the loop all see the final value of `i`.', 'Dengan `var`, callback yang dibuat di dalam loop semuanya melihat nilai akhir `i`.')),
])

lesson(L, 'functions', ('Functions', 'Fungsi'),
  ('Declarations, expressions and arrow functions, parameters with defaults and rest, return values, scope and hoisting, and recursion.',
   'Deklarasi, ekspresi, dan arrow function, parameter dengan nilai bawaan dan rest, nilai kembalian, scope dan hoisting, serta rekursi.'),
  30, [
  M('''
  ## Three ways to write a function

  A **declaration** (`function name() {}`) is hoisted: you can call it before the line where it is written. A **function expression** and an **arrow function** are values assigned to a name, available only after that line. Arrow functions are short and are the usual choice for callbacks.
  ''', '''
  ## Tiga cara menulis fungsi

  **Deklarasi** (`function nama() {}`) di-hoist: kamu bisa memanggilnya sebelum baris tempat ia ditulis. **Ekspresi fungsi** dan **arrow function** adalah nilai yang diberikan ke sebuah nama, dan baru tersedia setelah baris itu. Arrow function ringkas dan biasa dipilih untuk callback.
  '''),
  R('''
  console.log(area(3, 4));
  function area(w, h) {
    return w * h;
  }
  const perimeter = function (w, h) {
    return 2 * (w + h);
  };
  const diagonal = (w, h) => Math.hypot(w, h);
  const square = (x) => x * x;
  console.log(perimeter(3, 4), diagonal(3, 4), square(9));
  '''),
  M('''
  An arrow function with an expression body returns that expression automatically; with braces you need `return`. A function without `return` gives `undefined`.

  ## Parameters

  Missing arguments are `undefined` unless the parameter has a **default**. A **rest** parameter (`...items`) collects the remaining arguments into an array, and **destructuring** in the parameter list turns an options object into names.
  ''', '''
  Arrow function dengan badan berupa ekspresi otomatis mengembalikan ekspresi itu; dengan kurung kurawal kamu butuh `return`. Fungsi tanpa `return` menghasilkan `undefined`.

  ## Parameter

  Argumen yang tidak diberikan bernilai `undefined`, kecuali parameternya punya **nilai bawaan**. Parameter **rest** (`...items`) mengumpulkan sisa argumen menjadi array, dan **destructuring** di daftar parameter mengubah objek pengaturan menjadi nama-nama.
  '''),
  R(('''
  function greet(name = "friend", greeting = "Hello") {
    return `${greeting}, ${name}!`;
  }
  console.log(greet(), greet("Sari"), greet("Budi", "Hi"));
  function sum(...numbers) {
    return numbers.reduce((a, b) => a + b, 0);
  }
  console.log(sum(), sum(1, 2, 3), sum(...[10, 20]));
  function order({ item, qty = 1, express = false }) {
    return `${qty} × ${item}${express ? " (express)" : ""}`;
  }
  console.log(order({ item: "tea" }), order({ item: "rice", qty: 2, express: true }));
  ''', '''
  function greet(name = "teman", greeting = "Halo") {
    return `${greeting}, ${name}!`;
  }
  console.log(greet(), greet("Sari"), greet("Budi", "Hai"));
  function sum(...numbers) {
    return numbers.reduce((a, b) => a + b, 0);
  }
  console.log(sum(), sum(1, 2, 3), sum(...[10, 20]));
  function order({ item, qty = 1, express = false }) {
    return `${qty} × ${item}${express ? " (kilat)" : ""}`;
  }
  console.log(order({ item: "teh" }), order({ item: "beras", qty: 2, express: true }));
  ''')),
  M('''
  ## Scope

  `let`, `const` and parameters live in the block `{ }` where they are declared. An inner function can read the names around it; the outer code cannot see inside. Shadowing (an inner name hiding an outer one) is legal but confusing.
  ''', '''
  ## Scope

  `let`, `const`, dan parameter hidup di dalam blok `{ }` tempat mereka dideklarasikan. Fungsi di dalam bisa membaca nama di sekitarnya; kode di luar tidak bisa melihat ke dalam. Shadowing (nama di dalam menutupi nama di luar) sah tetapi membingungkan.
  '''),
  R('''
  const rate = 0.11;
  function withTax(price) {
    const tax = price * rate;
    return price + tax;
  }
  console.log(withTax(10000));
  {
    const rate = 0.5;
    console.log("inner rate", rate);
  }
  console.log("outer rate", rate);
  console.log(typeof tax);
  '''),
  M('''
  ## Recursion and the call stack

  Each call gets its own frame on the call stack with its own parameters. A recursive function calls itself on a smaller problem and needs a base case.
  ''', '''
  ## Rekursi dan call stack

  Setiap panggilan mendapat frame sendiri di call stack dengan parameternya sendiri. Fungsi rekursif memanggil dirinya sendiri pada masalah yang lebih kecil dan butuh kasus dasar.
  '''),
  D('call-stack'),
  R('''
  function factorial(n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
  }
  console.log(factorial(5), factorial(20), factorial(25));
  const big = (n) => (n <= 1n ? 1n : n * big(n - 1n));
  console.log(big(25n));
  '''),
  M('''
  `factorial(25)` is beyond the safe integer range and loses precision; the `bigint` version is exact. Engines limit the stack depth (a few thousand frames in a worker like this one), so very deep recursion throws an error such as `RangeError: Maximum call stack size exceeded`; use a loop for long sequences.
  ''', '''
  `factorial(25)` melewati batas bilangan bulat yang aman dan kehilangan presisi; versi `bigint` tetap tepat. Mesin membatasi kedalaman stack (beberapa ribu frame di dalam worker seperti ini), sehingga rekursi yang sangat dalam melempar error seperti `RangeError: Maximum call stack size exceeded`; pakai loop untuk urutan yang panjang.
  '''),
], [
  Q(('Which function can be called before the line where it is defined?', 'Fungsi mana yang bisa dipanggil sebelum baris tempat ia didefinisikan?'),
    [('`function f() {}`', '`function f() {}`'), ('`const f = () => {}`', '`const f = () => {}`'), ('`const f = function () {}`', '`const f = function () {}`')], 0,
    ('Function declarations are hoisted; `const` names are not usable before their line.', 'Deklarasi fungsi di-hoist; nama `const` tidak bisa dipakai sebelum barisnya.')),
  Q(('What does `const f = (x) => { x * 2 };` return for `f(3)`?', 'Apa yang dikembalikan `const f = (x) => { x * 2 };` untuk `f(3)`?'),
    [('6', '6'), ('`undefined`', '`undefined`'), ('An error', 'Error')], 1,
    ('With braces you must write `return`. Without braces, `(x) => x * 2` returns 6.', 'Dengan kurung kurawal kamu wajib menulis `return`. Tanpa kurung kurawal, `(x) => x * 2` mengembalikan 6.')),
  Q(('What is `args` in `function f(...args)` called as `f(1, 2)`?', 'Apa isi `args` pada `function f(...args)` yang dipanggil `f(1, 2)`?'),
    [('`1`', '`1`'), ('`[1, 2]`', '`[1, 2]`'), ('`undefined`', '`undefined`')], 1,
    ('A rest parameter collects the arguments into a real array.', 'Parameter rest mengumpulkan argumen menjadi array sungguhan.')),
  Q(('Why use `bigint` for `factorial(25)`?', 'Mengapa memakai `bigint` untuk `factorial(25)`?'),
    [('It is faster', 'Lebih cepat'), ('The result is larger than 2⁵³ and a normal number loses precision', 'Hasilnya lebih besar dari 2⁵³ dan angka biasa kehilangan presisi'), ('Recursion requires it', 'Rekursi mewajibkannya')], 1,
    ('Numbers are 64-bit floats; above `Number.MAX_SAFE_INTEGER` not every integer can be represented.', 'Angka adalah float 64-bit; di atas `Number.MAX_SAFE_INTEGER` tidak setiap bilangan bulat bisa direpresentasikan.')),
])
