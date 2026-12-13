import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'javascript'

lesson(L, 'collections', ('Lists, arrays and tuples', 'List, array, dan tuple'),
  ('Arrays that grow and shrink, indexing, slice and splice, sorting correctly, searching, destructuring and spread, and nested arrays.',
   'Array yang bisa bertambah dan berkurang, indeks, slice dan splice, mengurutkan dengan benar, mencari, destructuring dan spread, serta array bersarang.'),
  30, [
  M('''
  ## Arrays

  An array holds values in order and can mix types. Reading `scores[i]` is instant whatever the length. `length` is the count; `at(-1)` reads from the end.
  ''', '''
  ## Array

  Array menyimpan nilai secara berurutan dan boleh mencampur tipe. Membaca `nilai[i]` langsung cepat berapa pun panjangnya. `length` adalah jumlahnya; `at(-1)` membaca dari belakang.
  '''),
  D('list-index'),
  R(('''
  const scores = [72, 88, 95];
  scores.push(64);          // add at the end
  console.log(scores, scores.length, scores[0], scores.at(-1));
  console.log(scores.slice(1, 3), scores[10]);
  scores.unshift(100);      // add at the start
  const last = scores.pop();
  const first = scores.shift();
  console.log(first, last, scores);
  ''', '''
  const nilai = [72, 88, 95];
  nilai.push(64);           // tambah di akhir
  console.log(nilai, nilai.length, nilai[0], nilai.at(-1));
  console.log(nilai.slice(1, 3), nilai[10]);
  nilai.unshift(100);       // tambah di awal
  const terakhir = nilai.pop();
  const pertama = nilai.shift();
  console.log(pertama, terakhir, nilai);
  ''')),
  M('''
  Reading past the end gives `undefined`, not an error. `push`/`pop` at the end are fast; `unshift`/`shift` at the start must move every item.

  ## splice: change in the middle

  `slice(start, end)` copies a part and leaves the array alone. `splice(start, count, ...items)` **changes** the array: it removes `count` items at `start` and inserts new ones, returning the removed items.
  ''', '''
  Membaca melewati akhir menghasilkan `undefined`, bukan error. `push`/`pop` di akhir cepat; `unshift`/`shift` di awal harus menggeser setiap item.

  ## splice: mengubah di tengah

  `slice(awal, akhir)` menyalin sebagian dan membiarkan array apa adanya. `splice(awal, jumlah, ...item)` **mengubah** array: menghapus `jumlah` item di posisi `awal` lalu menyisipkan yang baru, dan mengembalikan item yang dihapus.
  '''),
  R('''
  const letters = ["a", "b", "c", "d", "e"];
  const removed = letters.splice(1, 2, "X", "Y", "Z");
  console.log(removed, letters);
  letters.splice(-1, 1);
  console.log(letters, letters.toSpliced(0, 1), letters);
  '''),
  M('''
  Newer methods (`toSpliced`, `toSorted`, `toReversed`, `with`) return a changed **copy** instead of mutating, which avoids surprises when an array is shared.

  ## Sorting correctly

  `sort()` without arguments converts items to strings and compares those, so `10` comes before `9`. Always pass a compare function for numbers. `sort` changes the array in place; `toSorted` returns a new one.
  ''', '''
  Method yang lebih baru (`toSpliced`, `toSorted`, `toReversed`, `with`) mengembalikan **salinan** yang sudah diubah alih-alih mengubah aslinya, sehingga tidak ada kejutan ketika array dipakai bersama.

  ## Mengurutkan dengan benar

  `sort()` tanpa argumen mengubah item menjadi string lalu membandingkannya, sehingga `10` diletakkan sebelum `9`. Selalu berikan fungsi pembanding untuk angka. `sort` mengubah array di tempat; `toSorted` mengembalikan array baru.
  '''),
  R('''
  const nums = [10, 9, 1, 100, 25];
  console.log([...nums].sort());
  console.log(nums.toSorted((a, b) => a - b), nums.toSorted((a, b) => b - a));
  const people = [{ name: "Rina", age: 30 }, { name: "Andi", age: 25 }, { name: "Budi", age: 30 }];
  const byAgeThenName = people.toSorted((p, q) => q.age - p.age || p.name.localeCompare(q.name));
  console.log(byAgeThenName.map((p) => `${p.name} ${p.age}`));
  '''),
  M('''
  A compare function returns a negative number when `a` comes first, positive when `b` comes first, and 0 to keep their order. `||` chains a second key for ties. Sorting is stable: equal items keep their original order.

  ## Searching and transforming

  `includes` and `indexOf` look for a value; `find`, `findIndex`, `some` and `every` take a test function. `map` transforms every item and `filter` keeps some of them (lesson 16 goes further).
  ''', '''
  Fungsi pembanding mengembalikan angka negatif jika `a` lebih dulu, positif jika `b` lebih dulu, dan 0 untuk mempertahankan urutannya. `||` menyambung kunci kedua untuk nilai yang seri. Pengurutannya stabil: item yang sama tetap pada urutan aslinya.

  ## Mencari dan mengubah

  `includes` dan `indexOf` mencari sebuah nilai; `find`, `findIndex`, `some`, dan `every` menerima fungsi uji. `map` mengubah setiap item dan `filter` menyimpan sebagiannya (pelajaran 16 membahas lebih jauh).
  '''),
  R('''
  const prices = [12000, 4500, 30000, 8000];
  console.log(prices.includes(4500), prices.indexOf(999));
  console.log(prices.find((p) => p > 10000), prices.findIndex((p) => p > 10000));
  console.log(prices.some((p) => p > 25000), prices.every((p) => p > 1000));
  console.log(prices.map((p) => p * 2), prices.filter((p) => p < 10000));
  console.log(Math.max(...prices), prices.reduce((a, b) => a + b, 0));
  '''),
  M('''
  ## Destructuring, spread and "tuples"

  JavaScript has no tuple type; a short fixed-length array plays that role. Destructuring unpacks it into names, and spread (`...`) copies or combines arrays.
  ''', '''
  ## Destructuring, spread, dan "tuple"

  JavaScript tidak punya tipe tuple; array pendek dengan panjang tetap memainkan peran itu. Destructuring membongkarnya menjadi nama-nama, dan spread (`...`) menyalin atau menggabungkan array.
  '''),
  R('''
  const point = [3, 4];
  const [x, y] = point;
  const [head, ...rest] = [1, 2, 3, 4];
  let a = 1, b = 2;
  [a, b] = [b, a];
  console.log(x, y, head, rest, a, b);
  const merged = [...rest, ...point, 99];
  const grid = Array.from({ length: 3 }, (_, r) => Array.from({ length: 3 }, (_, c) => r * 3 + c));
  console.log(merged, grid, grid[1][2], grid.flat());
  '''),
  M('''
  Build a nested array with `Array.from` and a function. `Array(3).fill([])` would put the **same** inner array in every slot (lesson 17 explains why).
  ''', '''
  Bangun array bersarang dengan `Array.from` dan sebuah fungsi. `Array(3).fill([])` akan menaruh array dalam yang **sama** di setiap slot (pelajaran 17 menjelaskan alasannya).
  '''),
], [
  Q(('What does `[10, 9, 1].sort()` return?', 'Apa hasil `[10, 9, 1].sort()`?'),
    [('`[1, 9, 10]`', '`[1, 9, 10]`'), ('`[1, 10, 9]`', '`[1, 10, 9]`'), ('`[10, 9, 1]`', '`[10, 9, 1]`')], 1,
    ('Without a compare function items are compared as strings: "1" < "10" < "9".', 'Tanpa fungsi pembanding, item dibandingkan sebagai string: "1" < "10" < "9".')),
  Q(('What is the difference between `slice` and `splice`?', 'Apa beda `slice` dan `splice`?'),
    [('None', 'Tidak ada'), ('`slice` copies a part; `splice` changes the array', '`slice` menyalin sebagian; `splice` mengubah array'), ('`splice` only works on strings', '`splice` hanya untuk string')], 1,
    ('`splice` removes and inserts in place and returns the removed items.', '`splice` menghapus dan menyisipkan di tempat lalu mengembalikan item yang dihapus.')),
  Q(('What does `arr[100]` give for a short array?', 'Apa hasil `arr[100]` untuk array yang pendek?'),
    [('`undefined`', '`undefined`'), ('A `RangeError`', '`RangeError`'), ('`null`', '`null`')], 0,
    ('Reading past the end is not an error in JavaScript.', 'Membaca melewati akhir bukan error di JavaScript.')),
  Q(('Which returns a sorted **copy** and leaves the original alone?', 'Mana yang mengembalikan **salinan** terurut dan membiarkan aslinya?'),
    [('`arr.sort()`', '`arr.sort()`'), ('`arr.toSorted()`', '`arr.toSorted()`'), ('`arr.reverse()`', '`arr.reverse()`')], 1,
    ('`sort` and `reverse` mutate; the `to…` versions copy.', '`sort` dan `reverse` mengubah aslinya; versi `to…` menyalin.')),
])

lesson(L, 'maps-sets', ('Maps, dictionaries and sets', 'Map, dictionary, dan set'),
  ('Plain objects as dictionaries, Map for any keys, Set for unique values, counting and grouping, and when to choose which.',
   'Objek biasa sebagai dictionary, Map untuk kunci apa pun, Set untuk nilai unik, menghitung dan mengelompokkan, serta kapan memilih yang mana.'),
  30, [
  M('''
  ## Objects as dictionaries

  A plain object maps string keys to values. Read with `obj.key` or `obj["key"]` (needed when the key is in a variable), test with `in` or `Object.hasOwn`, and remove with `delete`.
  ''', '''
  ## Objek sebagai dictionary

  Objek biasa memetakan kunci string ke nilai. Baca dengan `obj.kunci` atau `obj["kunci"]` (wajib jika kuncinya ada di variabel), uji dengan `in` atau `Object.hasOwn`, dan hapus dengan `delete`.
  '''),
  R(('''
  const stock = { rice: 25, sugar: 10, salt: 4 };
  stock.coffee = 7;
  stock["salt"] -= 1;
  delete stock.sugar;
  const item = "rice";
  console.log(stock, stock[item], stock.tea);
  console.log("salt" in stock, Object.hasOwn(stock, "tea"));
  console.log(Object.keys(stock), Object.values(stock).reduce((a, b) => a + b));
  ''', '''
  const stok = { beras: 25, gula: 10, garam: 4 };
  stok.kopi = 7;
  stok["garam"] -= 1;
  delete stok.gula;
  const barang = "beras";
  console.log(stok, stok[barang], stok.teh);
  console.log("garam" in stok, Object.hasOwn(stok, "teh"));
  console.log(Object.keys(stok), Object.values(stok).reduce((a, b) => a + b));
  ''')),
  M('''
  ## How lookups stay fast

  Objects, `Map` and `Set` are hash tables: the engine turns each key into a number (a hash) and jumps almost directly to its slot. Lookups take about the same time with ten keys or ten million.
  ''', '''
  ## Mengapa pencarian tetap cepat

  Objek, `Map`, dan `Set` adalah hash table: mesin mengubah setiap kunci menjadi angka (hash) lalu melompat hampir langsung ke slotnya. Pencarian butuh waktu yang hampir sama untuk sepuluh kunci maupun sepuluh juta.
  '''),
  D('hash-buckets'),
  M('''
  ## Map

  `Map` is built for dictionaries: keys can be **any** value (numbers, objects), insertion order is kept, `size` is a property, and there are no inherited keys like `toString` to trip over.
  ''', '''
  ## Map

  `Map` memang dibuat untuk dictionary: kuncinya boleh **nilai apa pun** (angka, objek), urutan penambahan dipertahankan, `size` adalah properti, dan tidak ada kunci warisan seperti `toString` yang bisa menjebak.
  '''),
  R('''
  const visits = new Map();
  visits.set("home", 3).set("cart", 1);
  visits.set("home", visits.get("home") + 1);
  console.log(visits, visits.size, visits.get("missing"), visits.has("cart"));
  for (const [page, n] of visits) console.log(page, n);
  const byId = new Map([[101, "Ana"], [102, "Budi"]]);
  console.log(byId.get(101), typeof [...byId.keys()][0]);
  const plain = {};
  plain[101] = "Ana";
  console.log(typeof Object.keys(plain)[0], "toString" in plain);
  '''),
  M('''
  Object keys are always converted to strings (`101` becomes `"101"`), and objects inherit names such as `toString`. Use `Map` for data whose keys come from users or files.

  ## Counting and grouping

  Counting is the classic dictionary job. `Object.groupBy` and `Map.groupBy` group items by a key function.
  ''', '''
  Kunci objek selalu diubah menjadi string (`101` menjadi `"101"`), dan objek mewarisi nama seperti `toString`. Pakai `Map` untuk data yang kuncinya berasal dari pengguna atau file.

  ## Menghitung dan mengelompokkan

  Menghitung adalah tugas klasik dictionary. `Object.groupBy` dan `Map.groupBy` mengelompokkan item berdasarkan fungsi kunci.
  '''),
  R('''
  const text = "the cat and the hat and the bat";
  const counts = new Map();
  for (const word of text.split(" ")) {
    counts.set(word, (counts.get(word) ?? 0) + 1);
  }
  const top = [...counts].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
  console.log(top);
  const words = ["apple", "avocado", "banana", "cherry", "blueberry"];
  console.log(Object.groupBy(words, (w) => w[0]));
  '''),
  M('''
  ## Set

  A `Set` stores each value once. It removes duplicates and answers "is this in it?" quickly. Recent engines add `union`, `intersection` and `difference`.
  ''', '''
  ## Set

  `Set` menyimpan setiap nilai sekali saja. Ia membuang duplikat dan menjawab "apakah ini ada di dalamnya?" dengan cepat. Mesin terbaru menambahkan `union`, `intersection`, dan `difference`.
  '''),
  R('''
  const tags = new Set(["js", "web", "js", "css"]);
  tags.add("web");
  console.log(tags, tags.size, tags.has("css"));
  const unique = [...new Set([3, 1, 3, 2, 1])];
  console.log(unique);
  const a = new Set(["tea", "coffee", "milk"]);
  const b = new Set(["milk", "juice", "tea"]);
  console.log(a.intersection(b), a.difference(b), a.union(b));
  '''),
  M('''
  | Need | Use |
  | --- | --- |
  | a fixed record with known field names | object |
  | a dictionary with keys from data | `Map` |
  | unique values, fast membership | `Set` |
  | extra data attached to objects without keeping them alive | `WeakMap` |
  ''', '''
  | Kebutuhan | Pakai |
  | --- | --- |
  | rekaman tetap dengan nama field yang diketahui | objek |
  | dictionary dengan kunci dari data | `Map` |
  | nilai unik, pemeriksaan keanggotaan cepat | `Set` |
  | data tambahan yang ditempelkan ke objek tanpa membuatnya tetap hidup | `WeakMap` |
  '''),
], [
  Q(('What type are the keys of a plain object after `obj[1] = "a"`?', 'Apa tipe kunci objek biasa setelah `obj[1] = "a"`?'),
    [('number', 'number'), ('string', 'string'), ('bigint', 'bigint')], 1,
    ('Object keys are strings (or symbols). `Map` keeps the original key type.', 'Kunci objek berupa string (atau symbol). `Map` mempertahankan tipe kunci aslinya.')),
  Q(('What does `new Map().get("x")` return?', 'Apa hasil `new Map().get("x")`?'),
    [('`null`', '`null`'), ('`undefined`', '`undefined`'), ('It throws', 'Melempar error')], 1,
    ('Missing keys give `undefined`; combine with `??` for a default.', 'Kunci yang tidak ada menghasilkan `undefined`; padukan dengan `??` untuk nilai bawaan.')),
  Q(('How do you remove duplicates from an array?', 'Bagaimana membuang duplikat dari sebuah array?'),
    [('`arr.unique()`', '`arr.unique()`'), ('`[...new Set(arr)]`', '`[...new Set(arr)]`'), ('`arr.sort()`', '`arr.sort()`')], 1,
    ('A `Set` keeps one copy of each value and keeps their first-seen order.', '`Set` menyimpan satu salinan setiap nilai dan mempertahankan urutan kemunculan pertamanya.')),
  Q(('Why are `Map` and object lookups fast?', 'Mengapa pencarian di `Map` dan objek cepat?'),
    [('They are sorted', 'Isinya diurutkan'), ('They use hashing to jump to a key’s slot', 'Memakai hashing untuk melompat ke slot sebuah kunci'), ('They scan from the end', 'Memeriksa dari belakang')], 1,
    ('Hash tables make lookups about constant time.', 'Hash table membuat pencarian butuh waktu hampir konstan.')),
])

lesson(L, 'oop', ('Classes, structs and objects', 'Class, struct, dan objek'),
  ('Classes with constructors and methods, getters and setters, private fields, static members, inheritance with extends and super, and the prototypes underneath.',
   'Class dengan constructor dan method, getter dan setter, field privat, anggota static, pewarisan dengan extends dan super, serta prototype di baliknya.'),
  35, [
  M('''
  ## A class is a blueprint

  A **class** describes the data (fields) and behaviour (methods) of a kind of object. `new` creates an **instance** and runs the `constructor`; inside methods, `this` is the object the method was called on.
  ''', '''
  ## Class adalah cetak biru

  **Class** menjelaskan data (field) dan perilaku (method) dari satu jenis objek. `new` membuat **instance** dan menjalankan `constructor`; di dalam method, `this` adalah objek tempat method itu dipanggil.
  '''),
  D('class-instances'),
  R(('''
  class Account {
    constructor(owner, balance = 0) {
      this.owner = owner;
      this.balance = balance;
    }
    deposit(amount) {
      this.balance += amount;
      return this;
    }
    describe() {
      return `${this.owner}: ${this.balance.toLocaleString("en-US")}`;
    }
  }
  const a = new Account("Nina", 50000);
  const b = new Account("Omar");
  a.deposit(25000);
  console.log(a.describe());
  console.log(b.describe(), b instanceof Account);
  console.log(a);
  ''', '''
  class Rekening {
    constructor(pemilik, saldo = 0) {
      this.pemilik = pemilik;
      this.saldo = saldo;
    }
    setor(jumlah) {
      this.saldo += jumlah;
      return this;
    }
    keterangan() {
      return `${this.pemilik}: ${this.saldo.toLocaleString("en-US")}`;
    }
  }
  const a = new Rekening("Nina", 50000);
  const b = new Rekening("Omar");
  a.setor(25000);
  console.log(a.keterangan());
  console.log(b.keterangan(), b instanceof Rekening);
  console.log(a);
  ''')),
  M('''
  Returning `this` from a method allows chaining (`a.deposit(5).deposit(10)`).

  ## Private fields, getters and setters

  Fields whose names start with `#` are truly private: code outside the class cannot read them. A **getter** looks like a property but runs code; a **setter** can validate assignments.
  ''', '''
  Mengembalikan `this` dari method memungkinkan rangkaian panggilan (`a.setor(5).setor(10)`).

  ## Field privat, getter, dan setter

  Field yang namanya diawali `#` benar-benar privat: kode di luar class tidak bisa membacanya. **Getter** tampak seperti properti tetapi menjalankan kode; **setter** bisa memvalidasi penugasan.
  '''),
  R('''
  class Temperature {
    #celsius = 0;
    static #count = 0;
    constructor(c) {
      this.celsius = c;
      Temperature.#count++;
    }
    get celsius() {
      return this.#celsius;
    }
    set celsius(value) {
      if (value < -273.15) throw new RangeError("below absolute zero");
      this.#celsius = value;
    }
    get fahrenheit() {
      return this.#celsius * 9 / 5 + 32;
    }
    static get created() {
      return Temperature.#count;
    }
  }
  const t = new Temperature(25);
  t.celsius = 30;
  console.log(t.celsius, t.fahrenheit, Temperature.created);
  console.log(Object.keys(t), t.secret);
  t.celsius = -300;
  '''),
  M('''
  `static` members belong to the class itself, not to instances. The last line shows a setter refusing a bad value.

  ## Inheritance

  `extends` creates a subclass that inherits methods. The subclass constructor must call `super(...)` before using `this`, and a method can call the parent version with `super.method()`.
  ''', '''
  Anggota `static` milik class itu sendiri, bukan milik instance. Baris terakhir menunjukkan setter yang menolak nilai yang salah.

  ## Pewarisan

  `extends` membuat subclass yang mewarisi method. Constructor subclass wajib memanggil `super(...)` sebelum memakai `this`, dan sebuah method bisa memanggil versi induknya dengan `super.method()`.
  '''),
  R('''
  class Animal {
    constructor(name) {
      this.name = name;
    }
    speak() {
      return `${this.name} makes a sound`;
    }
    toString() {
      return `${this.constructor.name}(${this.name})`;
    }
  }
  class Dog extends Animal {
    constructor(name, breed) {
      super(name);
      this.breed = breed;
    }
    speak() {
      return `${super.speak()}: woof`;
    }
  }
  const pets = [new Animal("Generic"), new Dog("Rex", "corgi")];
  for (const p of pets) console.log(p.speak(), String(p));
  console.log(pets[1] instanceof Animal, Object.getPrototypeOf(Dog) === Animal);
  '''),
  M('''
  ## Prototypes underneath

  Classes are syntax over **prototypes**: each object has a hidden link to another object, and a property not found on the object is looked up along that chain. Methods live once on the prototype and are shared by every instance.
  ''', '''
  ## Prototype di baliknya

  Class adalah sintaks di atas **prototype**: setiap objek punya tautan tersembunyi ke objek lain, dan properti yang tidak ditemukan di objek dicari di sepanjang rantai itu. Method disimpan sekali di prototype dan dipakai bersama oleh semua instance.
  '''),
  R('''
  class Point {
    constructor(x, y) {
      this.x = x;
      this.y = y;
    }
    length() {
      return Math.hypot(this.x, this.y);
    }
  }
  const p = new Point(3, 4);
  const q = new Point(6, 8);
  console.log(Object.keys(p), p.length(), q.length());
  console.log(p.length === q.length, Object.getPrototypeOf(p) === Point.prototype);
  console.log(Object.hasOwn(p, "length"), "length" in p);
  '''),
  M('''
  For simple data you do not always need a class: an object literal `{ x: 3, y: 4 }` and a few functions are often enough. Reach for a class when objects carry behaviour and rules (like "never below absolute zero").
  ''', '''
  Untuk data sederhana kamu tidak selalu butuh class: objek literal `{ x: 3, y: 4 }` dan beberapa fungsi sering sudah cukup. Pakai class ketika objek membawa perilaku dan aturan (seperti "tidak pernah di bawah nol mutlak").
  '''),
], [
  Q(('What must a subclass constructor do before using `this`?', 'Apa yang wajib dilakukan constructor subclass sebelum memakai `this`?'),
    [('Nothing', 'Tidak ada'), ('Call `super(...)`', 'Memanggil `super(...)`'), ('Call `new`', 'Memanggil `new`')], 1,
    ('Until the parent constructor runs, `this` does not exist and using it throws a `ReferenceError`.', 'Sampai constructor induk berjalan, `this` belum ada dan memakainya melempar `ReferenceError`.')),
  Q(('Where is a method defined in a class stored?', 'Di mana method yang didefinisikan di class disimpan?'),
    [('Copied into every instance', 'Disalin ke setiap instance'), ('Once, on the prototype, shared by all instances', 'Sekali, di prototype, dipakai bersama semua instance'), ('In a global variable', 'Di variabel global')], 1,
    ('`p.length === q.length` is true because both read the same function from `Point.prototype`.', '`p.length === q.length` bernilai true karena keduanya membaca fungsi yang sama dari `Point.prototype`.')),
  Q(('What makes a field private?', 'Apa yang membuat sebuah field privat?'),
    [('Starting its name with `_`', 'Nama diawali `_`'), ('Starting its name with `#`', 'Nama diawali `#`'), ('Declaring it with `const`', 'Mendeklarasikannya dengan `const`')], 1,
    ('`_name` is only a convention; `#name` is enforced by the language.', '`_name` hanya kebiasaan; `#name` ditegakkan oleh bahasa.')),
  Q(('What does a getter let you write?', 'Apa yang bisa ditulis berkat getter?'),
    [('`t.fahrenheit` without brackets, running code', '`t.fahrenheit` tanpa kurung, sambil menjalankan kode'), ('Faster loops', 'Loop yang lebih cepat'), ('Private methods only', 'Hanya method privat')], 0,
    ('Getters compute a value on access, so it is never out of date.', 'Getter menghitung nilai saat diakses, sehingga tidak pernah basi.')),
])

lesson(L, 'interfaces', ('Interfaces and generics', 'Interface dan generic'),
  ('Duck typing, describing contracts in comments and JSDoc, the iterable protocol, polymorphism without inheritance, and where TypeScript adds real interfaces and generics.',
   'Duck typing, menjelaskan kontrak di komentar dan JSDoc, protokol iterable, polimorfisme tanpa pewarisan, dan di mana TypeScript menambahkan interface dan generic sungguhan.'),
  30, [
  M('''
  ## Duck typing

  JavaScript has no `interface` keyword. Code relies on **what an object can do**: if it has an `area()` method, you can treat it as a shape, whatever its class. This is called duck typing ("if it walks like a duck…").
  ''', '''
  ## Duck typing

  JavaScript tidak punya kata kunci `interface`. Kode bergantung pada **apa yang bisa dilakukan sebuah objek**: jika ia punya method `area()`, kamu bisa memperlakukannya sebagai bentuk, apa pun class-nya. Ini disebut duck typing ("kalau jalannya seperti bebek…").
  '''),
  R('''
  class Circle {
    constructor(r) { this.r = r; }
    area() { return Math.PI * this.r ** 2; }
  }
  class Square {
    constructor(s) { this.s = s; }
    area() { return this.s ** 2; }
  }
  const triangle = { base: 4, height: 3, area() { return (this.base * this.height) / 2; } };
  const shapes = [new Circle(1), new Square(2), triangle];
  for (const s of shapes) console.log(s.constructor.name, s.area().toFixed(2));
  const total = shapes.reduce((sum, s) => sum + s.area(), 0);
  console.log("total", total.toFixed(2));
  '''),
  M('''
  The plain object `triangle` works too: nothing requires a common parent class. The price is that a missing method is only discovered when it is called.

  ## Checking a capability

  When an argument may or may not support something, test for the method (`typeof x.area === "function"`) rather than its class. Describe the expected shape with **JSDoc** comments; editors such as VS Code read them and warn about mistakes even in plain JavaScript.
  ''', '''
  Objek biasa `triangle` pun bekerja: tidak ada yang mewajibkan class induk yang sama. Harganya, method yang tidak ada baru ketahuan saat dipanggil.

  ## Memeriksa kemampuan

  Ketika sebuah argumen mungkin mendukung sesuatu atau tidak, uji keberadaan method-nya (`typeof x.area === "function"`) alih-alih class-nya. Jelaskan bentuk yang diharapkan dengan komentar **JSDoc**; editor seperti VS Code membacanya dan memberi peringatan kesalahan bahkan di JavaScript biasa.
  '''),
  R('''
  /**
   * @typedef {{ area(): number, name?: string }} Shape
   * @param {Shape[]} shapes
   * @returns {number}
   */
  function totalArea(shapes) {
    let total = 0;
    for (const s of shapes) {
      if (typeof s?.area !== "function") {
        throw new TypeError(`not a shape: ${JSON.stringify(s)}`);
      }
      total += s.area();
    }
    return total;
  }
  console.log(totalArea([{ area: () => 2 }, { area: () => 3 }]));
  console.log(totalArea([{ area: () => 1 }, { size: 4 }]));
  '''),
  M('''
  ## Protocols: the iterable

  JavaScript does have built-in contracts, called **protocols**. An object is **iterable** if it has a method under the key `Symbol.iterator`; then `for…of`, spread and destructuring all work with it.
  ''', '''
  ## Protokol: iterable

  JavaScript punya kontrak bawaan, yang disebut **protokol**. Sebuah objek bersifat **iterable** jika ia punya method dengan kunci `Symbol.iterator`; maka `for…of`, spread, dan destructuring semuanya bisa dipakai dengannya.
  '''),
  R('''
  class Range {
    constructor(from, to) {
      this.from = from;
      this.to = to;
    }
    *[Symbol.iterator]() {
      for (let i = this.from; i <= this.to; i++) yield i;
    }
  }
  const r = new Range(1, 5);
  console.log([...r], Math.max(...r));
  for (const n of new Range(3, 4)) console.log(n);
  const [first, second] = r;
  console.log(first, second);
  '''),
  M('''
  Other protocols work the same way: an object with a `then` method is treated like a promise ("thenable"), and `toString` or `Symbol.toPrimitive` decide how an object turns into text or a number.

  ## Generic code

  Functions that work for any type are natural in JavaScript, because nothing is typed. A function that takes a `key` function, like `largest(items, key)`, works for words, numbers and objects alike.
  ''', '''
  Protokol lain bekerja dengan cara yang sama: objek dengan method `then` diperlakukan seperti promise ("thenable"), dan `toString` atau `Symbol.toPrimitive` menentukan cara objek diubah menjadi teks atau angka.

  ## Kode generik

  Fungsi yang bekerja untuk tipe apa pun terasa wajar di JavaScript, karena tidak ada yang bertipe. Fungsi yang menerima fungsi `key`, seperti `largest(items, key)`, bekerja untuk kata, angka, maupun objek.
  '''),
  R('''
  function largest(items, key = (x) => x) {
    let best = items[0];
    for (const item of items.slice(1)) {
      if (key(item) > key(best)) best = item;
    }
    return best;
  }
  console.log(largest([3, 9, 4]));
  console.log(largest(["kiwi", "banana", "fig"], (w) => w.length));
  console.log(largest([{ name: "Ana", score: 80 }, { name: "Budi", score: 92 }], (p) => p.score));
  '''),
  M('''
  What JavaScript cannot do is **check** these contracts before running. TypeScript adds `interface`, `type` and generics (`function largest<T>(items: T[], key: (t: T) => number): T`) that are verified by the compiler and then erased; the TypeScript volume of codepedia covers them.
  ''', '''
  Yang tidak bisa dilakukan JavaScript adalah **memeriksa** kontrak-kontrak itu sebelum program berjalan. TypeScript menambahkan `interface`, `type`, dan generic (`function largest<T>(items: T[], key: (t: T) => number): T`) yang diverifikasi oleh compiler lalu dihapus; jilid TypeScript di codepedia membahasnya.
  '''),
], [
  Q(('What is duck typing?', 'Apa itu duck typing?'),
    [('Checking an object’s class before every call', 'Memeriksa class objek sebelum setiap panggilan'), ('Using any object that has the needed methods', 'Memakai objek apa pun yang punya method yang dibutuhkan'), ('Copying methods between classes', 'Menyalin method antar-class')], 1,
    ('Behaviour matters, not ancestry.', 'Yang penting perilakunya, bukan asal-usulnya.')),
  Q(('What makes an object usable in `for…of`?', 'Apa yang membuat objek bisa dipakai di `for…of`?'),
    [('Extending `Array`', 'Mewarisi `Array`'), ('A method under the key `Symbol.iterator`', 'Method dengan kunci `Symbol.iterator`'), ('A `length` property', 'Properti `length`')], 1,
    ('That method returns an iterator; a generator method (`*[Symbol.iterator]`) is the easiest way to write one.', 'Method itu mengembalikan iterator; method generator (`*[Symbol.iterator]`) adalah cara termudah menulisnya.')),
  Q(('When is a missing method discovered in plain JavaScript?', 'Kapan method yang tidak ada ketahuan di JavaScript biasa?'),
    [('When the file loads', 'Saat file dimuat'), ('When the code tries to call it', 'Saat kode mencoba memanggilnya'), ('Never', 'Tidak pernah')], 1,
    ('There is no compile-time check; TypeScript or JSDoc-aware editors catch it earlier.', 'Tidak ada pemeriksaan saat kompilasi; TypeScript atau editor yang membaca JSDoc menangkapnya lebih awal.')),
  Q(('What do JSDoc comments such as `@param {Shape[]} shapes` do?', 'Apa fungsi komentar JSDoc seperti `@param {Shape[]} shapes`?'),
    [('Change how the code runs', 'Mengubah cara kode berjalan'), ('Document types so editors can check calls', 'Mendokumentasikan tipe agar editor bisa memeriksa panggilan'), ('Nothing at all', 'Tidak ada sama sekali')], 1,
    ('They are comments to the engine, but tools read them for checking and autocompletion.', 'Bagi mesin itu komentar, tetapi alat-alat membacanya untuk pemeriksaan dan pelengkapan otomatis.')),
])
