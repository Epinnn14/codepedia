import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'typescript'

lesson(L, 'intro', ('Introduction and your first program', 'Pengenalan dan program pertama'),
  ('What TypeScript adds to JavaScript, how this page checks and runs your code, your first typed program, and reading a type error.',
   'Apa yang ditambahkan TypeScript pada JavaScript, cara halaman ini memeriksa dan menjalankan kodemu, program bertipe pertamamu, dan membaca error tipe.'),
  15, [
  M('''
  ## What TypeScript is

  TypeScript is JavaScript with **types**. You write `.ts` files that describe what kind of value each name holds; the TypeScript compiler (`tsc`) checks that the code uses those values consistently and then removes the types, leaving ordinary JavaScript. The types exist only while you write and check the code: at run time it is plain JavaScript, with the same engines, the same libraries and the same behaviour.

  Why bother? Mistakes such as calling a method that does not exist, passing a string where a number is expected, or forgetting that a value may be `undefined` are reported **before** the program runs, and your editor can complete names and show documentation because it knows the types.

  On this page the TypeScript 5.9 compiler runs in your browser in `strict` mode. If the code has a type error, it is shown and the program does **not** run, so you always see the checker's verdict first.
  ''', '''
  ## Apa itu TypeScript

  TypeScript adalah JavaScript dengan **tipe**. Kamu menulis file `.ts` yang menjelaskan jenis nilai yang disimpan setiap nama; compiler TypeScript (`tsc`) memeriksa bahwa kode memakai nilai-nilai itu secara konsisten, lalu membuang tipenya sehingga tersisa JavaScript biasa. Tipe hanya ada selama kamu menulis dan memeriksa kode: saat berjalan, ia JavaScript biasa, dengan mesin yang sama, pustaka yang sama, dan perilaku yang sama.

  Mengapa repot? Kesalahan seperti memanggil method yang tidak ada, mengoper string ketika yang diharapkan angka, atau lupa bahwa sebuah nilai bisa `undefined` dilaporkan **sebelum** program berjalan, dan editormu bisa melengkapi nama serta menampilkan dokumentasi karena ia tahu tipenya.

  Di halaman ini compiler TypeScript 5.9 berjalan di browsermu dalam mode `strict`. Jika kodenya punya error tipe, error itu ditampilkan dan program **tidak** dijalankan, jadi kamu selalu melihat putusan pemeriksa lebih dulu.
  '''),
  D('how-code-runs'),
  M('''
  ## Your first program

  `console.log` prints its arguments on one line, separated by spaces. `: string` after a name is a **type annotation**: it says what the name may hold.
  ''', '''
  ## Program pertamamu

  `console.log` mencetak argumennya dalam satu baris, dipisah spasi. `: string` setelah sebuah nama adalah **anotasi tipe**: ia menyatakan apa yang boleh disimpan nama itu.
  '''),
  R('''
  const greeting: string = "hello what can we build now?";
  console.log(greeting);
  console.log("two", "values", 42, true);
  '''),
  M('''
  Most of the time you do not need to write the annotation: TypeScript **infers** the type from the value. `const year = 2026` is a number without saying so. Annotate where inference cannot help, such as function parameters (lesson 8).

  ## Reading a type error

  Here a number is assigned to a name declared as `string`. The checker stops before anything runs, so not even the first line prints.
  ''', '''
  Hampir selalu kamu tidak perlu menulis anotasinya: TypeScript **menyimpulkan** tipe dari nilainya. `const year = 2026` adalah angka tanpa perlu dinyatakan. Beri anotasi di tempat inferensi tidak bisa membantu, seperti parameter fungsi (pelajaran 8).

  ## Membaca error tipe

  Di sini sebuah angka diberikan ke nama yang dideklarasikan sebagai `string`. Pemeriksa berhenti sebelum apa pun berjalan, jadi baris pertama pun tidak tercetak.
  '''),
  R('''
  console.log("start");
  let title: string = "Codepedia";
  title = 2026;
  console.log(title);
  '''),
  M('''
  The message reads `main.ts:3:1 - error TS2322: …`: file, line 3, column 1, then an error code you can search for, then the explanation. Fix it by assigning a string, or by changing the declared type if the name really should hold numbers.

  A type error is different from a **run-time error**. The code below type-checks, but `JSON.parse` fails while the program runs, after the first line has already printed.
  ''', '''
  Pesannya berbunyi `main.ts:3:1 - error TS2322: …`: file, baris 3, kolom 1, lalu kode error yang bisa kamu cari, lalu penjelasannya. Perbaiki dengan memberikan string, atau ubah tipe yang dideklarasikan jika nama itu memang seharusnya menyimpan angka.

  Error tipe berbeda dengan **error saat berjalan**. Kode di bawah lolos pemeriksaan tipe, tetapi `JSON.parse` gagal ketika program berjalan, setelah baris pertama sudah tercetak.
  '''),
  R('''
  console.log("start");
  const data: unknown = JSON.parse("{not json");
  console.log(data);
  '''),
  M('''
  ## Comments

  `//` comments run to the end of the line and `/* … */` can span lines, as in JavaScript. `/** … */` above a declaration is a **JSDoc** comment that editors show when you hover over the name.

  ## Running TypeScript on your computer

  - **Node.js 24** runs `.ts` files directly (`node main.ts`) by stripping the types, but it does not check them.
  - **Deno** and **Bun** run TypeScript directly too.
  - To **check** types, install the compiler in a project (`npm install --save-dev typescript`) and run `npx tsc --noEmit`. Editors such as VS Code check as you type.

  A common setup is: the editor shows errors while you work, `tsc --noEmit` runs in continuous integration, and Node, Deno, Bun or a bundler such as Vite runs the code.
  ''', '''
  ## Komentar

  Komentar `//` berlaku sampai akhir baris dan `/* … */` bisa mencakup beberapa baris, sama seperti JavaScript. `/** … */` di atas sebuah deklarasi adalah komentar **JSDoc** yang ditampilkan editor ketika kamu mengarahkan kursor ke nama itu.

  ## Menjalankan TypeScript di komputermu

  - **Node.js 24** menjalankan file `.ts` secara langsung (`node main.ts`) dengan membuang tipenya, tetapi tidak memeriksanya.
  - **Deno** dan **Bun** juga menjalankan TypeScript secara langsung.
  - Untuk **memeriksa** tipe, pasang compiler di proyek (`npm install --save-dev typescript`) lalu jalankan `npx tsc --noEmit`. Editor seperti VS Code memeriksa sambil kamu mengetik.

  Susunan yang umum: editor menampilkan error selama kamu bekerja, `tsc --noEmit` berjalan di continuous integration, dan Node, Deno, Bun, atau bundler seperti Vite menjalankan kodenya.
  '''),
], [
  Q(('What happens to the types when TypeScript code runs?', 'Apa yang terjadi pada tipe ketika kode TypeScript berjalan?'),
    [('They are checked again at run time', 'Diperiksa lagi saat berjalan'), ('They are removed; the program runs as plain JavaScript', 'Dibuang; program berjalan sebagai JavaScript biasa'), ('They make the program faster', 'Membuat program lebih cepat')], 1,
    ('Types are only for the checker and the editor.', 'Tipe hanya untuk pemeriksa dan editor.')),
  Q(('On this page, what happens when the code has a type error?', 'Di halaman ini, apa yang terjadi ketika kode punya error tipe?'),
    [('The error is shown and nothing runs', 'Error ditampilkan dan tidak ada yang dijalankan'), ('It runs until the bad line', 'Berjalan sampai baris yang salah'), ('The error is ignored', 'Error diabaikan')], 0,
    ('The checker runs first, like `tsc --noEmit` followed by a run.', 'Pemeriksa berjalan lebih dulu, seperti `tsc --noEmit` lalu menjalankan.')),
  Q(('Do you have to annotate `const year = 2026`?', 'Apakah `const year = 2026` harus diberi anotasi?'),
    [('Yes, always', 'Ya, selalu'), ('No, TypeScript infers `number` from the value', 'Tidak, TypeScript menyimpulkan `number` dari nilainya'), ('Only in strict mode', 'Hanya di mode strict')], 1,
    ('Annotate where inference has nothing to go on, such as parameters.', 'Beri anotasi di tempat inferensi tidak punya petunjuk, seperti parameter.')),
  Q(('Which command checks types without producing files?', 'Perintah mana yang memeriksa tipe tanpa menghasilkan file?'),
    [('`node main.ts`', '`node main.ts`'), ('`npx tsc --noEmit`', '`npx tsc --noEmit`'), ('`npm start`', '`npm start`')], 1,
    ('Node only strips types; it does not check them.', 'Node hanya membuang tipe; ia tidak memeriksanya.')),
])

lesson(L, 'variables', ('Variables, values and types', 'Variabel, nilai, dan tipe'),
  ('let and const, the basic types, inference, literal types, any versus unknown, and converting values.',
   'let dan const, tipe-tipe dasar, inferensi, tipe literal, any versus unknown, dan mengonversi nilai.'),
  20, [
  M('''
  ## let and const

  `const` binds a name that cannot be reassigned; `let` binds one that can. Prefer `const`. Once a `let` has a type, every later assignment must fit it.
  ''', '''
  ## let dan const

  `const` mengikat nama yang tidak bisa diberi nilai baru; `let` mengikat nama yang bisa. Utamakan `const`. Setelah sebuah `let` punya tipe, setiap penugasan berikutnya harus cocok dengannya.
  '''),
  R('''
  let count = 3;          // inferred: number
  count = count + 1;
  const name = "Sari";    // inferred: the literal type "Sari"
  const price: number = 12_500;
  console.log(count, name, price);
  '''),
  M('''
  ## The basic types

  | Type | Values |
  | --- | --- |
  | `number` | every number, integer or not (a 64-bit float) |
  | `bigint` | whole numbers of any size, written `10n` |
  | `string` | text |
  | `boolean` | `true` and `false` |
  | `null`, `undefined` | "no value"; in strict mode they are **not** part of other types |
  | `T[]` | an array of `T` (lesson 9) |

  `typeof` at run time still reports the JavaScript type, because that is what exists when the program runs.
  ''', '''
  ## Tipe-tipe dasar

  | Tipe | Nilai |
  | --- | --- |
  | `number` | semua angka, bulat atau tidak (float 64-bit) |
  | `bigint` | bilangan bulat sebesar apa pun, ditulis `10n` |
  | `string` | teks |
  | `boolean` | `true` dan `false` |
  | `null`, `undefined` | "tidak ada nilai"; di mode strict keduanya **bukan** bagian dari tipe lain |
  | `T[]` | array berisi `T` (pelajaran 9) |

  `typeof` saat berjalan tetap melaporkan tipe JavaScript, karena itulah yang ada ketika program berjalan.
  '''),
  R('''
  const age: number = 25;
  const big: bigint = 2n ** 64n;
  const ok: boolean = age >= 18;
  let nickname: string | null = null;   // a union: string or null
  nickname = "Sa";
  console.log(typeof age, typeof big, ok, nickname, big);
  '''),
  M('''
  `string | null` is a **union type**: the value is one or the other. Unions are everywhere in TypeScript; lesson 6 shows how to find out which one you have.

  ## Literal types

  A `const` string keeps its exact value as its type: `const name = "Sari"` has type `"Sari"`, not just `string`. A union of literals lists the allowed values, which catches typos.
  ''', '''
  `string | null` adalah **union type**: nilainya salah satu dari keduanya. Union ada di mana-mana dalam TypeScript; pelajaran 6 menunjukkan cara mengetahui yang mana yang sedang kamu pegang.

  ## Tipe literal

  String `const` menyimpan nilai persisnya sebagai tipe: `const name = "Sari"` bertipe `"Sari"`, bukan sekadar `string`. Union dari literal mendaftar nilai yang diizinkan, sehingga salah ketik tertangkap.
  '''),
  R('''
  type Size = "small" | "medium" | "large";
  let cup: Size = "medium";
  cup = "large";
  cup = "huge";
  console.log(cup);
  '''),
  M('''
  `type Size = …` gives a type a name (a **type alias**). Here the checker rejects `"huge"`; remove that line and the program runs.

  ## any and unknown

  `any` switches checking off for a value: everything is allowed, so mistakes slip through. `unknown` means "some value, not checked yet": you must narrow it (find out what it is) before using it. Prefer `unknown` for data from outside, such as parsed JSON.
  ''', '''
  `type Size = …` memberi nama pada sebuah tipe (**type alias**). Di sini pemeriksa menolak `"huge"`; hapus baris itu dan programnya berjalan.

  ## any dan unknown

  `any` mematikan pemeriksaan untuk sebuah nilai: semuanya diizinkan, sehingga kesalahan lolos. `unknown` berarti "suatu nilai, belum diperiksa": kamu harus mempersempitnya (mencari tahu apa itu) sebelum memakainya. Utamakan `unknown` untuk data dari luar, seperti JSON yang diurai.
  '''),
  R('''
  const loose: any = "text";
  console.log(loose.toFixed(2));   // compiles, then fails at run time
  '''),
  R('''
  const value: unknown = JSON.parse("42");
  if (typeof value === "number") {
    console.log(value.toFixed(2));  // inside the if, value is a number
  } else {
    console.log("not a number");
  }
  '''),
  M('''
  ## Converting values

  Types do not convert anything; you still convert with JavaScript functions. `Number(text)` gives `NaN` for text that is not a number, so check with `Number.isNaN`.
  ''', '''
  ## Mengonversi nilai

  Tipe tidak mengonversi apa pun; kamu tetap mengonversi dengan fungsi JavaScript. `Number(teks)` menghasilkan `NaN` untuk teks yang bukan angka, jadi periksa dengan `Number.isNaN`.
  '''),
  R('''
  const n: number = Number("42");
  const bad: number = Number("4x2");
  const s: string = String(99);
  console.log(n + 1, bad, Number.isNaN(bad), s + "!", parseInt("12px"), Math.round(7.5));
  '''),
], [
  Q(('What type does `let count = 3` get?', 'Tipe apa yang didapat `let count = 3`?'),
    [('`any`', '`any`'), ('`number`', '`number`'), ('`3`', '`3`')], 1,
    ('A `let` can change, so it gets the wider type; a `const` would keep `3`.', 'Sebuah `let` bisa berubah, jadi ia mendapat tipe yang lebih luas; `const` akan mempertahankan `3`.')),
  Q(('What does `string | null` mean?', 'Apa arti `string | null`?'),
    [('A string that may be empty', 'String yang mungkin kosong'), ('Either a string or `null`', 'Entah string atau `null`'), ('An array of strings', 'Array berisi string')], 1,
    ('It is a union type.', 'Itu adalah union type.')),
  Q(('Why prefer `unknown` over `any` for parsed JSON?', 'Mengapa memilih `unknown` daripada `any` untuk JSON yang diurai?'),
    [('`unknown` is faster', '`unknown` lebih cepat'), ('`unknown` forces you to check the value before using it', '`unknown` memaksamu memeriksa nilainya sebelum memakainya'), ('`any` is not allowed in strict mode', '`any` dilarang di mode strict')], 1,
    ('With `any` mistakes pass the checker and fail at run time.', 'Dengan `any` kesalahan lolos dari pemeriksa dan gagal saat berjalan.')),
  Q(('Does `const n: number = "5" as any` convert the string?', 'Apakah `const n: number = "5" as any` mengonversi string-nya?'),
    [('Yes, to 5', 'Ya, menjadi 5'), ('No, it is still the string "5" at run time', 'Tidak, saat berjalan tetap string "5"'), ('It throws', 'Melempar error')], 1,
    ('Types never change values; use `Number(...)` to convert.', 'Tipe tidak pernah mengubah nilai; pakai `Number(...)` untuk mengonversi.')),
])

lesson(L, 'operators', ('Operators and expressions', 'Operator dan ekspresi'),
  ('Arithmetic, comparison with ===, logical operators, ?? and ?., and how the checker catches operations that make no sense.',
   'Aritmetika, perbandingan dengan ===, operator logika, ?? dan ?., dan cara pemeriksa menangkap operasi yang tidak masuk akal.'),
  15, [
  M('''
  ## Arithmetic

  The operators are JavaScript's: `+ - * / % **`. `/` always gives a fractional result; use `Math.floor` or `Math.trunc` for whole-number division. The checker refuses arithmetic on values that are not numbers or bigints, where JavaScript would quietly give `NaN`.
  ''', '''
  ## Aritmetika

  Operatornya sama dengan JavaScript: `+ - * / % **`. `/` selalu menghasilkan pecahan; pakai `Math.floor` atau `Math.trunc` untuk pembagian bilangan bulat. Pemeriksa menolak aritmetika pada nilai yang bukan number atau bigint, padahal JavaScript diam-diam akan menghasilkan `NaN`.
  '''),
  R('''
  const a = 17, b = 5;
  console.log(a + b, a - b, a * b, a / b);
  console.log(Math.floor(a / b), a % b, 2 ** 10);
  console.log(0.1 + 0.2, (0.1 + 0.2).toFixed(2));
  '''),
  R('''
  const price = 12_000;
  const label = "items";
  console.log(price * label);
  '''),
  M('''
  `+` with a string joins text, and TypeScript allows that, because building strings is common. Mixing a number into text by accident is still a classic bug, so prefer template literals, which make the intent clear.

  ## Comparison

  Use `===` and `!==`. They compare without converting types. The checker also reports comparisons that can never be true, such as a number with a string.
  ''', '''
  `+` dengan string menggabungkan teks, dan TypeScript mengizinkannya, karena membangun string itu umum. Tidak sengaja mencampur angka ke dalam teks tetap merupakan bug klasik, jadi utamakan template literal, yang membuat maksudnya jelas.

  ## Perbandingan

  Pakai `===` dan `!==`. Keduanya membandingkan tanpa mengonversi tipe. Pemeriksa juga melaporkan perbandingan yang tidak mungkin benar, seperti angka dengan string.
  '''),
  R('''
  const score: number = 72;
  console.log(score >= 70, score === 72, score !== 70);
  console.log("apple" < "banana", "Zebra" < "apple");
  '''),
  R('''
  const id: number = 7;
  const fromForm: string = "7";
  console.log(id === fromForm);
  '''),
  M('''
  In JavaScript `7 === "7"` is simply `false`; TypeScript reports it, because a comparison that can never be true is almost always a bug (here: convert the form value with `Number` first).

  Strings compare by character code, so capital letters sort before lower case; lesson 4 shows `localeCompare` for proper ordering.

  ## Logical operators, ?? and ?.

  `&&`, `||` and `!` work as in JavaScript and return one of their operands. `a ?? b` gives `b` only when `a` is `null` or `undefined` (not for `0` or `""`). `obj?.prop` reads a property only if `obj` exists. The checker understands both and removes `undefined` from the result type when you supply a default.
  ''', '''
  Di JavaScript `7 === "7"` hanya bernilai `false`; TypeScript melaporkannya, karena perbandingan yang tidak mungkin benar hampir selalu bug (di sini: ubah dulu nilai formulir dengan `Number`).

  String dibandingkan menurut kode karakter, sehingga huruf kapital diurutkan sebelum huruf kecil; pelajaran 4 menunjukkan `localeCompare` untuk pengurutan yang benar.

  ## Operator logika, ?? dan ?.

  `&&`, `||`, dan `!` bekerja seperti di JavaScript dan mengembalikan salah satu operannya. `a ?? b` menghasilkan `b` hanya ketika `a` bernilai `null` atau `undefined` (bukan untuk `0` atau `""`). `obj?.prop` membaca properti hanya jika `obj` ada. Pemeriksa memahami keduanya dan membuang `undefined` dari tipe hasil ketika kamu memberi nilai bawaan.
  '''),
  R('''
  type User = { name: string; nickname?: string; address?: { city: string } };
  const ana: User = { name: "Ana", address: { city: "Bandung" } };
  const budi: User = { name: "Budi", nickname: "" };

  const shown: string = budi.nickname ?? budi.name;   // "" is kept
  console.log(JSON.stringify(shown), budi.nickname || budi.name);
  console.log(ana.address?.city, budi.address?.city);
  console.log(ana.address?.city ?? "unknown", budi.address?.city ?? "unknown");
  '''),
  M('''
  `nickname?: string` marks an **optional property**: its type is `string | undefined`. Without `??` or `?.`, using `budi.address.city` would be a type error, because `address` may be missing.

  ## Compound assignment and increments

  `+=`, `-=`, `*=`, `??=` and `++` work as usual. `x ??= value` assigns only when `x` is `null` or `undefined`, handy for filling defaults.
  ''', '''
  `nickname?: string` menandai **properti opsional**: tipenya `string | undefined`. Tanpa `??` atau `?.`, memakai `budi.address.city` akan menjadi error tipe, karena `address` mungkin tidak ada.

  ## Penugasan gabungan dan increment

  `+=`, `-=`, `*=`, `??=`, dan `++` bekerja seperti biasa. `x ??= nilai` memberi nilai hanya ketika `x` bernilai `null` atau `undefined`, berguna untuk mengisi nilai bawaan.
  '''),
  R('''
  let total = 0;
  total += 5;
  total *= 3;
  total++;
  let theme: string | undefined;
  theme ??= "dark";
  console.log(total, theme);
  '''),
], [
  Q(('What does `Math.floor(17 / 5)` give?', 'Apa hasil `Math.floor(17 / 5)`?'),
    [('3.4', '3,4'), ('3', '3'), ('4', '4')], 1,
    ('`/` gives 3.4; `Math.floor` rounds it down.', '`/` menghasilkan 3,4; `Math.floor` membulatkannya ke bawah.')),
  Q(('What does TypeScript say about `12000 * "items"`?', 'Apa kata TypeScript tentang `12000 * "items"`?'),
    [('It gives NaN', 'Hasilnya NaN'), ('It is a type error', 'Itu error tipe'), ('It gives "12000items"', 'Hasilnya "12000items"')], 1,
    ('Arithmetic operands must be numbers or bigints.', 'Operan aritmetika harus number atau bigint.')),
  Q(('What is `0 ?? 10`?', 'Berapa `0 ?? 10`?'),
    [('`0`', '`0`'), ('`10`', '`10`'), ('`null`', '`null`')], 0,
    ('`??` only replaces `null` and `undefined`; `0 || 10` would give 10.', '`??` hanya mengganti `null` dan `undefined`; `0 || 10` akan menghasilkan 10.')),
  Q(('What is the type of `user.nickname` when it is declared `nickname?: string`?', 'Apa tipe `user.nickname` jika dideklarasikan `nickname?: string`?'),
    [('`string`', '`string`'), ('`string | undefined`', '`string | undefined`'), ('`any`', '`any`')], 1,
    ('Optional means it may be missing.', 'Opsional berarti mungkin tidak ada.')),
])

lesson(L, 'strings', ('Strings and text', 'String dan teks'),
  ('Template literals, the most useful string methods, Unicode, and template literal types that describe the shape of a string.',
   'Template literal, method string yang paling berguna, Unicode, dan template literal type yang menggambarkan bentuk sebuah string.'),
  20, [
  M('''
  ## Writing strings

  Single quotes, double quotes and backticks all make a `string`. Backticks (template literals) can span lines and insert values with `${…}`. Strings are immutable: every method returns a new string.
  ''', '''
  ## Menulis string

  Tanda kutip tunggal, ganda, dan backtick semuanya membuat `string`. Backtick (template literal) bisa terdiri dari beberapa baris dan menyisipkan nilai dengan `${…}`. String tidak bisa diubah: setiap method mengembalikan string baru.
  '''),
  R('''
  const name = "Sari";
  const items: number = 3;
  const line: string = `${name} bought ${items} item${items === 1 ? "" : "s"}`;
  console.log(line, line.length);
  console.log(line[0], line.at(-1), line.toUpperCase());
  '''),
  M('''
  ## Useful methods

  | Method | What it does |
  | --- | --- |
  | `trim()`, `trimStart()`, `trimEnd()` | removes surrounding whitespace |
  | `toLowerCase()`, `toUpperCase()` | changes case |
  | `includes(s)`, `startsWith(s)`, `endsWith(s)` | tests for a piece of text |
  | `indexOf(s)` | position of `s`, or `-1` |
  | `slice(start, end)` | part of the string; negative positions count from the end |
  | `split(sep)`, `array.join(sep)` | text to array and back |
  | `replace(a, b)`, `replaceAll(a, b)` | substitutes text |
  | `padStart(n, c)`, `padEnd(n, c)` | pads to a width |
  | `repeat(n)` | repeats the text |

  The checker knows every method's parameters and result, so `"a,b".split(",")` is a `string[]` and a misspelt method name is caught before running.
  ''', '''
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
  '''),
  R('''
  const raw = "  Nasi Goreng, Mie Ayam, Sate  ";
  const menu: string[] = raw.trim().split(", ");
  console.log(menu);
  console.log(menu.join(" | "));
  console.log(raw.includes("Sate"), raw.trim().slice(0, 4), raw.trim().slice(-4));
  console.log("7".padStart(3, "0"), "ab".repeat(3), "a-b-c".replaceAll("-", "/"));
  '''),
  R('''
  const city = "Bandung";
  console.log(city.toUppercase());
  '''),
  M('''
  The error even suggests the right name (`toUpperCase`).

  ## Comparing and sorting text

  `===` compares exactly. For human ordering use `a.localeCompare(b)`, which returns a negative number, zero or a positive number and handles case and accents sensibly. Pass a locale such as `"id"` when the language matters.
  ''', '''
  Error-nya bahkan menyarankan nama yang benar (`toUpperCase`).

  ## Membandingkan dan mengurutkan teks

  `===` membandingkan secara persis. Untuk urutan yang wajar bagi manusia, pakai `a.localeCompare(b)`, yang mengembalikan angka negatif, nol, atau positif dan menangani huruf besar kecil serta aksen dengan masuk akal. Berikan locale seperti `"id"` jika bahasanya penting.
  '''),
  R('''
  const names = ["budi", "Ana", "Zaki", "élodie"];
  console.log(names.toSorted());
  console.log(names.toSorted((a, b) => a.localeCompare(b)));
  console.log("a".localeCompare("B"), "same" === "same");
  '''),
  M('''
  ## Unicode

  A JavaScript string is a sequence of UTF-16 code units. Most characters take one unit, but emoji and some others take two, so `length` can surprise you. Spread the string (`[...text]`) to count characters by code point.

  ## Template literal types

  Types can describe the **shape** of a string too. A template literal type such as `` `#${string}` `` accepts any string that starts with `#`, and a union inside it expands to every combination.
  ''', '''
  ## Unicode

  String JavaScript adalah rangkaian unit kode UTF-16. Sebagian besar karakter memakai satu unit, tetapi emoji dan beberapa karakter lain memakai dua, sehingga `length` bisa mengejutkan. Sebar string-nya (`[...teks]`) untuk menghitung karakter menurut code point.

  ## Template literal type

  Tipe juga bisa menggambarkan **bentuk** sebuah string. Template literal type seperti `` `#${string}` `` menerima string apa pun yang diawali `#`, dan union di dalamnya diperluas menjadi setiap kombinasi.
  '''),
  R('''
  const word = "kopi🍵";
  console.log(word.length, [...word].length);

  type Tag = `#${string}`;
  type Size = "s" | "m";
  type Variant = `${Size}-${"red" | "blue"}`;   // "s-red" | "s-blue" | "m-red" | "m-blue"

  const tag: Tag = "#home";
  const variant: Variant = "m-blue";
  console.log(tag, variant);
  '''),
], [
  Q(('What does `"Nasi Goreng".slice(-6)` give?', 'Apa hasil `"Nasi Goreng".slice(-6)`?'),
    [('`"Nasi G"`', '`"Nasi G"`'), ('`"Goreng"`', '`"Goreng"`'), ('`" Goreng"`', '`" Goreng"`')], 1,
    ('Negative positions count from the end.', 'Posisi negatif dihitung dari belakang.')),
  Q(('What type does `"a,b".split(",")` have?', 'Apa tipe `"a,b".split(",")`?'),
    [('`string`', '`string`'), ('`string[]`', '`string[]`'), ('`any[]`', '`any[]`')], 1,
    ('The standard library declares the result type of each method.', 'Pustaka standar mendeklarasikan tipe hasil setiap method.')),
  Q(('Which sorts names the way people expect?', 'Mana yang mengurutkan nama seperti yang diharapkan orang?'),
    [('`names.sort()`', '`names.sort()`'), ('`names.sort((a, b) => a.localeCompare(b))`', '`names.sort((a, b) => a.localeCompare(b))`'), ('`names.reverse()`', '`names.reverse()`')], 1,
    ('The default sort compares UTF-16 codes, so capitals come first.', 'Pengurutan bawaan membandingkan kode UTF-16, sehingga huruf kapital lebih dulu.')),
  Q(('Which value fits the type `` `#${string}` ``?', 'Nilai mana yang cocok dengan tipe `` `#${string}` ``?'),
    [('`"home"`', '`"home"`'), ('`"#home"`', '`"#home"`'), ('`42`', '`42`')], 1,
    ('It must be a string that starts with `#`.', 'Harus string yang diawali `#`.')),
])
