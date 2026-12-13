import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'typescript'

exam(L, 'intro', [
  Q(('What does the TypeScript compiler produce from your `.ts` file?', 'Apa yang dihasilkan compiler TypeScript dari file `.ts`-mu?'),
    [('Machine code', 'Kode mesin'), ('Plain JavaScript without the types', 'JavaScript biasa tanpa tipe'), ('Bytecode for a TypeScript VM', 'Bytecode untuk VM TypeScript')], 1,
    ('Types are checked and then erased.', 'Tipe diperiksa lalu dihapus.')),
  Q(('A type error is reported. On this page, which lines run?', 'Sebuah error tipe dilaporkan. Di halaman ini, baris mana yang berjalan?'),
    [('Lines before the error', 'Baris sebelum error'), ('None', 'Tidak ada'), ('All except the bad line', 'Semua kecuali baris yang salah')], 1,
    ('The check happens before running.', 'Pemeriksaan terjadi sebelum berjalan.')),
  Q(('In `main.ts:3:1 - error TS2322`, what is `3`?', 'Di `main.ts:3:1 - error TS2322`, apa itu `3`?'),
    [('The error count', 'Jumlah error'), ('The line number', 'Nomor baris'), ('The severity', 'Tingkat keparahan')], 1,
    ('File, line, column, then the error code.', 'File, baris, kolom, lalu kode error.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line and print exactly three lines: `Hello, <name>!`, `Welcome to TypeScript.` and `<name> has <n> letters.` where `n` is the length of the name.
    ''', '''
    Baca nama dari baris pertama lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to TypeScript.`, dan `<nama> has <n> letters.` dengan `n` panjang nama itu.
    '''),
    '''
    const name: string = prompt() ?? "";
    @TODO@
    ''',
    '''
    const name: string = prompt() ?? "";
    console.log(`Hello, ${name}!`);
    console.log("Welcome to TypeScript.");
    console.log(`${name} has ${name.length} letters.`);
    ''',
    [('Sari\n', 'Hello, Sari!\nWelcome to TypeScript.\nSari has 4 letters.\n'), ('Budi Santoso\n', 'Hello, Budi Santoso!\nWelcome to TypeScript.\nBudi Santoso has 12 letters.\n'), ('X\n', 'Hello, X!\nWelcome to TypeScript.\nX has 1 letters.\n')],
    ('''
    **Theory.** `prompt()` returns `string | null`; `?? ""` turns the "no input" case into an empty string, so `name` is a plain `string` and `.length` is allowed.

    **Practice.** Template literals put values into text without `+`. Output is compared line by line, so spelling and punctuation must match exactly.
    ''', '''
    **Teori.** `prompt()` mengembalikan `string | null`; `?? ""` mengubah kasus "tidak ada input" menjadi string kosong, sehingga `name` bertipe `string` biasa dan `.length` diizinkan.

    **Praktik.** Template literal menaruh nilai ke dalam teks tanpa `+`. Output dibandingkan baris demi baris, jadi ejaan dan tanda baca harus persis sama.
    ''')),
  T(('Fix the type error', 'Perbaiki error tipe'),
    ('''
    The starter does not compile: `total` is declared as `string` but holds a number. Fix the declaration so the program reads two numbers (one per line) and prints `total: <sum>`.
    ''', '''
    Kode awal tidak terkompilasi: `total` dideklarasikan sebagai `string` tetapi berisi angka. Perbaiki deklarasinya agar program membaca dua angka (satu per baris) lalu mencetak `total: <jumlah>`.
    '''),
    '''
    const a = Number(prompt());
    const b = Number(prompt());
    @TODO@
    const total: string = String(a + b);
    console.log(`total: ${total}`);
    ''',
    '''
    const a = Number(prompt());
    const b = Number(prompt());
    const total: number = a + b;
    console.log(`total: ${total}`);
    ''',
    [('2\n3\n', 'total: 5\n'), ('10\n-4\n', 'total: 6\n'), ('0.5\n0.25\n', 'total: 0.75\n')],
    ('''
    **Theory.** An annotation is a promise about what a name holds; the checker rejects any value that breaks it. Here the honest type of `a + b` is `number`.

    **Practice.** The starter "fixes" the error with `String(...)`, which compiles; the clean fix is to declare the type that matches the value (or leave it out and let inference work).
    ''', '''
    **Teori.** Anotasi adalah janji tentang isi sebuah nama; pemeriksa menolak nilai apa pun yang melanggarnya. Di sini tipe yang jujur untuk `a + b` adalah `number`.

    **Praktik.** Kode awal "memperbaiki" error dengan `String(...)`, yang memang terkompilasi; perbaikan yang bersih adalah mendeklarasikan tipe yang sesuai dengan nilainya (atau menghapusnya dan membiarkan inferensi bekerja).
    ''')),
])

exam(L, 'variables', [
  Q(('What type does `const city = "Bandung"` have?', 'Apa tipe `const city = "Bandung"`?'),
    [('`string`', '`string`'), ('The literal type `"Bandung"`', 'Tipe literal `"Bandung"`'), ('`any`', '`any`')], 1,
    ('A `const` keeps its exact literal type.', 'Sebuah `const` mempertahankan tipe literal persisnya.')),
  Q(('Which is safer for data whose shape you do not know yet?', 'Mana yang lebih aman untuk data yang bentuknya belum kamu ketahui?'),
    [('`any`', '`any`'), ('`unknown`', '`unknown`'), ('`object`', '`object`')], 1,
    ('`unknown` must be narrowed before use.', '`unknown` harus dipersempit sebelum dipakai.')),
  Q(('What does `Number("12px")` give?', 'Apa hasil `Number("12px")`?'),
    [('`12`', '`12`'), ('`NaN`', '`NaN`'), ('An error', 'Error')], 1,
    ('`parseInt("12px")` would give 12.', '`parseInt("12px")` akan menghasilkan 12.')),
  Q(('Which assignment fails for `let size: "s" | "m" | "l"`?', 'Penugasan mana yang gagal untuk `let size: "s" | "m" | "l"`?'),
    [('`size = "m"`', '`size = "m"`'), ('`size = "xl"`', '`size = "xl"`'), ('`size = "s"`', '`size = "s"`')], 1,
    ('Only the listed literals are allowed.', 'Hanya literal yang terdaftar yang diizinkan.')),
], [
  T(('Safe number', 'Angka yang aman'),
    ('''
    Each line holds some text. Print `<n> doubled is <2n>` when the line is a number, otherwise `"<text>" is not a number`. Use `Number` and `Number.isNaN`; treat an empty line as not a number.
    ''', '''
    Setiap baris berisi teks. Cetak `<n> doubled is <2n>` jika barisnya angka, selain itu `"<teks>" is not a number`. Pakai `Number` dan `Number.isNaN`; anggap baris kosong bukan angka.
    '''),
    '''
    let line: string | null;
    while ((line = prompt()) !== null) {
      @TODO@
    }
    ''',
    '''
    let line: string | null;
    while ((line = prompt()) !== null) {
      const n = Number(line);
      if (line.trim() === "" || Number.isNaN(n)) console.log(`"${line}" is not a number`);
      else console.log(`${n} doubled is ${n * 2}`);
    }
    ''',
    [('21\n', '21 doubled is 42\n'), ('abc\n3.5\n', '"abc" is not a number\n3.5 doubled is 7\n'), ('-4\n12px\n', '-4 doubled is -8\n"12px" is not a number\n')],
    ('''
    **Theory.** Converting never changes a type by itself: `Number(text)` returns a `number`, which may be `NaN`. `NaN` is the one value not equal to itself, so test it with `Number.isNaN`.

    **Practice.** `Number("")` is `0`, not `NaN`, which is why an empty line needs its own check. Inside the loop `line` is `string`, because the condition removed `null`.
    ''', '''
    **Teori.** Mengonversi tidak pernah mengubah tipe dengan sendirinya: `Number(teks)` mengembalikan `number`, yang mungkin `NaN`. `NaN` adalah satu-satunya nilai yang tidak sama dengan dirinya sendiri, jadi uji dengan `Number.isNaN`.

    **Praktik.** `Number("")` bernilai `0`, bukan `NaN`, itulah sebabnya baris kosong perlu pemeriksaan sendiri. Di dalam loop `line` bertipe `string`, karena kondisinya sudah menyingkirkan `null`.
    ''')),
  T(('Describe the value', 'Jelaskan nilainya'),
    ('''
    Write `describe(value: unknown): string` returning `number <v>`, `string "<v>"` (with quotes), `boolean <v>`, `null` or `other` for anything else. The program parses each input line as JSON and prints the description.
    ''', '''
    Tulis `describe(value: unknown): string` yang mengembalikan `number <v>`, `string "<v>"` (dengan tanda kutip), `boolean <v>`, `null`, atau `other` untuk lainnya. Program mengurai setiap baris input sebagai JSON lalu mencetak penjelasannya.
    '''),
    '''
    function describe(value: unknown): string {
      @TODO@
      return "other";
    }

    let line: string | null;
    while ((line = prompt()) !== null) console.log(describe(JSON.parse(line)));
    ''',
    '''
    function describe(value: unknown): string {
      if (value === null) return "null";
      if (typeof value === "number") return `number ${value}`;
      if (typeof value === "string") return `string "${value}"`;
      if (typeof value === "boolean") return `boolean ${value}`;
      return "other";
    }

    let line: string | null;
    while ((line = prompt()) !== null) console.log(describe(JSON.parse(line)));
    ''',
    [('42\n', 'number 42\n'), ('"hi"\ntrue\nnull\n', 'string "hi"\nboolean true\nnull\n'), ('[1,2]\n{"a":1}\n-0.5\n', 'other\nother\nnumber -0.5\n')],
    ('''
    **Theory.** `unknown` allows nothing until you check it. `typeof` narrows to `number`, `string` or `boolean`; `typeof null` is `"object"`, so `null` needs an equality check.

    **Practice.** Check `null` first, then each primitive, and let everything else fall through to `other`. This is exactly how you should treat parsed JSON in real code.
    ''', '''
    **Teori.** `unknown` tidak mengizinkan apa pun sampai kamu memeriksanya. `typeof` mempersempit menjadi `number`, `string`, atau `boolean`; `typeof null` bernilai `"object"`, jadi `null` butuh pemeriksaan kesamaan.

    **Praktik.** Periksa `null` lebih dulu, lalu setiap tipe primitif, dan biarkan sisanya jatuh ke `other`. Beginilah seharusnya kamu memperlakukan JSON hasil urai di kode sungguhan.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `7 % 3`?', 'Berapa `7 % 3`?'),
    [('`2.33`', '`2,33`'), ('`1`', '`1`'), ('`2`', '`2`')], 1,
    ('`%` is the remainder.', '`%` adalah sisa bagi.')),
  Q(('What does `"" ?? "x"` give?', 'Apa hasil `"" ?? "x"`?'),
    [('`""`', '`""`'), ('`"x"`', '`"x"`'), ('`null`', '`null`')], 0,
    ('`??` only replaces `null` and `undefined`.', '`??` hanya mengganti `null` dan `undefined`.')),
  Q(('Why does TypeScript reject `count === "5"` when `count: number`?', 'Mengapa TypeScript menolak `count === "5"` ketika `count: number`?'),
    [('`===` is not allowed on numbers', '`===` tidak boleh untuk angka'), ('The comparison can never be true', 'Perbandingannya tidak mungkin benar'), ('Strings need `==`', 'String butuh `==`')], 1,
    ('Types with no overlap cannot be equal.', 'Tipe yang tidak beririsan tidak mungkin sama.')),
], [
  T(('Change in coins', 'Uang kembalian dalam koin'),
    ('''
    Read an amount of rupiah (a whole number). Using as many 1000 coins as possible, then 500, then 100, print one line per coin type used, `<coin> x <count>`, largest first, then `rest <r>` for what is left (always printed).
    ''', '''
    Baca jumlah rupiah (bilangan bulat). Dengan memakai koin 1000 sebanyak mungkin, lalu 500, lalu 100, cetak satu baris per jenis koin yang dipakai, `<koin> x <jumlah>`, dari yang terbesar, lalu `rest <r>` untuk sisanya (selalu dicetak).
    '''),
    '''
    let amount = Number(prompt());
    const coins: number[] = [1000, 500, 100];
    @TODO@
    console.log(`rest ${amount}`);
    ''',
    '''
    let amount = Number(prompt());
    const coins: number[] = [1000, 500, 100];
    for (const coin of coins) {
      const count = Math.floor(amount / coin);
      if (count > 0) console.log(`${coin} x ${count}`);
      amount %= coin;
    }
    console.log(`rest ${amount}`);
    ''',
    [('2750\n', '1000 x 2\n500 x 1\n100 x 2\nrest 50\n'), ('99\n', 'rest 99\n'), ('600\n', '500 x 1\n100 x 1\nrest 0\n')],
    ('''
    **Theory.** `Math.floor(a / b)` is whole-number division and `a % b` the remainder; together they split an amount. `%=` updates the variable in place.

    **Practice.** Work from the largest coin down, skip coins with a count of 0, and print the remainder last. `let` is needed because `amount` changes.
    ''', '''
    **Teori.** `Math.floor(a / b)` adalah pembagian bilangan bulat dan `a % b` sisanya; bersama-sama keduanya membagi sebuah jumlah. `%=` memperbarui variabelnya di tempat.

    **Praktik.** Kerjakan dari koin terbesar ke bawah, lewati koin yang jumlahnya 0, dan cetak sisanya di akhir. `let` dibutuhkan karena `amount` berubah.
    ''')),
  T(('Display name', 'Nama tampilan'),
    ('''
    Each line is a JSON object with `name` and optionally `nickname` and `city`. Print `<display> (<city>)` where display is the nickname if present (even if empty) else the name, and city is `unknown` when missing. Use `??`.
    ''', '''
    Setiap baris adalah objek JSON dengan `name` dan opsional `nickname` serta `city`. Cetak `<tampilan> (<kota>)` dengan tampilan berupa nickname jika ada (meskipun kosong), selain itu name, dan kota bernilai `unknown` jika tidak ada. Pakai `??`.
    '''),
    '''
    type Person = { name: string; nickname?: string; city?: string };

    function display(p: Person): string {
      @TODO@
      return p.name;
    }

    let line: string | null;
    while ((line = prompt()) !== null) console.log(display(JSON.parse(line) as Person));
    ''',
    '''
    type Person = { name: string; nickname?: string; city?: string };

    function display(p: Person): string {
      return `${p.nickname ?? p.name} (${p.city ?? "unknown"})`;
    }

    let line: string | null;
    while ((line = prompt()) !== null) console.log(display(JSON.parse(line) as Person));
    ''',
    [('{"name":"Ana","city":"Medan"}\n', 'Ana (Medan)\n'), ('{"name":"Budi","nickname":"Bud"}\n', 'Bud (unknown)\n'), ('{"name":"Cici","nickname":"","city":"Solo"}\n', ' (Solo)\n')],
    ('''
    **Theory.** Optional properties have type `T | undefined`. `a ?? b` keeps `a` unless it is `null` or `undefined`, so an empty nickname is kept, unlike with `||`.

    **Practice.** One template literal with two `??` expressions does the job. The `as Person` cast trusts the input; lesson 15 shows how to check it instead.
    ''', '''
    **Teori.** Properti opsional bertipe `T | undefined`. `a ?? b` mempertahankan `a` kecuali nilainya `null` atau `undefined`, sehingga nickname kosong tetap dipakai, berbeda dengan `||`.

    **Praktik.** Satu template literal dengan dua ekspresi `??` sudah cukup. Cast `as Person` memercayai input; pelajaran 15 menunjukkan cara memeriksanya.
    ''')),
])

exam(L, 'strings', [
  Q(('What does `"  Hai  ".trim().length` give?', 'Berapa `"  Hai  ".trim().length`?'),
    [('`7`', '`7`'), ('`3`', '`3`'), ('`5`', '`5`')], 1,
    ('`trim` removes the spaces at both ends.', '`trim` membuang spasi di kedua ujung.')),
  Q(('Which value fits `` type Id = `user-${number}` ``?', 'Nilai mana yang cocok dengan `` type Id = `user-${number}` ``?'),
    [('`"user-42"`', '`"user-42"`'), ('`"user-ana"`', '`"user-ana"`'), ('`42`', '`42`')], 0,
    ('The part after `user-` must look like a number.', 'Bagian setelah `user-` harus berbentuk angka.')),
  Q(('Why is `"🍵".length` equal to 2?', 'Mengapa `"🍵".length` bernilai 2?'),
    [('It is a bug', 'Itu bug'), ('The emoji takes two UTF-16 code units', 'Emoji itu memakai dua unit kode UTF-16'), ('Emoji count double on purpose', 'Emoji sengaja dihitung ganda')], 1,
    ('`[...s].length` counts code points.', '`[...s].length` menghitung code point.')),
], [
  T(('Title case', 'Huruf awal kapital'),
    ('''
    For each line, print it in title case: every word (separated by single spaces) gets an upper-case first letter and lower-case rest. Leading and trailing spaces are removed first.
    ''', '''
    Untuk setiap baris, cetak dalam bentuk huruf awal kapital: setiap kata (dipisah satu spasi) mendapat huruf pertama kapital dan sisanya huruf kecil. Spasi di awal dan akhir dibuang lebih dulu.
    '''),
    '''
    function titleCase(text: string): string {
      @TODO@
      return text;
    }

    let line: string | null;
    while ((line = prompt()) !== null) console.log(titleCase(line));
    ''',
    '''
    function titleCase(text: string): string {
      return text
        .trim()
        .split(" ")
        .map((w) => w.slice(0, 1).toUpperCase() + w.slice(1).toLowerCase())
        .join(" ");
    }

    let line: string | null;
    while ((line = prompt()) !== null) console.log(titleCase(line));
    ''',
    [('nasi goreng spesial\n', 'Nasi Goreng Spesial\n'), ('  hELLO wORLD  \n', 'Hello World\n'), ('a\nTYPESCRIPT is fun\n', 'A\nTypescript Is Fun\n')],
    ('''
    **Theory.** Strings are immutable: `trim`, `split`, `slice`, `toUpperCase` and `join` each return a new value, so the steps chain naturally.

    **Practice.** `w.slice(0, 1)` is safe on an empty word (it gives `""`), where `w[0].toUpperCase()` would fail. The checker infers `string[]` after `split` and `string` after `join`.
    ''', '''
    **Teori.** String tidak bisa diubah: `trim`, `split`, `slice`, `toUpperCase`, dan `join` masing-masing mengembalikan nilai baru, sehingga langkah-langkahnya bisa dirangkai dengan alami.

    **Praktik.** `w.slice(0, 1)` aman untuk kata kosong (hasilnya `""`), sedangkan `w[0].toUpperCase()` akan gagal. Pemeriksa menyimpulkan `string[]` setelah `split` dan `string` setelah `join`.
    ''')),
  T(('Hashtags', 'Hashtag'),
    ('''
    Write `tags(text: string): `#${string}`[]` returning the words of a line that start with `#` and have at least one more character, lower-cased, without duplicates, in first-seen order. Print them joined with `, `, or `(none)`.
    ''', '''
    Tulis `tags(text: string): `#${string}`[]` yang mengembalikan kata-kata dalam sebuah baris yang diawali `#` dan punya minimal satu karakter lagi, dalam huruf kecil, tanpa duplikat, sesuai urutan pertama muncul. Cetak gabungannya dengan `, `, atau `(none)`.
    '''),
    '''
    type Tag = `#${string}`;

    function tags(text: string): Tag[] {
      @TODO@
      return [];
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const found = tags(line);
      console.log(found.length ? found.join(", ") : "(none)");
    }
    ''',
    '''
    type Tag = `#${string}`;

    const isTag = (w: string): w is Tag => w.startsWith("#") && w.length > 1;

    function tags(text: string): Tag[] {
      const words = text.split(" ").map((w) => w.toLowerCase()).filter(isTag);
      return [...new Set(words)];
    }

    let line: string | null;
    while ((line = prompt()) !== null) {
      const found = tags(line);
      console.log(found.length ? found.join(", ") : "(none)");
    }
    ''',
    [('Belajar #TypeScript di #rumah #typescript\n', '#typescript, #rumah\n'), ('no tags here\n', '(none)\n'), ('# #a #B #a\n', '#a, #b\n')],
    ('''
    **Theory.** A template literal type describes the shape of a string. A type guard (`w is Tag`) lets `filter` narrow `string[]` to `Tag[]`, so the return type is satisfied without a cast.

    **Practice.** Lower-case before removing duplicates, so `#TypeScript` and `#typescript` count once. A `Set` keeps the first-seen order, and a lone `#` is excluded by the length check.
    ''', '''
    **Teori.** Template literal type menggambarkan bentuk sebuah string. Type guard (`w is Tag`) memungkinkan `filter` mempersempit `string[]` menjadi `Tag[]`, sehingga tipe kembali terpenuhi tanpa cast.

    **Praktik.** Ubah ke huruf kecil sebelum membuang duplikat, agar `#TypeScript` dan `#typescript` dihitung sekali. `Set` mempertahankan urutan pertama muncul, dan `#` sendirian tersingkir oleh pemeriksaan panjang.
    ''')),
])
