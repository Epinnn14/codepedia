import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'javascript'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What JavaScript is and where it runs, how this page runs your code, console.log, comments, and reading your first error.',
   'Apa itu JavaScript dan di mana ia berjalan, cara halaman ini menjalankan kodemu, console.log, komentar, dan membaca error pertamamu.'),
  15, [
  M('''
  ## What JavaScript is

  JavaScript is the language of the web: every browser has a JavaScript engine (V8 in Chrome and Edge, SpiderMonkey in Firefox, JavaScriptCore in Safari), and the same engines run JavaScript outside the browser in **Node.js**, **Deno** and **Bun**. It is dynamically typed, garbage collected, and runs one piece of code at a time on an **event loop**, which lesson 18 explains.

  On this page your code runs in your browser's own engine, inside a Web Worker, so a slow program never freezes the page. `console.log` output is formatted the way Node.js prints it, so what you see here matches a terminal.
  ''', '''
  ## Apa itu JavaScript

  JavaScript adalah bahasa web: setiap browser punya mesin JavaScript (V8 di Chrome dan Edge, SpiderMonkey di Firefox, JavaScriptCore di Safari), dan mesin yang sama menjalankan JavaScript di luar browser lewat **Node.js**, **Deno**, dan **Bun**. Bahasa ini bertipe dinamis, memakai garbage collector, dan menjalankan satu potong kode pada satu waktu di atas **event loop**, yang dijelaskan di pelajaran 18.

  Di halaman ini kodemu berjalan di mesin milik browsermu sendiri, di dalam Web Worker, sehingga program yang lambat tidak membekukan halaman. Output `console.log` diformat seperti yang dicetak Node.js, jadi yang kamu lihat di sini sama dengan di terminal.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  `console.log` prints its arguments on one line, separated by spaces. Text goes in quotes: single, double, or backticks.
  ''', '''
  ## Program pertamamu

  `console.log` mencetak argumennya dalam satu baris, dipisah spasi. Teks ditulis di dalam tanda kutip: tunggal, ganda, atau backtick.
  '''),
  R('''
  console.log("hello what can we build now?");
  console.log('single quotes work too');
  console.log("two", "values", 42, true);
  '''),
  M('''
  Statements end with a semicolon. JavaScript inserts missing semicolons automatically in most places, but writing them yourself avoids a few surprising cases, and most style guides (and formatters such as Prettier) keep them.

  ## Comments

  `//` starts a comment that runs to the end of the line; `/* … */` can span several lines. Comments are for people: explain **why**, not what the code already says.
  ''', '''
  Pernyataan diakhiri titik koma. JavaScript menyisipkan titik koma yang hilang secara otomatis di sebagian besar tempat, tetapi menuliskannya sendiri menghindari beberapa kasus yang mengejutkan, dan sebagian besar panduan gaya (serta formatter seperti Prettier) tetap memakainya.

  ## Komentar

  `//` memulai komentar sampai akhir baris; `/* … */` bisa mencakup beberapa baris. Komentar ditujukan untuk manusia: jelaskan **mengapa**, bukan apa yang sudah dikatakan kodenya.
  '''),
  R(('''
  // a price in rupiah, without decimals
  const price = 12500;
  /* tax is 11%, rounded
     to whole rupiah */
  const tax = Math.round(price * 0.11);
  console.log(price, tax, price + tax);
  ''', '''
  // harga dalam rupiah, tanpa desimal
  const price = 12500;
  /* pajak 11%, dibulatkan
     ke rupiah utuh */
  const tax = Math.round(price * 0.11);
  console.log(price, tax, price + tax);
  ''')),
  M('''
  ## Template literals

  Backtick strings can span lines and insert values with `${…}`. You will use them constantly.
  ''', '''
  ## Template literal

  String dengan backtick bisa terdiri dari beberapa baris dan menyisipkan nilai dengan `${…}`. Kamu akan sering sekali memakainya.
  '''),
  R(('''
  const name = "Sari";
  const lessons = 20;
  console.log(`Hi ${name}, ${lessons} lessons are waiting.`);
  console.log(`Two lines:
  first, then second`);
  ''', '''
  const name = "Sari";
  const lessons = 20;
  console.log(`Hai ${name}, ${lessons} pelajaran menunggu.`);
  console.log(`Dua baris:
  pertama, lalu kedua`);
  ''')),
  M('''
  ## Reading an error

  When something goes wrong the engine throws an **error**: its type, a message, and the place in your file. Here line 3 uses a name that was never defined. Lines before the error already ran, which is why the first line still prints.
  ''', '''
  ## Membaca error

  Ketika ada yang salah, mesin melempar sebuah **error**: jenisnya, pesannya, dan tempatnya di filemu. Di sini baris 3 memakai nama yang tidak pernah didefinisikan. Baris sebelum error sudah berjalan, itulah sebabnya baris pertama tetap tercetak.
  '''),
  R('''
  console.log("start");
  const total = 10;
  console.log(totl * 2);
  console.log("never reached");
  '''),
  M('''
  `ReferenceError` means "this name does not exist here", usually a typo (`totl` instead of `total`). Read the first line of an error for the cause and the `at main.js:3:13` part for the line and column.

  ## Where to go from here

  To run JavaScript on your own computer, install Node.js and run `node main.js` in a terminal, or open the browser's developer tools (F12) and use the Console tab. Everything in these lessons works in both places, except reading input, which lesson 5 explains.
  ''', '''
  `ReferenceError` berarti "nama ini tidak ada di sini", biasanya salah ketik (`totl` alih-alih `total`). Baca baris pertama error untuk penyebabnya dan bagian `at main.js:3:13` untuk baris dan kolomnya.

  ## Langkah berikutnya

  Untuk menjalankan JavaScript di komputermu sendiri, pasang Node.js lalu jalankan `node main.js` di terminal, atau buka developer tools browser (F12) dan pakai tab Console. Semua isi pelajaran ini bekerja di kedua tempat, kecuali membaca input, yang dijelaskan di pelajaran 5.
  '''),
], [
  Q(('Where can JavaScript run?', 'Di mana JavaScript bisa berjalan?'),
    [('Only in web browsers', 'Hanya di browser web'), ('In browsers and in runtimes such as Node.js, Deno and Bun', 'Di browser dan di runtime seperti Node.js, Deno, dan Bun'), ('Only on servers', 'Hanya di server')], 1,
    ('The same engines that power browsers also power server-side runtimes.', 'Mesin yang sama yang menggerakkan browser juga menggerakkan runtime sisi server.')),
  Q(('What does `console.log("a", 1)` print?', 'Apa yang dicetak `console.log("a", 1)`?'),
    [('`a1`', '`a1`'), ('`a 1`', '`a 1`'), ('`"a", 1`', '`"a", 1`')], 1,
    ('Arguments are separated by one space.', 'Argumen dipisah satu spasi.')),
  Q(('Which string inserts a value with `${x}`?', 'String mana yang menyisipkan nilai dengan `${x}`?'),
    [('`"total ${x}"`', '`"total ${x}"`'), ("`'total ${x}'`", "`'total ${x}'`"), ('`` `total ${x}` ``', '`` `total ${x}` ``')], 2,
    ('Only template literals (backticks) interpolate; in quotes `${x}` is just text.', 'Hanya template literal (backtick) yang menyisipkan nilai; di dalam tanda kutip `${x}` hanya teks biasa.')),
  Q(('What does a `ReferenceError` usually mean?', 'Apa arti `ReferenceError` biasanya?'),
    [('A name is used that does not exist, often a typo', 'Ada nama yang dipakai padahal tidak ada, sering karena salah ketik'), ('A number is too big', 'Angkanya terlalu besar'), ('A file is missing', 'Ada file yang hilang')], 0,
    ('Check the spelling of the name on the line the error points to.', 'Periksa ejaan nama di baris yang ditunjuk error.')),
])

lesson(L, 'variables', ('Variables, values and types', 'Variabel, nilai, dan tipe'),
  ('let and const, the primitive types, typeof, converting between types, and why NaN and undefined appear.',
   'let dan const, tipe-tipe primitif, typeof, mengonversi antartipe, dan mengapa NaN dan undefined muncul.'),
  20, [
  M('''
  ## let and const

  `const` binds a name that cannot be reassigned; `let` binds one that can. Prefer `const` and use `let` only when the value really changes. The old `var` still works but ignores block scope; avoid it in new code.
  ''', '''
  ## let dan const

  `const` mengikat nama yang tidak bisa diberi nilai ulang; `let` mengikat nama yang bisa. Utamakan `const` dan pakai `let` hanya ketika nilainya memang berubah. `var` yang lama masih bekerja tetapi mengabaikan block scope; hindari di kode baru.
  '''),
  R('''
  const city = "Bandung";
  let visits = 1;
  visits = visits + 1;
  visits += 3;
  console.log(city, visits);
  city = "Medan";
  '''),
  M('''
  The program stops at the reassignment of a `const` with a `TypeError`. Note that `const` protects the **name**, not the value: a `const` array can still be changed with `push` (lesson 17).

  ## The types

  JavaScript has seven primitive types and objects. `typeof` tells you which one a value has.
  ''', '''
  Program berhenti di penugasan ulang `const` dengan `TypeError`. Perhatikan bahwa `const` melindungi **nama**, bukan nilainya: array `const` tetap bisa diubah dengan `push` (pelajaran 17).

  ## Tipe-tipe

  JavaScript punya tujuh tipe primitif dan objek. `typeof` memberi tahu tipe sebuah nilai.
  '''),
  R('''
  console.log(typeof 42, typeof 3.14);       // one number type for both
  console.log(typeof "text", typeof true);
  console.log(typeof undefined, typeof null); // null says "object": a historic bug
  console.log(typeof 10n, typeof Symbol("id"));
  console.log(typeof [1, 2], typeof { a: 1 }, typeof (() => 1));
  console.log(Number.MAX_SAFE_INTEGER, 2 ** 53 + 1, 2n ** 64n);
  '''),
  M('''
  | Type | Examples | Notes |
  | --- | --- | --- |
  | `number` | `42`, `3.14`, `NaN`, `Infinity` | one 64-bit float type for all numbers |
  | `bigint` | `10n` | whole numbers of any size |
  | `string` | `"hi"` | text, immutable |
  | `boolean` | `true`, `false` | |
  | `undefined` | `undefined` | "no value assigned yet" |
  | `null` | `null` | "deliberately empty" |
  | `symbol` | `Symbol("id")` | unique keys |
  | `object` | `{}`, `[]`, functions, dates | everything else |

  Numbers are exact only up to `Number.MAX_SAFE_INTEGER` (2⁵³ − 1); beyond that, use `bigint`.

  ## Converting

  Values from input are strings. Convert explicitly with `Number()`, `String()` and `Boolean()`; `parseInt` and `parseFloat` read a number from the start of a string.
  ''', '''
  | Tipe | Contoh | Catatan |
  | --- | --- | --- |
  | `number` | `42`, `3.14`, `NaN`, `Infinity` | satu tipe float 64-bit untuk semua angka |
  | `bigint` | `10n` | bilangan bulat ukuran berapa pun |
  | `string` | `"hai"` | teks, immutable |
  | `boolean` | `true`, `false` | |
  | `undefined` | `undefined` | "belum diberi nilai" |
  | `null` | `null` | "sengaja dikosongkan" |
  | `symbol` | `Symbol("id")` | kunci yang unik |
  | `object` | `{}`, `[]`, fungsi, tanggal | semua yang lain |

  Angka hanya tepat sampai `Number.MAX_SAFE_INTEGER` (2⁵³ − 1); di atas itu, pakai `bigint`.

  ## Mengonversi

  Nilai dari input berupa string. Konversi secara eksplisit dengan `Number()`, `String()`, dan `Boolean()`; `parseInt` dan `parseFloat` membaca angka dari awal sebuah string.
  '''),
  R('''
  console.log(Number("42") + 1, "42" + 1);
  console.log(Number("3.5"), Number(""), Number("12px"));
  console.log(parseInt("12px"), parseFloat("3.5kg"), parseInt("ff", 16));
  console.log(String(99) + "!", (255).toString(2));
  console.log(Boolean(""), Boolean("0"), Boolean(0), Boolean([]));
  console.log(Number.isNaN(Number("abc")), Number.isInteger(5.0));
  '''),
  M('''
  `"42" + 1` is `"421"`: with a string on either side, `+` joins text. `Number("12px")` gives `NaN` ("not a number") because the whole string must be numeric, while `parseInt` stops at the first non-digit. Test for `NaN` with `Number.isNaN`, because `NaN === NaN` is false.

  ## undefined and null

  A declared variable without a value is `undefined`, as is a missing object property. `null` is a value you assign on purpose to mean "nothing". Both are "empty"; `??` (lesson 3) gives a default for either.
  ''', '''
  `"42" + 1` menghasilkan `"421"`: jika salah satu sisinya string, `+` menggabungkan teks. `Number("12px")` menghasilkan `NaN` ("not a number") karena seluruh string harus berupa angka, sedangkan `parseInt` berhenti di karakter pertama yang bukan angka. Uji `NaN` dengan `Number.isNaN`, karena `NaN === NaN` bernilai false.

  ## undefined dan null

  Variabel yang dideklarasikan tanpa nilai bernilai `undefined`, begitu pula properti objek yang tidak ada. `null` adalah nilai yang sengaja kamu berikan untuk berarti "tidak ada". Keduanya "kosong"; `??` (pelajaran 3) memberi nilai bawaan untuk keduanya.
  '''),
  R('''
  let answer;
  const user = { name: "Ana" };
  console.log(answer, user.age, user.name);
  const middleName = null;
  console.log(middleName ?? "(none)", user.age ?? 0);
  '''),
], [
  Q(('Which declaration should you use by default?', 'Deklarasi mana yang sebaiknya dipakai secara bawaan?'),
    [('`var`', '`var`'), ('`const`, and `let` when the value must change', '`const`, dan `let` ketika nilainya harus berubah'), ('`let` everywhere', '`let` di mana-mana')], 1,
    ('`const` makes it clear the name will not be rebound; `var` has confusing function scope.', '`const` menjelaskan bahwa nama itu tidak akan diikat ulang; `var` punya function scope yang membingungkan.')),
  Q(('What is `"5" + 2`?', 'Berapa `"5" + 2`?'),
    [('`7`', '`7`'), ('`"52"`', '`"52"`'), ('`NaN`', '`NaN`')], 1,
    ('With a string operand, `+` concatenates. Convert first: `Number("5") + 2`.', 'Jika salah satu operand string, `+` menggabungkan. Konversi dulu: `Number("5") + 2`.')),
  Q(('What does `typeof null` give?', 'Apa hasil `typeof null`?'),
    [('`"null"`', '`"null"`'), ('`"object"`', '`"object"`'), ('`"undefined"`', '`"undefined"`')], 1,
    ('A bug from the first version of JavaScript that was never fixed. Test with `x === null`.', 'Bug dari versi pertama JavaScript yang tidak pernah diperbaiki. Uji dengan `x === null`.')),
  Q(('How do you check whether a value is `NaN`?', 'Bagaimana memeriksa apakah sebuah nilai adalah `NaN`?'),
    [('`x === NaN`', '`x === NaN`'), ('`Number.isNaN(x)`', '`Number.isNaN(x)`'), ('`x == undefined`', '`x == undefined`')], 1,
    ('`NaN` is not equal to anything, itself included.', '`NaN` tidak sama dengan apa pun, termasuk dirinya sendiri.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic, === versus ==, logical operators and short-circuiting, ?? and ?., the ternary, and floating-point surprises.',
   'Aritmetika, === dibanding ==, operator logika dan short-circuit, ?? dan ?., operator ternary, dan kejutan floating point.'),
  20, [
  M('''
  ## Arithmetic

  `+ - * /` work as expected, `%` is the remainder, `**` raises to a power. There is only one number type, so `/` always gives a fractional result; use `Math.trunc` or `Math.floor` for whole-number division.
  ''', '''
  ## Aritmetika

  `+ - * /` bekerja seperti biasa, `%` adalah sisa bagi, `**` adalah pangkat. Hanya ada satu tipe angka, jadi `/` selalu menghasilkan pecahan; pakai `Math.trunc` atau `Math.floor` untuk pembagian bulat.
  '''),
  R('''
  console.log(7 + 2, 7 - 2, 7 * 2, 7 / 2);
  console.log(7 % 2, -7 % 2, 2 ** 10);
  console.log(Math.trunc(7 / 2), Math.floor(-7 / 2), Math.trunc(-7 / 2));
  console.log(Math.round(2.5), Math.round(-2.5), Math.max(3, 9, 4), Math.abs(-5));
  let n = 5;
  n++;
  n *= 2;
  console.log(n, 1 / 0, 0 / 0);
  '''),
  M('''
  The remainder keeps the sign of the left side (`-7 % 2` is `-1`). `Math.floor` rounds toward −∞, `Math.trunc` toward 0. Dividing by zero does not throw: it gives `Infinity` or `NaN`.

  ## Comparing: always ===

  `===` compares value **and** type without conversion. `==` converts first and has rules few people remember. Use `===` and `!==`.
  ''', '''
  Sisa bagi mengikuti tanda sisi kiri (`-7 % 2` adalah `-1`). `Math.floor` membulatkan ke arah −∞, `Math.trunc` ke arah 0. Pembagian dengan nol tidak melempar error: hasilnya `Infinity` atau `NaN`.

  ## Membandingkan: selalu ===

  `===` membandingkan nilai **dan** tipe tanpa konversi. `==` mengonversi dulu dan punya aturan yang jarang diingat orang. Pakai `===` dan `!==`.
  '''),
  R('''
  console.log(1 === 1, "1" === 1, "1" == 1);
  console.log(0 == "", null == undefined, null === undefined);
  console.log("b" > "a", "B" > "a", "10" < "9", 10 < 9);
  console.log(NaN === NaN, [1] === [1]);
  '''),
  M('''
  Strings compare character by character by code (`"B"` is less than `"a"`, and `"10"` is less than `"9"`). Two objects or arrays are `===` only if they are the **same** object, not merely equal-looking.

  ## Logical operators and short-circuiting

  `&&` and `||` return one of their operands, not necessarily `true` or `false`, and stop as soon as the answer is known. `??` returns the right side only when the left is `null` or `undefined`, unlike `||`, which also replaces `0` and `""`.
  ''', '''
  String dibandingkan karakter demi karakter berdasarkan kodenya (`"B"` lebih kecil dari `"a"`, dan `"10"` lebih kecil dari `"9"`). Dua objek atau array bernilai `===` hanya jika objeknya **sama**, bukan sekadar tampak sama.

  ## Operator logika dan short-circuit

  `&&` dan `||` mengembalikan salah satu operandnya, tidak selalu `true` atau `false`, dan berhenti begitu jawabannya diketahui. `??` mengembalikan sisi kanan hanya ketika sisi kiri `null` atau `undefined`, berbeda dengan `||` yang juga mengganti `0` dan `""`.
  '''),
  R('''
  const count = 0;
  console.log(count || 10, count ?? 10);
  console.log("" || "default", null ?? "default");
  console.log(true && "yes", false && "yes", !true, !!"text");
  const user = { profile: { city: "Solo" } };
  console.log(user.profile?.city, user.settings?.theme, user.settings?.theme ?? "light");
  const age = 20;
  console.log(age >= 18 ? "adult" : "minor");
  '''),
  M('''
  `?.` (optional chaining) stops and returns `undefined` instead of throwing when the left side is `null` or `undefined`. Combined with `??` it reads missing settings safely.

  ## Floating point

  Numbers are binary floats, so most decimals are approximations.
  ''', '''
  `?.` (optional chaining) berhenti dan mengembalikan `undefined` alih-alih melempar error ketika sisi kiri `null` atau `undefined`. Dipadukan dengan `??`, ia membaca pengaturan yang tidak ada dengan aman.

  ## Floating point

  Angka adalah float biner, jadi sebagian besar desimal hanyalah perkiraan.
  '''),
  R('''
  console.log(0.1 + 0.2, 0.1 + 0.2 === 0.3);
  console.log(Math.abs(0.1 + 0.2 - 0.3) < Number.EPSILON);
  console.log((0.1 + 0.2).toFixed(2), 1.005 * 100);
  console.log(Math.round(19.99 * 100), 1999 / 100);
  '''),
  M('''
  For money, compute in whole units (cents or rupiah) and divide only to display. `toFixed` returns a **string** for display, not a rounded number.

  Precedence follows maths: `**` first, then `* / %`, then `+ -`, then comparisons, then `&&`, then `||` and `??`. Use brackets whenever a reader might hesitate.
  ''', '''
  Untuk uang, hitung dalam satuan utuh (sen atau rupiah) dan bagi hanya saat menampilkan. `toFixed` mengembalikan **string** untuk tampilan, bukan angka yang dibulatkan.

  Urutan operasi mengikuti matematika: `**` lebih dulu, lalu `* / %`, lalu `+ -`, lalu perbandingan, lalu `&&`, lalu `||` dan `??`. Pakai kurung setiap kali pembaca mungkin ragu.
  '''),
], [
  Q(('What does `"3" == 3` give, and what does `"3" === 3` give?', 'Apa hasil `"3" == 3`, dan apa hasil `"3" === 3`?'),
    [('`true` and `true`', '`true` dan `true`'), ('`true` and `false`', '`true` dan `false`'), ('`false` and `false`', '`false` dan `false`')], 1,
    ('`==` converts the string to a number first; `===` does not convert.', '`==` mengubah string menjadi angka dulu; `===` tidak mengonversi.')),
  Q(('What is `0 || 5` and `0 ?? 5`?', 'Berapa `0 || 5` dan `0 ?? 5`?'),
    [('5 and 5', '5 dan 5'), ('5 and 0', '5 dan 0'), ('0 and 0', '0 dan 0')], 1,
    ('`||` replaces any falsy value; `??` only `null` and `undefined`.', '`||` mengganti nilai falsy apa pun; `??` hanya `null` dan `undefined`.')),
  Q(('What does `user.address?.street` give when `address` is missing?', 'Apa hasil `user.address?.street` ketika `address` tidak ada?'),
    [('A `TypeError`', '`TypeError`'), ('`undefined`', '`undefined`'), ('`null`', '`null`')], 1,
    ('Optional chaining short-circuits to `undefined` instead of throwing.', 'Optional chaining berhenti dan menghasilkan `undefined` alih-alih melempar error.')),
  Q(('How do you get the whole-number part of 7 / 2?', 'Bagaimana mendapatkan bagian bulat dari 7 / 2?'),
    [('`7 // 2`', '`7 // 2`'), ('`Math.trunc(7 / 2)`', '`Math.trunc(7 / 2)`'), ('`7 % 2`', '`7 % 2`')], 1,
    ('`//` starts a comment in JavaScript. `Math.trunc` drops the fraction.', '`//` memulai komentar di JavaScript. `Math.trunc` membuang pecahannya.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('Template literals, indexing and slicing, the everyday string methods, immutability, Unicode length, and a first look at regular expressions.',
   'Template literal, indeks dan slicing, method string sehari-hari, immutability, panjang Unicode, dan perkenalan regular expression.'),
  25, [
  M('''
  ## Characters and slices

  A string is an immutable sequence of UTF-16 code units. Index with `[i]` or `.at(i)` (which accepts negative positions), and cut with `slice(start, end)`, where `end` is excluded.
  ''', '''
  ## Karakter dan potongan

  String adalah urutan immutable dari unit kode UTF-16. Akses indeks dengan `[i]` atau `.at(i)` (yang menerima posisi negatif), dan potong dengan `slice(awal, akhir)`, dengan `akhir` tidak ikut.
  '''),
  R('''
  const word = "javascript";
  console.log(word.length, word[0], word.at(-1));
  console.log(word.slice(0, 4), word.slice(4), word.slice(-6));
  console.log(word.indexOf("a"), word.lastIndexOf("a"), word.includes("script"));
  console.log(word.toUpperCase(), word[0].toUpperCase() + word.slice(1));
  '''),
  M('''
  ## Everyday methods

  String methods never change the original; they return a new string. Chain them freely.
  ''', '''
  ## Method sehari-hari

  Method string tidak pernah mengubah aslinya; semuanya mengembalikan string baru. Rangkai sesukamu.
  '''),
  R('''
  const raw = "  Rice, Eggs,  Tea ";
  const items = raw.trim().split(",").map((s) => s.trim().toLowerCase());
  console.log(items, items.join(" | "));
  console.log("a-b-c".replace("-", "+"), "a-b-c".replaceAll("-", "+"));
  console.log("7".padStart(3, "0"), "ok".padEnd(5, ".") + "|");
  console.log("ha".repeat(3), "Hello".startsWith("He"), "file.js".endsWith(".js"));
  const s = "cat";
  s.toUpperCase();
  console.log(s);
  '''),
  M('''
  The last line prints `cat`: `toUpperCase` returned a new string that was thrown away. Assign the result if you want to keep it.

  ## Building text

  Template literals are the clearest way to combine text and values, including expressions and function calls.
  ''', '''
  Baris terakhir mencetak `cat`: `toUpperCase` mengembalikan string baru yang dibuang. Simpan hasilnya jika ingin memakainya.

  ## Menyusun teks

  Template literal adalah cara paling jelas untuk menggabungkan teks dan nilai, termasuk ekspresi dan panggilan fungsi.
  '''),
  R(('''
  const item = "coffee";
  const qty = 3;
  const price = 18000;
  console.log(`${qty} × ${item} = Rp ${(qty * price).toLocaleString("id-ID")}`);
  console.log(`${item.padEnd(10)}|${String(qty).padStart(4)}|`);
  const lines = ["first", "second"].map((t, i) => `${i + 1}. ${t}`).join("\\n");
  console.log(lines);
  ''', '''
  const item = "kopi";
  const qty = 3;
  const price = 18000;
  console.log(`${qty} × ${item} = Rp ${(qty * price).toLocaleString("id-ID")}`);
  console.log(`${item.padEnd(10)}|${String(qty).padStart(4)}|`);
  const lines = ["pertama", "kedua"].map((t, i) => `${i + 1}. ${t}`).join("\\n");
  console.log(lines);
  ''')),
  M('''
  ## Unicode and length

  `length` counts UTF-16 code units, so an emoji can count as 2. Spread the string (`[...s]`) to count characters as people see them (code points).
  ''', '''
  ## Unicode dan panjang

  `length` menghitung unit kode UTF-16, sehingga satu emoji bisa terhitung 2. Sebar string-nya (`[...s]`) untuk menghitung karakter seperti yang dilihat manusia (code point).
  '''),
  R('''
  const s = "café ☕ 😀";
  console.log(s.length, [...s].length);
  console.log([..."😀"], "😀".codePointAt(0).toString(16));
  console.log("é".localeCompare("f"), ["b", "a", "C"].sort(), ["b", "a", "C"].sort((x, y) => x.localeCompare(y)));
  '''),
  M('''
  Use `localeCompare` to sort words the way people expect; the default sort compares code units, so capitals come first.

  ## A first regular expression

  Regular expressions describe patterns. `/\\d+/g` means "one or more digits, everywhere". `test` checks, `match` and `matchAll` extract, `replace` rewrites.
  ''', '''
  Pakai `localeCompare` untuk mengurutkan kata seperti yang diharapkan orang; pengurutan bawaan membandingkan unit kode, sehingga huruf kapital lebih dulu.

  ## Regular expression pertama

  Regular expression menjelaskan pola. `/\\d+/g` berarti "satu digit atau lebih, di mana saja". `test` memeriksa, `match` dan `matchAll` mengambil, `replace` menulis ulang.
  '''),
  R('''
  const text = "Order 12 shipped, order 7 pending";
  console.log(/\\d+/.test(text), text.match(/\\d+/g));
  console.log(text.replace(/order/gi, "#"));
  const email = "ana@example.com";
  console.log(/^[^@\\s]+@[^@\\s]+\\.[a-z]+$/i.test(email));
  '''),
], [
  Q(('What does `"hello".slice(1, 3)` return?', 'Apa hasil `"hello".slice(1, 3)`?'),
    [('`"he"`', '`"he"`'), ('`"el"`', '`"el"`'), ('`"ell"`', '`"ell"`')], 1,
    ('Start at index 1 and stop before index 3.', 'Mulai di indeks 1 dan berhenti sebelum indeks 3.')),
  Q(('After `const s = "hi"; s.toUpperCase();`, what is `s`?', 'Setelah `const s = "hi"; s.toUpperCase();`, apa isi `s`?'),
    [('`"HI"`', '`"HI"`'), ('`"hi"`', '`"hi"`'), ('An error', 'Error')], 1,
    ('Strings are immutable; the method returned a new string that was not stored.', 'String bersifat immutable; method itu mengembalikan string baru yang tidak disimpan.')),
  Q(('Why can `"😀".length` be 2?', 'Mengapa `"😀".length` bisa bernilai 2?'),
    [('Emoji are stored as two UTF-16 code units', 'Emoji disimpan sebagai dua unit kode UTF-16'), ('A bug in the engine', 'Bug di mesin'), ('`length` counts bytes', '`length` menghitung byte')], 0,
    ('Characters outside the basic plane use a surrogate pair. `[..."😀"].length` is 1.', 'Karakter di luar bidang dasar memakai pasangan surrogate. `[..."😀"].length` bernilai 1.')),
  Q(('Which replaces **every** `-` in a string?', 'Mana yang mengganti **setiap** `-` dalam string?'),
    [('`s.replace("-", "+")`', '`s.replace("-", "+")`'), ('`s.replaceAll("-", "+")`', '`s.replaceAll("-", "+")`'), ('`s.split("-")`', '`s.split("-")`')], 1,
    ('`replace` with a string pattern changes only the first match; use `replaceAll` or a regex with the `g` flag.', '`replace` dengan pola string hanya mengganti kecocokan pertama; pakai `replaceAll` atau regex dengan flag `g`.')),
])
