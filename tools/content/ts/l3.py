import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'typescript'

lesson(L, 'collections', ('Lists, arrays and tuples', 'List, array, dan tuple'),
  ('Typed arrays (T[]), readonly arrays, tuples with labels, adding, removing, searching and sorting, and the non-copying versions of sort and reverse.',
   'Array bertipe (T[]), array readonly, tuple berlabel, menambah, menghapus, mencari, dan mengurutkan, serta versi tanpa-salin dari sort dan reverse.'),
  25, [
  M('''
  ## Array types

  `number[]` (or `Array<number>`) is an array of numbers. An empty array needs a type, otherwise the checker cannot know what goes in it. Arrays grow and shrink; indexing past the end gives `undefined` at run time.
  ''', '''
  ## Tipe array

  `number[]` (atau `Array<number>`) adalah array berisi angka. Array kosong butuh tipe, kalau tidak pemeriksa tidak bisa tahu isinya apa. Array bisa bertambah dan berkurang; mengakses indeks di luar ujungnya menghasilkan `undefined` saat berjalan.
  '''),
  D('list-index'),
  R('''
  const scores: number[] = [78, 92, 85];
  const names: string[] = [];
  names.push("Ana", "Budi");
  scores.push(66);
  console.log(scores, scores.length, scores[0], scores.at(-1));
  console.log(names, names.includes("Ana"), names.indexOf("Cici"));
  '''),
  M('''
  The element type is enforced on every change:
  ''', '''
  Tipe elemen ditegakkan pada setiap perubahan:
  '''),
  R('''
  const scores: number[] = [78, 92];
  scores.push("90");
  '''),
  M('''
  ## Adding and removing

  | Method | Effect |
  | --- | --- |
  | `push(x)`, `pop()` | add or remove at the end |
  | `unshift(x)`, `shift()` | add or remove at the start |
  | `splice(i, n, ...items)` | remove `n` items at `i`, optionally inserting others |
  | `slice(a, b)` | copy a part, leaving the array unchanged |
  | `concat(...)`, `[...a, ...b]` | join arrays into a new one |

  `pop()` and `shift()` return `T | undefined`, because the array may be empty.
  ''', '''
  ## Menambah dan menghapus

  | Method | Efek |
  | --- | --- |
  | `push(x)`, `pop()` | menambah atau menghapus di akhir |
  | `unshift(x)`, `shift()` | menambah atau menghapus di awal |
  | `splice(i, n, ...item)` | menghapus `n` item di `i`, bisa sambil menyisipkan item lain |
  | `slice(a, b)` | menyalin sebagian, array aslinya tidak berubah |
  | `concat(...)`, `[...a, ...b]` | menggabungkan array menjadi array baru |

  `pop()` dan `shift()` mengembalikan `T | undefined`, karena array-nya mungkin kosong.
  '''),
  R('''
  const queue: string[] = ["Ana", "Budi", "Cici", "Dedi"];
  const first = queue.shift();          // string | undefined
  queue.splice(1, 1, "Eka", "Fajar");   // remove "Cici", insert two
  console.log(first ?? "nobody", queue);
  console.log(queue.slice(0, 2), [...queue, "Gita"].length, queue.length);
  '''),
  M('''
  ## Searching and sorting

  `find` returns the first match or `undefined`; `findIndex` its position or `-1`; `some` and `every` answer yes or no. `sort` changes the array in place and, without a compare function, sorts as text, so `[10, 9, 1]` becomes `[1, 10, 9]`. Always pass `(a, b) => a - b` for numbers. `toSorted` and `toReversed` return a new array and leave the original alone.
  ''', '''
  ## Mencari dan mengurutkan

  `find` mengembalikan kecocokan pertama atau `undefined`; `findIndex` posisinya atau `-1`; `some` dan `every` menjawab ya atau tidak. `sort` mengubah array di tempat dan, tanpa fungsi pembanding, mengurutkan sebagai teks, sehingga `[10, 9, 1]` menjadi `[1, 10, 9]`. Selalu berikan `(a, b) => a - b` untuk angka. `toSorted` dan `toReversed` mengembalikan array baru dan membiarkan aslinya.
  '''),
  R('''
  const nums = [10, 9, 1, 25];
  console.log(nums.toSorted(), nums.toSorted((a, b) => a - b), nums);
  type Product = { name: string; price: number };
  const products: Product[] = [{ name: "tea", price: 5000 }, { name: "cake", price: 18000 }, { name: "rice", price: 12000 }];
  const cheapFirst = products.toSorted((a, b) => a.price - b.price).map((p) => p.name);
  const pricey = products.find((p) => p.price > 15000);
  console.log(cheapFirst, pricey?.name, products.some((p) => p.price < 1000), products.every((p) => p.price > 0));
  '''),
  M('''
  ## readonly arrays

  `readonly string[]` (or `ReadonlyArray<string>`) has no `push`, `sort` or index assignment. Use it for parameters a function only reads: callers then know their array will not be changed.
  ''', '''
  ## Array readonly

  `readonly string[]` (atau `ReadonlyArray<string>`) tidak punya `push`, `sort`, atau penugasan indeks. Pakai untuk parameter yang hanya dibaca fungsi: pemanggil jadi tahu array mereka tidak akan diubah.
  '''),
  R('''
  function longest(words: readonly string[]): string {
    return words.toSorted((a, b) => b.length - a.length)[0] ?? "";
  }
  function sortInPlace(words: readonly string[]): void {
    words.sort();
  }
  console.log(longest(["fig", "banana", "kiwi"]));
  '''),
  M('''
  ## Tuples

  A **tuple** is an array with a fixed length and a type per position: `[string, number]`. Labels such as `[name: string, age: number]` document each position. Tuples are handy for returning a few values at once; for more than three, an object with named properties is clearer.
  ''', '''
  ## Tuple

  **Tuple** adalah array dengan panjang tetap dan tipe untuk setiap posisi: `[string, number]`. Label seperti `[name: string, age: number]` mendokumentasikan setiap posisi. Tuple berguna untuk mengembalikan beberapa nilai sekaligus; untuk lebih dari tiga, objek dengan properti bernama lebih jelas.
  '''),
  R('''
  type Range = [min: number, max: number];

  function minMax(values: number[]): Range {
    return [Math.min(...values), Math.max(...values)];
  }
  const [lo, hi] = minMax([7, 3, 9, 4]);
  console.log(lo, hi, hi - lo);

  const pairs: [string, number][] = [["a", 1], ["b", 2]];
  for (const [letter, n] of pairs) console.log(letter.repeat(n));
  '''),
  M('''
  ## Two dimensions

  An array of arrays is a grid: `number[][]`. Build each row separately (`Array.from` with a function); `Array(3).fill([])` would put the **same** array in every slot.
  ''', '''
  ## Dua dimensi

  Array berisi array adalah grid: `number[][]`. Bangun setiap baris secara terpisah (`Array.from` dengan fungsi); `Array(3).fill([])` akan menaruh array yang **sama** di setiap slot.
  '''),
  R('''
  const rows = 3, cols = 4;
  const grid: number[][] = Array.from({ length: rows }, (_, r) =>
    Array.from({ length: cols }, (_, c) => r * cols + c),
  );
  for (const row of grid) console.log(row.map((v) => String(v).padStart(3)).join(""));
  console.log("column 2:", grid.map((row) => row[2]));
  '''),
], [
  Q(('Why does `const xs = []` followed by `xs.push(1)` deserve a type?', 'Mengapa `const xs = []` lalu `xs.push(1)` sebaiknya diberi tipe?'),
    [('Empty arrays cannot hold numbers', 'Array kosong tidak bisa menampung angka'), ('Otherwise the checker cannot know the element type; write `const xs: number[] = []`', 'Kalau tidak, pemeriksa tidak tahu tipe elemennya; tulis `const xs: number[] = []`'), ('`push` needs it', '`push` membutuhkannya')], 1,
    ('Annotate empty collections.', 'Beri anotasi pada koleksi kosong.')),
  Q(('What does `[10, 9, 1].toSorted()` give?', 'Apa hasil `[10, 9, 1].toSorted()`?'),
    [('`[1, 9, 10]`', '`[1, 9, 10]`'), ('`[1, 10, 9]`', '`[1, 10, 9]`'), ('`[10, 9, 1]`', '`[10, 9, 1]`')], 1,
    ('Without a compare function it sorts as text.', 'Tanpa fungsi pembanding ia mengurutkan sebagai teks.')),
  Q(('What does `readonly string[]` prevent?', 'Apa yang dicegah `readonly string[]`?'),
    [('Reading elements', 'Membaca elemen'), ('Changing the array, such as `push` or `sort`', 'Mengubah array, seperti `push` atau `sort`'), ('Passing it to functions', 'Mengopernya ke fungsi')], 1,
    ('It is checked at compile time only.', 'Diperiksa hanya saat kompilasi.')),
  Q(('What is `[name: string, age: number]`?', 'Apa itu `[name: string, age: number]`?'),
    [('An object type', 'Tipe objek'), ('A labelled tuple type', 'Tipe tuple berlabel'), ('A function type', 'Tipe fungsi')], 1,
    ('A fixed-length array with a type per position.', 'Array dengan panjang tetap dan tipe di setiap posisi.')),
])

lesson(L, 'maps-sets', ('Maps, dictionaries and sets', 'Map, dictionary, dan set'),
  ('Object types and Record, index signatures, Map<K, V> and Set<T>, counting and grouping, and choosing between an object and a Map.',
   'Tipe objek dan Record, index signature, Map<K, V> dan Set<T>, menghitung dan mengelompokkan, serta memilih antara objek dan Map.'),
  25, [
  M('''
  ## Objects as dictionaries

  When the keys are known in advance, describe the object with a type. When any string can be a key, use `Record<string, V>` (or an index signature `{ [key: string]: V }`). Reading an unknown key gives `undefined` at run time, but the type still says `V`; the `noUncheckedIndexedAccess` compiler option makes such reads `V | undefined` so you have to check them.
  ''', '''
  ## Objek sebagai dictionary

  Ketika kuncinya sudah diketahui sebelumnya, gambarkan objeknya dengan tipe. Ketika string apa pun bisa menjadi kunci, pakai `Record<string, V>` (atau index signature `{ [key: string]: V }`). Membaca kunci yang tidak ada menghasilkan `undefined` saat berjalan, tetapi tipenya tetap `V`; opsi compiler `noUncheckedIndexedAccess` membuat pembacaan seperti itu bertipe `V | undefined` sehingga kamu harus memeriksanya.
  '''),
  D('hash-buckets'),
  R('''
  type Level = "beginner" | "intermediate" | "advanced";
  const minutes: Record<Level, number> = { beginner: 15, intermediate: 25, advanced: 40 };
  const stock: Record<string, number> = { rice: 25, salt: 4 };

  stock["coffee"] = 7;
  stock.salt -= 1;
  console.log(minutes.advanced, stock, "tea" in stock, stock["tea"] ?? 0);
  console.log(Object.keys(stock), Object.values(stock));
  '''),
  M('''
  `Record<Level, number>` must have **every** level: leave one out and it is a type error. That makes it a good fit for lookup tables keyed by a union.

  ## Map

  `Map<K, V>` is a real dictionary: keys of any type (numbers, objects), insertion order kept, `size`, and no clash with built-in property names. `get` returns `V | undefined`, so the checker makes you handle a missing key.
  ''', '''
  `Record<Level, number>` harus punya **setiap** level: hilangkan satu dan itu menjadi error tipe. Itu membuatnya cocok untuk tabel pencarian dengan kunci berupa union.

  ## Map

  `Map<K, V>` adalah dictionary sungguhan: kunci bertipe apa saja (angka, objek), urutan penambahan terjaga, ada `size`, dan tidak bentrok dengan nama properti bawaan. `get` mengembalikan `V | undefined`, sehingga pemeriksa memaksamu menangani kunci yang tidak ada.
  '''),
  R('''
  const prices = new Map<string, number>([["tea", 5000], ["cake", 18000]]);
  prices.set("rice", 12000);
  prices.delete("cake");

  const tea = prices.get("tea");      // number | undefined
  console.log(tea !== undefined ? tea * 2 : "no tea");
  console.log(prices.get("milk") ?? 0, prices.has("rice"), prices.size);
  for (const [item, price] of prices) console.log(item, price);
  console.log([...prices.keys()]);
  '''),
  M('''
  ## Counting and grouping

  Two everyday jobs: counting how often something appears, and grouping items by a key. `Map.groupBy` (and `Object.groupBy`) do the grouping in one call.
  ''', '''
  ## Menghitung dan mengelompokkan

  Dua pekerjaan sehari-hari: menghitung seberapa sering sesuatu muncul, dan mengelompokkan item menurut kunci. `Map.groupBy` (dan `Object.groupBy`) melakukan pengelompokan dalam satu panggilan.
  '''),
  R('''
  const words = "the cat and the hat and the bat".split(" ");
  const counts = new Map<string, number>();
  for (const w of words) counts.set(w, (counts.get(w) ?? 0) + 1);
  const top = [...counts].toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
  console.log(top.slice(0, 3));

  type Sale = { city: string; amount: number };
  const sales: Sale[] = [
    { city: "Bandung", amount: 120 },
    { city: "Medan", amount: 80 },
    { city: "Bandung", amount: 45 },
  ];
  const byCity = Map.groupBy(sales, (s) => s.city);
  for (const [city, list] of byCity) {
    console.log(city, list.length, list.reduce((sum, s) => sum + s.amount, 0));
  }
  '''),
  M('''
  ## Set

  `Set<T>` holds unique values with fast `has`. Newer methods compute set algebra directly: `union`, `intersection`, `difference`, `symmetricDifference`, `isSubsetOf`.
  ''', '''
  ## Set

  `Set<T>` menyimpan nilai unik dengan `has` yang cepat. Method yang lebih baru menghitung aljabar himpunan secara langsung: `union`, `intersection`, `difference`, `symmetricDifference`, `isSubsetOf`.
  '''),
  R('''
  const morning = new Set<string>(["Ana", "Budi", "Cici"]);
  const evening = new Set<string>(["Cici", "Dedi"]);
  morning.add("Ana");   // already there
  console.log(morning.size, morning.has("Budi"));
  console.log([...morning.intersection(evening)], [...morning.union(evening)]);
  console.log([...morning.difference(evening)], new Set(["Cici"]).isSubsetOf(evening));
  const unique = [...new Set([3, 1, 3, 2, 1])];
  console.log(unique);
  '''),
  M('''
  ## Object or Map?

  | Use an object type or `Record` when… | Use a `Map` when… |
  | --- | --- |
  | the keys are known names (a record of fields) | keys are added and removed while the program runs |
  | you will turn it into JSON | keys are not strings (numbers, objects) |
  | the keys form a union you want checked | you need `size` and guaranteed insertion order |

  Objects become JSON directly; a Map needs converting first, for example with `Object.fromEntries(map)`.
  ''', '''
  ## Objek atau Map?

  | Pakai tipe objek atau `Record` ketika… | Pakai `Map` ketika… |
  | --- | --- |
  | kuncinya nama yang sudah diketahui (kumpulan field) | kunci ditambah dan dihapus selama program berjalan |
  | kamu akan mengubahnya menjadi JSON | kuncinya bukan string (angka, objek) |
  | kuncinya membentuk union yang ingin kamu periksa | kamu butuh `size` dan urutan penambahan yang terjamin |

  Objek langsung bisa menjadi JSON; Map perlu dikonversi dulu, misalnya dengan `Object.fromEntries(map)`.
  '''),
  R('''
  const scores = new Map<string, number>([["Ana", 90], ["Budi", 75]]);
  console.log(JSON.stringify(scores));
  console.log(JSON.stringify(Object.fromEntries(scores)));
  const back = new Map(Object.entries({ x: 1, y: 2 }));
  console.log(back);
  '''),
], [
  Q(('What does `Record<"a" | "b", number>` require?', 'Apa yang diwajibkan `Record<"a" | "b", number>`?'),
    [('At least one of the keys', 'Minimal salah satu kunci'), ('Both keys `a` and `b`, each with a number', 'Kedua kunci `a` dan `b`, masing-masing berisi angka'), ('Any string keys', 'Kunci string apa pun')], 1,
    ('Every member of the key union must be present.', 'Setiap anggota union kunci harus ada.')),
  Q(('What type does `map.get(key)` return for `Map<string, number>`?', 'Tipe apa yang dikembalikan `map.get(key)` untuk `Map<string, number>`?'),
    [('`number`', '`number`'), ('`number | undefined`', '`number | undefined`'), ('`any`', '`any`')], 1,
    ('The key may be missing.', 'Kuncinya mungkin tidak ada.')),
  Q(('What does `JSON.stringify(new Map([["a", 1]]))` give?', 'Apa hasil `JSON.stringify(new Map([["a", 1]]))`?'),
    [('`{"a":1}`', '`{"a":1}`'), ('`{}`', '`{}`'), ('`[["a",1]]`', '`[["a",1]]`')], 1,
    ('Convert with `Object.fromEntries` first.', 'Konversi dulu dengan `Object.fromEntries`.')),
  Q(('Which removes duplicates from an array?', 'Mana yang membuang duplikat dari array?'),
    [('`[...new Set(arr)]`', '`[...new Set(arr)]`'), ('`arr.unique()`', '`arr.unique()`'), ('`new Map(arr)`', '`new Map(arr)`')], 0,
    ('A Set keeps each value once, in first-seen order.', 'Set menyimpan setiap nilai sekali, sesuai urutan pertama kali muncul.')),
])

lesson(L, 'oop', ('Classes, structs and objects', 'Class, struct, dan objek'),
  ('Object types, classes with typed fields, parameter properties, public, private and #private, readonly, getters, inheritance, abstract classes and static members.',
   'Tipe objek, class dengan field bertipe, parameter property, public, private, dan #private, readonly, getter, pewarisan, abstract class, dan anggota static.'),
  30, [
  M('''
  ## Plain objects with a type

  Many TypeScript programs need no classes at all: an object type describes the data and functions work on it. This is the closest thing to a **struct**. The checker compares objects by **shape** (structural typing): any object with the right properties fits, whatever created it.
  ''', '''
  ## Objek biasa dengan tipe

  Banyak program TypeScript sama sekali tidak butuh class: tipe objek menggambarkan datanya dan fungsi bekerja di atasnya. Inilah yang paling mirip dengan **struct**. Pemeriksa membandingkan objek berdasarkan **bentuk** (structural typing): objek apa pun dengan properti yang tepat cocok, siapa pun yang membuatnya.
  '''),
  D('class-instances'),
  R('''
  type Point = { readonly x: number; readonly y: number };

  function distance(a: Point, b: Point): number {
    return Math.hypot(a.x - b.x, a.y - b.y);
  }
  const origin: Point = { x: 0, y: 0 };
  const p = { x: 3, y: 4, label: "P" };   // extra property is fine when passed along
  console.log(distance(origin, p));
  '''),
  R('''
  type Point = { readonly x: number; readonly y: number };
  const origin: Point = { x: 0, y: 0 };
  origin.x = 5;
  '''),
  M('''
  ## Classes

  A class bundles data with the methods that work on it, and can enforce rules in its constructor. Fields are declared with types. **Parameter properties** (`constructor(private balance: number)`) declare and assign a field in one go.
  ''', '''
  ## Class

  Class menggabungkan data dengan method yang bekerja di atasnya, dan bisa menegakkan aturan di constructor-nya. Field dideklarasikan dengan tipe. **Parameter property** (`constructor(private balance: number)`) mendeklarasikan sekaligus mengisi field dalam satu langkah.
  '''),
  R('''
  class Account {
    readonly owner: string;
    private balance: number;

    constructor(owner: string, balance = 0) {
      if (balance < 0) throw new Error("balance cannot be negative");
      this.owner = owner;
      this.balance = balance;
    }

    deposit(amount: number): void {
      if (amount <= 0) throw new Error("amount must be positive");
      this.balance += amount;
    }

    get current(): number {
      return this.balance;
    }
  }

  const a = new Account("Nina", 50_000);
  a.deposit(25_000);
  console.log(a.owner, a.current);
  console.log(a);
  '''),
  M('''
  ## Access modifiers

  - `public` (the default): anyone can use it.
  - `protected`: the class and its subclasses.
  - `private`: only this class, **checked at compile time only**; at run time the field is an ordinary property.
  - `#name`: JavaScript's own private field, enforced at run time as well.
  - `readonly`: can be set in the constructor, never afterwards.

  `private` is fine for most code; use `#` when the privacy must hold at run time too (for example in a library).
  ''', '''
  ## Pengubah akses

  - `public` (bawaan): siapa pun boleh memakainya.
  - `protected`: class itu dan subclass-nya.
  - `private`: hanya class ini, **diperiksa saat kompilasi saja**; saat berjalan field-nya properti biasa.
  - `#nama`: field privat milik JavaScript sendiri, ditegakkan juga saat berjalan.
  - `readonly`: boleh diisi di constructor, tidak setelahnya.

  `private` cukup untuk sebagian besar kode; pakai `#` jika privasinya juga harus berlaku saat berjalan (misalnya di sebuah pustaka).
  '''),
  R('''
  class Counter {
    #count = 0;
    constructor(public readonly name: string, private step = 1) {}
    tick(): number {
      this.#count += this.step;
      return this.#count;
    }
  }
  const c = new Counter("visits", 2);
  c.tick();
  console.log(c.name, c.tick());
  '''),
  R('''
  class Counter {
    constructor(public readonly name: string, private step = 1) {}
  }
  const c = new Counter("visits", 2);
  console.log(c.step);
  '''),
  M('''
  ## Inheritance and abstract classes

  `extends` builds on another class; `super(...)` calls its constructor and `override` marks a method that replaces the parent's (the checker then complains if the parent has no such method). An `abstract` class cannot be created directly and can declare methods that subclasses must provide.
  ''', '''
  ## Pewarisan dan abstract class

  `extends` membangun di atas class lain; `super(...)` memanggil constructor-nya dan `override` menandai method yang menggantikan milik induknya (pemeriksa lalu protes jika induknya tidak punya method itu). Class `abstract` tidak bisa dibuat langsung dan bisa mendeklarasikan method yang wajib disediakan subclass.
  '''),
  R('''
  abstract class Shape {
    constructor(readonly name: string) {}
    abstract area(): number;
    describe(): string {
      return `${this.name} with area ${this.area().toFixed(2)}`;
    }
  }

  class Circle extends Shape {
    constructor(private radius: number) {
      super("circle");
    }
    area(): number {
      return Math.PI * this.radius ** 2;
    }
  }

  class Square extends Shape {
    constructor(private side: number) {
      super("square");
    }
    area(): number {
      return this.side ** 2;
    }
    override describe(): string {
      return `${super.describe()} (side ${this.side})`;
    }
  }

  const shapes: Shape[] = [new Circle(1), new Square(3)];
  for (const s of shapes) console.log(s.describe());
  '''),
  M('''
  ## Static members

  `static` fields and methods belong to the class itself, not to instances: counters shared by all objects, or factory functions such as `Temperature.fromFahrenheit`.
  ''', '''
  ## Anggota static

  Field dan method `static` milik class itu sendiri, bukan milik instance: penghitung yang dipakai bersama semua objek, atau fungsi pabrik seperti `Temperature.fromFahrenheit`.
  '''),
  R('''
  class Temperature {
    static created = 0;
    private constructor(readonly celsius: number) {
      Temperature.created++;
    }
    static fromCelsius(c: number): Temperature {
      return new Temperature(c);
    }
    static fromFahrenheit(f: number): Temperature {
      return new Temperature(((f - 32) * 5) / 9);
    }
    toString(): string {
      return `${this.celsius.toFixed(1)}°C`;
    }
  }
  const temps = [Temperature.fromCelsius(30), Temperature.fromFahrenheit(98.6)];
  console.log(temps.join(", "), Temperature.created);
  '''),
  M('''
  A `private constructor` forces callers to use the factory methods. `toString` is what `join` and template literals call to turn the object into text.
  ''', '''
  `private constructor` memaksa pemanggil memakai method pabrik. `toString` adalah yang dipanggil `join` dan template literal untuk mengubah objek menjadi teks.
  '''),
], [
  Q(('Does `{ x: 1, y: 2, label: "P" }` fit the type `{ x: number; y: number }` when passed from a variable?', 'Apakah `{ x: 1, y: 2, label: "P" }` cocok dengan tipe `{ x: number; y: number }` ketika dioper dari variabel?'),
    [('No, extra properties are never allowed', 'Tidak, properti tambahan tidak pernah diizinkan'), ('Yes, typing is structural: it has the needed properties', 'Ya, pengetikannya struktural: ia punya properti yang dibutuhkan'), ('Only with a cast', 'Hanya dengan cast')], 1,
    ('Excess properties are only flagged for object literals written directly in place.', 'Properti berlebih hanya ditandai untuk object literal yang ditulis langsung di tempat.')),
  Q(('What is the difference between `private x` and `#x`?', 'Apa perbedaan `private x` dan `#x`?'),
    [('None', 'Tidak ada'), ('`private` is checked only at compile time; `#x` is private at run time too', '`private` diperiksa hanya saat kompilasi; `#x` juga privat saat berjalan'), ('`#x` is public', '`#x` publik')], 1,
    ('`#` fields are a JavaScript feature.', 'Field `#` adalah fitur JavaScript.')),
  Q(('What does `constructor(private side: number) {}` do?', 'Apa yang dilakukan `constructor(private side: number) {}`?'),
    [('Declares a private field `side` and assigns the argument to it', 'Mendeklarasikan field privat `side` dan mengisinya dengan argumen'), ('Nothing; the body is empty', 'Tidak ada; isinya kosong'), ('Makes the constructor private', 'Membuat constructor-nya privat')], 0,
    ('This shorthand is called a parameter property.', 'Singkatan ini disebut parameter property.')),
  Q(('What can you not do with an abstract class?', 'Apa yang tidak bisa dilakukan dengan abstract class?'),
    [('Extend it', 'Mewarisinya'), ('Create it directly with `new`', 'Membuatnya langsung dengan `new`'), ('Give it normal methods', 'Memberinya method biasa')], 1,
    ('Subclasses that implement the abstract methods can be created.', 'Subclass yang mengimplementasikan method abstraknya bisa dibuat.')),
])

lesson(L, 'interfaces', ('Interfaces and generics', 'Interface dan generic'),
  ('interface versus type, implements, optional and readonly members, generic functions and types, constraints with extends, keyof, and the built-in utility types.',
   'interface versus type, implements, anggota opsional dan readonly, fungsi dan tipe generic, batasan dengan extends, keyof, serta utility type bawaan.'),
  30, [
  M('''
  ## Interfaces

  An `interface` names the shape of an object: its properties and methods. A class can promise to match it with `implements`, but any object with the right shape fits, class or not. `type` aliases can describe the same shapes; the difference is small:

  - `interface` can be extended with `extends` and **merged** (declaring it twice adds members), which libraries use.
  - `type` can also name unions, tuples, functions and computed types.

  A common rule: `interface` for object shapes, `type` for everything else.
  ''', '''
  ## Interface

  `interface` menamai bentuk sebuah objek: properti dan method-nya. Class bisa berjanji mencocokinya dengan `implements`, tetapi objek apa pun dengan bentuk yang tepat cocok, class atau bukan. Alias `type` bisa menggambarkan bentuk yang sama; perbedaannya kecil:

  - `interface` bisa diperluas dengan `extends` dan **digabung** (mendeklarasikannya dua kali menambah anggota), yang dipakai pustaka.
  - `type` juga bisa menamai union, tuple, fungsi, dan tipe hasil perhitungan.

  Aturan yang umum: `interface` untuk bentuk objek, `type` untuk yang lainnya.
  '''),
  R('''
  interface Shape {
    readonly name: string;
    area(): number;
    perimeter?(): number;   // optional method
  }

  class Rect implements Shape {
    readonly name = "rect";
    constructor(private w: number, private h: number) {}
    area() { return this.w * this.h; }
    perimeter() { return 2 * (this.w + this.h); }
  }

  const circle: Shape = { name: "circle", area: () => Math.PI };   // no class needed

  function report(s: Shape): string {
    const p = s.perimeter?.();
    return `${s.name}: area ${s.area().toFixed(2)}${p === undefined ? "" : `, perimeter ${p}`}`;
  }
  console.log(report(new Rect(2, 3)));
  console.log(report(circle));
  '''),
  R('''
  interface Named { name: string }
  interface Employee extends Named { salary: number }

  class Intern implements Employee {
    name = "Eka";
  }
  '''),
  M('''
  The error says exactly what is missing. `implements` is optional, but it moves the error to the class instead of to the place where the object is used.

  ## Generic functions

  A **type parameter** `<T>` lets one function work with many types while keeping them connected: `first<T>(items: T[]): T | undefined` returns the same type its array holds. Callers rarely write `<T>`; it is inferred from the arguments.
  ''', '''
  Error-nya menyebut dengan tepat apa yang kurang. `implements` tidak wajib, tetapi ia memindahkan error ke class, bukan ke tempat objek itu dipakai.

  ## Fungsi generic

  **Parameter tipe** `<T>` memungkinkan satu fungsi bekerja dengan banyak tipe sambil menjaga keterhubungannya: `first<T>(items: T[]): T | undefined` mengembalikan tipe yang sama dengan isi array-nya. Pemanggil jarang menulis `<T>`; ia disimpulkan dari argumen.
  '''),
  R('''
  function first<T>(items: readonly T[]): T | undefined {
    return items[0];
  }
  function pair<A, B>(a: A, b: B): [A, B] {
    return [a, b];
  }
  const n = first([3, 4]);          // number | undefined
  const s = first(["a", "b"]);      // string | undefined
  const p = pair("age", 30);        // [string, number]
  console.log(n, s?.toUpperCase(), p, first([]));
  '''),
  M('''
  ## Constraints

  `<T extends Something>` limits what `T` can be, so the function may use what `Something` guarantees. `keyof T` is the union of `T`'s property names, and `T[K]` is the type of property `K`; together they type-check property access by name.
  ''', '''
  ## Batasan

  `<T extends Sesuatu>` membatasi `T`, sehingga fungsinya boleh memakai apa yang dijamin `Sesuatu`. `keyof T` adalah union dari nama-nama properti `T`, dan `T[K]` adalah tipe properti `K`; bersama-sama keduanya memeriksa akses properti berdasarkan nama.
  '''),
  R('''
  function longest<T extends { length: number }>(a: T, b: T): T {
    return b.length > a.length ? b : a;
  }
  function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
    return items.map((item) => item[key]);
  }

  type User = { name: string; age: number };
  const users: User[] = [{ name: "Ana", age: 31 }, { name: "Budi", age: 24 }];
  console.log(longest("kiwi", "banana"), longest([1, 2], [1, 2, 3]));
  console.log(pluck(users, "name"), pluck(users, "age"));
  '''),
  M('''
  Asking for a property that does not exist is caught, because `"email"` is not in `keyof User`:
  ''', '''
  Meminta properti yang tidak ada akan tertangkap, karena `"email"` tidak ada di `keyof User`:
  '''),
  R('''
  function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
    return items.map((item) => item[key]);
  }
  const users = [{ name: "Ana", age: 31 }];
  console.log(pluck(users, "email"));
  '''),
  M('''
  ## Generic types and classes

  Types and classes take type parameters too. `Result<T>` below is a discriminated union that holds either a value or an error message; `Stack<T>` is a small typed container.
  ''', '''
  ## Tipe dan class generic

  Tipe dan class juga bisa menerima parameter tipe. `Result<T>` di bawah adalah discriminated union yang menyimpan nilai atau pesan error; `Stack<T>` adalah wadah kecil yang bertipe.
  '''),
  R('''
  type Result<T> = { ok: true; value: T } | { ok: false; error: string };

  function parseAge(text: string): Result<number> {
    const n = Number(text);
    return Number.isInteger(n) && n >= 0 ? { ok: true, value: n } : { ok: false, error: `"${text}" is not an age` };
  }

  class Stack<T> {
    private items: T[] = [];
    push(item: T): void { this.items.push(item); }
    pop(): T | undefined { return this.items.pop(); }
    get size(): number { return this.items.length; }
  }

  for (const text of ["42", "-1"]) {
    const r = parseAge(text);
    console.log(r.ok ? `age ${r.value}` : `error: ${r.error}`);
  }
  const stack = new Stack<string>();
  stack.push("a");
  stack.push("b");
  console.log(stack.pop(), stack.size);
  '''),
  M('''
  ## Utility types

  The standard library includes generic types that transform other types. The most used:

  | Type | Meaning |
  | --- | --- |
  | `Partial<T>` | every property optional (for updates) |
  | `Required<T>` | every property required |
  | `Readonly<T>` | every property readonly |
  | `Pick<T, "a" \\| "b">`, `Omit<T, "a">` | keep or drop some properties |
  | `Record<K, V>` | an object with keys `K` and values `V` |
  | `ReturnType<typeof f>`, `Parameters<typeof f>` | a function's result or parameter types |
  | `NonNullable<T>` | `T` without `null` and `undefined` |
  ''', '''
  ## Utility type

  Pustaka standar menyertakan tipe generic yang mengubah tipe lain. Yang paling sering dipakai:

  | Tipe | Arti |
  | --- | --- |
  | `Partial<T>` | setiap properti opsional (untuk pembaruan) |
  | `Required<T>` | setiap properti wajib |
  | `Readonly<T>` | setiap properti readonly |
  | `Pick<T, "a" \\| "b">`, `Omit<T, "a">` | mempertahankan atau membuang beberapa properti |
  | `Record<K, V>` | objek dengan kunci `K` dan nilai `V` |
  | `ReturnType<typeof f>`, `Parameters<typeof f>` | tipe hasil atau parameter sebuah fungsi |
  | `NonNullable<T>` | `T` tanpa `null` dan `undefined` |
  '''),
  R('''
  interface Product {
    id: number;
    name: string;
    price: number;
    stock: number;
  }
  type ProductUpdate = Partial<Omit<Product, "id">>;
  type Summary = Pick<Product, "name" | "price">;

  function update(p: Product, changes: ProductUpdate): Product {
    return { ...p, ...changes };
  }
  const tea: Product = { id: 1, name: "tea", price: 5000, stock: 10 };
  const cheaper = update(tea, { price: 4500 });
  const summary: Summary = { name: cheaper.name, price: cheaper.price };
  console.log(cheaper, summary);
  '''),
], [
  Q(('Must a class say `implements Shape` to be used where a `Shape` is expected?', 'Apakah sebuah class harus menyatakan `implements Shape` agar bisa dipakai di tempat yang mengharapkan `Shape`?'),
    [('Yes', 'Ya'), ('No, having the right shape is enough', 'Tidak, punya bentuk yang tepat sudah cukup'), ('Only for abstract classes', 'Hanya untuk abstract class')], 1,
    ('`implements` only asks the checker to verify the class early.', '`implements` hanya meminta pemeriksa memverifikasi class lebih awal.')),
  Q(('What does `<T extends { length: number }>` allow inside the function?', 'Apa yang diizinkan `<T extends { length: number }>` di dalam fungsi?'),
    [('Using `.length` on values of type `T`', 'Memakai `.length` pada nilai bertipe `T`'), ('Only strings', 'Hanya string'), ('Changing `T` at run time', 'Mengubah `T` saat berjalan')], 0,
    ('The constraint guarantees the property exists.', 'Batasannya menjamin properti itu ada.')),
  Q(('What is `keyof { name: string; age: number }`?', 'Apa itu `keyof { name: string; age: number }`?'),
    [('`string`', '`string`'), ('`"name" | "age"`', '`"name" | "age"`'), ('`string | number`', '`string | number`')], 1,
    ('It is the union of property names.', 'Itu adalah union dari nama-nama properti.')),
  Q(('Which type makes every property of `Product` optional?', 'Tipe mana yang membuat setiap properti `Product` menjadi opsional?'),
    [('`Readonly<Product>`', '`Readonly<Product>`'), ('`Partial<Product>`', '`Partial<Product>`'), ('`Pick<Product>`', '`Pick<Product>`')], 1,
    ('Useful for "update some fields" objects.', 'Berguna untuk objek "perbarui sebagian field".')),
])
