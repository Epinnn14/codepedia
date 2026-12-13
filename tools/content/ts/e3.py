import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'typescript'

exam(L, 'collections', [
  Q(('Which call leaves the original array unchanged?', 'Pemanggilan mana yang membiarkan array asli tidak berubah?'),
    [('`arr.sort()`', '`arr.sort()`'), ('`arr.toSorted()`', '`arr.toSorted()`'), ('`arr.reverse()`', '`arr.reverse()`')], 1,
    ('`toSorted` returns a new array.', '`toSorted` mengembalikan array baru.')),
  Q(('What is the type of `arr.pop()` for `arr: string[]`?', 'Apa tipe `arr.pop()` untuk `arr: string[]`?'),
    [('`string`', '`string`'), ('`string | undefined`', '`string | undefined`'), ('`string[]`', '`string[]`')], 1,
    ('The array might be empty.', 'Array-nya mungkin kosong.')),
  Q(('What is `[name: string, age: number]`?', 'Apa itu `[name: string, age: number]`?'),
    [('A tuple type with labels', 'Tipe tuple dengan label'), ('An object type', 'Tipe objek'), ('Two parameters', 'Dua parameter')], 0,
    ('Each position has its own type.', 'Setiap posisi punya tipenya sendiri.')),
], [
  T(('Top three', 'Tiga teratas'),
    ('''
    Each line is `name score`. Print the three highest scores as `rank. name score` (fewer if there are fewer players). Ties are broken by name A to Z. Store each line as a tuple `[name: string, score: number]`.
    ''', '''
    Setiap baris berisi `nama skor`. Cetak tiga skor tertinggi sebagai `peringkat. nama skor` (lebih sedikit jika pemainnya lebih sedikit). Skor seri diurutkan menurut nama A sampai Z. Simpan setiap baris sebagai tuple `[name: string, score: number]`.
    '''),
    '''
    type Entry = [name: string, score: number];
    const entries: Entry[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, score] = line.split(" ");
      entries.push([name, Number(score)]);
    }
    @TODO@
    ''',
    '''
    type Entry = [name: string, score: number];
    const entries: Entry[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, score] = line.split(" ");
      entries.push([name, Number(score)]);
    }
    const top = entries.toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
    for (const [i, [name, score]] of top.entries()) console.log(`${i + 1}. ${name} ${score}`);
    ''',
    [('ana 70\nbudi 95\ncici 80\ndedi 60\n', '1. budi 95\n2. cici 80\n3. ana 70\n'), ('zaki 50\nadi 50\n', '1. adi 50\n2. zaki 50\n'), ('x 1\ny 3\nz 3\nw 3\n', '1. w 3\n2. y 3\n3. z 3\n')],
    ('''
    **Theory.** A tuple keeps the name and score together with a type for each position. The comparator returns a negative, zero or positive number; `||` moves to the name only when scores tie (difference `0`).

    **Practice.** `slice(0, 3)` copes with fewer than three entries. Nested destructuring `[i, [name, score]]` unpacks the index and the tuple in one step.
    ''', '''
    **Teori.** Tuple menjaga nama dan skor tetap bersama dengan tipe untuk setiap posisi. Pembanding mengembalikan angka negatif, nol, atau positif; `||` beralih ke nama hanya ketika skornya seri (selisih `0`).

    **Praktik.** `slice(0, 3)` menangani entri yang kurang dari tiga. Destructuring bersarang `[i, [name, score]]` membongkar indeks dan tuple dalam satu langkah.
    ''')),
  T(('Rotate and chunk', 'Putar dan potong'),
    ('''
    The first line holds numbers, the second `k size`. Print the array rotated left by `k` positions (k may exceed the length) as a JSON array, then the rotated array split into chunks of `size` elements as JSON. Write generic `rotate<T>` and `chunk<T>`; do not change the input array.
    ''', '''
    Baris pertama berisi angka-angka, baris kedua `k size`. Cetak array yang diputar ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya) sebagai array JSON, lalu array hasil putaran itu dipotong menjadi bagian berisi `size` elemen sebagai JSON. Tulis `rotate<T>` dan `chunk<T>` yang generic; jangan ubah array input.
    '''),
    '''
    function rotate<T>(items: readonly T[], k: number): T[] {
      @TODO@
      return [...items];
    }
    function chunk<T>(items: readonly T[], size: number): T[][] {
      return [];
    }

    const nums = (prompt() ?? "").split(" ").map(Number);
    const [k, size] = (prompt() ?? "").split(" ").map(Number);
    const rotated = rotate(nums, k);
    console.log(JSON.stringify(rotated));
    console.log(JSON.stringify(chunk(rotated, size)));
    ''',
    '''
    function rotate<T>(items: readonly T[], k: number): T[] {
      if (items.length === 0) return [];
      const s = k % items.length;
      return [...items.slice(s), ...items.slice(0, s)];
    }
    function chunk<T>(items: readonly T[], size: number): T[][] {
      const out: T[][] = [];
      for (let i = 0; i < items.length; i += size) out.push(items.slice(i, i + size));
      return out;
    }

    const nums = (prompt() ?? "").split(" ").map(Number);
    const [k, size] = (prompt() ?? "").split(" ").map(Number);
    const rotated = rotate(nums, k);
    console.log(JSON.stringify(rotated));
    console.log(JSON.stringify(chunk(rotated, size)));
    ''',
    [('1 2 3 4 5\n2 2\n', '[3,4,5,1,2]\n[[3,4],[5,1],[2]]\n'), ('7 8 9\n4 3\n', '[8,9,7]\n[[8,9,7]]\n'), ('1 2 3 4\n0 1\n', '[1,2,3,4]\n[[1],[2],[3],[4]]\n')],
    ('''
    **Theory.** A type parameter `<T>` makes the helpers work for any element type while keeping it: `rotate` of a `number[]` returns `number[]`. `readonly T[]` promises not to change the input.

    **Practice.** `k % length` handles large shifts, and `slice` with a step of `size` builds chunks; the last chunk may be shorter. Both functions build new arrays instead of mutating.
    ''', '''
    **Teori.** Parameter tipe `<T>` membuat helper bekerja untuk tipe elemen apa pun sambil mempertahankannya: `rotate` dari `number[]` mengembalikan `number[]`. `readonly T[]` berjanji tidak mengubah input.

    **Praktik.** `k % panjang` menangani pergeseran besar, dan `slice` dengan langkah `size` membangun potongan; potongan terakhir boleh lebih pendek. Kedua fungsi membangun array baru alih-alih mengubah yang lama.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('Which is the better choice for counting words added while the program runs?', 'Mana pilihan yang lebih baik untuk menghitung kata yang bertambah selama program berjalan?'),
    [('`Map<string, number>`', '`Map<string, number>`'), ('A tuple', 'Tuple'), ('`Set<number>`', '`Set<number>`')], 0,
    ('A Map is built for dynamic keys.', 'Map dibuat untuk kunci yang dinamis.')),
  Q(('What does `new Set([1, 1, 2]).size` give?', 'Berapa `new Set([1, 1, 2]).size`?'),
    [('3', '3'), ('2', '2'), ('1', '1')], 1,
    ('Duplicates are stored once.', 'Duplikat disimpan sekali.')),
  Q(('What is required by `Record<"a" | "b", number>`?', 'Apa yang diwajibkan `Record<"a" | "b", number>`?'),
    [('Only one of the keys', 'Hanya salah satu kunci'), ('Both keys', 'Kedua kunci'), ('Any keys', 'Kunci apa saja')], 1,
    ('Every member of the key union must exist.', 'Setiap anggota union kunci harus ada.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all lines, split into words on spaces, lower-case them and strip the characters `.,!?` from both ends of each word; ignore empty words. Print the words with their counts as `word count`, most frequent first and A to Z on ties.
    ''', '''
    Baca semua baris, pecah menjadi kata berdasarkan spasi, ubah ke huruf kecil, dan buang karakter `.,!?` dari kedua ujung setiap kata; abaikan kata kosong. Cetak kata beserta jumlahnya sebagai `kata jumlah`, dari yang paling sering dan A sampai Z jika seri.
    '''),
    '''
    const counts = new Map<string, number>();
    let line: string | null;
    while ((line = prompt()) !== null) {
      @TODO@
    }
    ''',
    '''
    const counts = new Map<string, number>();
    let line: string | null;
    while ((line = prompt()) !== null) {
      for (const raw of line.split(" ")) {
        const word = raw.toLowerCase().replace(/^[.,!?]+|[.,!?]+$/g, "");
        if (word) counts.set(word, (counts.get(word) ?? 0) + 1);
      }
    }
    const sorted = [...counts].toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
    for (const [word, n] of sorted) console.log(word, n);
    ''',
    [('The cat. The hat!\n', 'the 2\ncat 1\nhat 1\n'), ('Go, go, GO?\nstop\n', 'go 3\nstop 1\n'), ('!!! ...\n', '')],
    ('''
    **Theory.** `Map.get` returns `V | undefined`, so `(counts.get(word) ?? 0) + 1` is both correct and type-safe. Spreading a Map gives `[key, value]` tuples that sort like any array.

    **Practice.** Normalise each word once (lower case, punctuation trimmed by an anchored regex) before counting, and skip words that became empty. The comparator sorts by count, then by word.
    ''', '''
    **Teori.** `Map.get` mengembalikan `V | undefined`, sehingga `(counts.get(word) ?? 0) + 1` benar sekaligus aman tipe. Menyebarkan Map menghasilkan tuple `[kunci, nilai]` yang bisa diurutkan seperti array biasa.

    **Praktik.** Normalkan setiap kata sekali (huruf kecil, tanda baca dipangkas dengan regex berjangkar) sebelum menghitung, dan lewati kata yang menjadi kosong. Pembandingnya mengurutkan menurut jumlah, lalu menurut kata.
    ''')),
  T(('Course overlap', 'Irisan kelas'),
    ('''
    Two lines each list student names taking a course (separated by spaces). Print three lines: `both: …`, `only first: …`, `only second: …`, names sorted A to Z and joined with `, `, or `-` when empty. Use `Set` methods.
    ''', '''
    Dua baris masing-masing mendaftar nama siswa yang mengambil sebuah kelas (dipisah spasi). Cetak tiga baris: `both: …`, `only first: …`, `only second: …`, nama diurutkan A sampai Z dan digabung dengan `, `, atau `-` jika kosong. Pakai method `Set`.
    '''),
    '''
    const toSet = (line: string | null) => new Set((line ?? "").split(" ").filter(Boolean));
    const first = toSet(prompt());
    const second = toSet(prompt());
    const show = (s: Set<string>): string => {
      @TODO@
      return "-";
    };
    console.log(`both: ${show(first)}`);
    ''',
    '''
    const toSet = (line: string | null) => new Set((line ?? "").split(" ").filter(Boolean));
    const first = toSet(prompt());
    const second = toSet(prompt());
    const show = (s: Set<string>): string => (s.size ? [...s].toSorted().join(", ") : "-");
    console.log(`both: ${show(first.intersection(second))}`);
    console.log(`only first: ${show(first.difference(second))}`);
    console.log(`only second: ${show(second.difference(first))}`);
    ''',
    [('ana budi cici\ncici dedi ana\n', 'both: ana, cici\nonly first: budi\nonly second: dedi\n'), ('x y\nx y\n', 'both: x, y\nonly first: -\nonly second: -\n'), ('a\nb\n', 'both: -\nonly first: a\nonly second: b\n')],
    ('''
    **Theory.** Sets model membership: `intersection` keeps names in both, `difference` names in one but not the other. Each returns a new `Set<string>`, typed like its inputs.

    **Practice.** A small `show` helper handles sorting, joining and the empty case once. `filter(Boolean)` drops empty strings, so blank input lines give empty sets.
    ''', '''
    **Teori.** Set memodelkan keanggotaan: `intersection` menyimpan nama yang ada di keduanya, `difference` nama yang ada di satu tetapi tidak di yang lain. Masing-masing mengembalikan `Set<string>` baru, bertipe seperti inputnya.

    **Praktik.** Helper kecil `show` menangani pengurutan, penggabungan, dan kasus kosong sekali saja. `filter(Boolean)` membuang string kosong, sehingga baris input kosong menghasilkan set kosong.
    ''')),
])

exam(L, 'oop', [
  Q(('Which member can only be set in the constructor?', 'Anggota mana yang hanya bisa diisi di constructor?'),
    [('`readonly`', '`readonly`'), ('`static`', '`static`'), ('`protected`', '`protected`')], 0,
    ('After construction it cannot be reassigned.', 'Setelah konstruksi ia tidak bisa diberi nilai baru.')),
  Q(('What does `override` add to a method?', 'Apa yang ditambahkan `override` pada sebuah method?'),
    [('It makes it private', 'Membuatnya privat'), ('A check that the parent really has that method', 'Pemeriksaan bahwa induknya memang punya method itu'), ('It makes it static', 'Membuatnya static')], 1,
    ('A misspelt override becomes an error.', 'Override yang salah ketik menjadi error.')),
  Q(('Who can call a `private constructor`?', 'Siapa yang bisa memanggil `private constructor`?'),
    [('Anyone', 'Siapa saja'), ('Only code inside the class, such as static factories', 'Hanya kode di dalam class, seperti factory static'), ('Only subclasses', 'Hanya subclass')], 1,
    ('It forces use of the factory methods.', 'Ia memaksa pemakaian method pabrik.')),
], [
  T(('Bank account class', 'Class rekening bank'),
    ('''
    Implement class `Account` with a `readonly owner`, a private balance, `deposit(n)` and `withdraw(n)` that throw an `Error` with message `amount must be positive` for `n <= 0` and `insufficient funds` when the balance is too small, and a getter `balance`. Input: first line the owner, then commands `d n` / `w n`. Print the balance after each, or `error: <message>`.
    ''', '''
    Implementasikan class `Account` dengan `readonly owner`, saldo privat, `deposit(n)` dan `withdraw(n)` yang melempar `Error` dengan pesan `amount must be positive` untuk `n <= 0` dan `insufficient funds` ketika saldonya kurang, serta getter `balance`. Input: baris pertama pemiliknya, lalu perintah `d n` / `w n`. Cetak saldo setelah setiap perintah, atau `error: <pesan>`.
    '''),
    '''
    class Account {
      @TODO@
      constructor(readonly owner: string) {}
      deposit(n: number): void {}
      withdraw(n: number): void {}
      get balance(): number {
        return 0;
      }
    }

    const acc = new Account(prompt() ?? "");
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [cmd, n] = line.split(" ");
      try {
        if (cmd === "d") acc.deposit(Number(n));
        else acc.withdraw(Number(n));
        console.log(`${acc.owner}: ${acc.balance}`);
      } catch (e) {
        console.log(`error: ${(e as Error).message}`);
      }
    }
    ''',
    '''
    class Account {
      #balance = 0;
      constructor(readonly owner: string) {}
      deposit(n: number): void {
        if (n <= 0) throw new Error("amount must be positive");
        this.#balance += n;
      }
      withdraw(n: number): void {
        if (n <= 0) throw new Error("amount must be positive");
        if (n > this.#balance) throw new Error("insufficient funds");
        this.#balance -= n;
      }
      get balance(): number {
        return this.#balance;
      }
    }

    const acc = new Account(prompt() ?? "");
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [cmd, n] = line.split(" ");
      try {
        if (cmd === "d") acc.deposit(Number(n));
        else acc.withdraw(Number(n));
        console.log(`${acc.owner}: ${acc.balance}`);
      } catch (e) {
        console.log(`error: ${(e as Error).message}`);
      }
    }
    ''',
    [('Nina\nd 100\nw 30\n', 'Nina: 100\nNina: 70\n'), ('Budi\nw 5\nd -1\nd 5\nw 5\n', 'error: insufficient funds\nerror: amount must be positive\nBudi: 5\nBudi: 0\n'), ('X\nd 0\n', 'error: amount must be positive\n')],
    ('''
    **Theory.** The class guards its invariant (balance never negative) in one place: every change goes through methods that validate first. A getter exposes the value without allowing assignment.

    **Practice.** A private field (`#balance` or `private balance`) keeps outside code from bypassing the checks. Validate the amount before the balance, so the error messages match the rules in order.
    ''', '''
    **Teori.** Class menjaga invariannya (saldo tidak pernah negatif) di satu tempat: setiap perubahan lewat method yang memvalidasi lebih dulu. Getter memperlihatkan nilainya tanpa mengizinkan penugasan.

    **Praktik.** Field privat (`#balance` atau `private balance`) mencegah kode luar melewati pemeriksaan. Validasi nominal sebelum saldo, agar pesan error sesuai urutan aturannya.
    ''')),
  T(('Employees and pay', 'Karyawan dan gaji'),
    ('''
    Create an abstract class `Employee` with `name` and abstract `pay(): number`, and subclasses `Salaried(name, monthly)` and `Hourly(name, rate, hours)` where hours over 160 are paid 1.5×. Each line is `s name monthly` or `h name rate hours`. Print `name: pay` for each, then `total: <sum>`.
    ''', '''
    Buat abstract class `Employee` dengan `name` dan `pay(): number` yang abstrak, serta subclass `Salaried(name, monthly)` dan `Hourly(name, rate, hours)` dengan jam di atas 160 dibayar 1,5×. Setiap baris berisi `s nama bulanan` atau `h nama tarif jam`. Cetak `nama: gaji` untuk masing-masing, lalu `total: <jumlah>`.
    '''),
    '''
    abstract class Employee {
      constructor(readonly name: string) {}
      abstract pay(): number;
    }
    @TODO@

    const staff: Employee[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [kind, name, a, b] = line.split(" ");
    }
    ''',
    '''
    abstract class Employee {
      constructor(readonly name: string) {}
      abstract pay(): number;
    }
    class Salaried extends Employee {
      constructor(name: string, private monthly: number) {
        super(name);
      }
      pay(): number {
        return this.monthly;
      }
    }
    class Hourly extends Employee {
      constructor(name: string, private rate: number, private hours: number) {
        super(name);
      }
      pay(): number {
        const extra = Math.max(0, this.hours - 160);
        return this.rate * (this.hours - extra) + this.rate * 1.5 * extra;
      }
    }

    const staff: Employee[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [kind, name, a, b] = line.split(" ");
      staff.push(kind === "s" ? new Salaried(name, Number(a)) : new Hourly(name, Number(a), Number(b)));
    }
    for (const e of staff) console.log(`${e.name}: ${e.pay()}`);
    console.log(`total: ${staff.reduce((sum, e) => sum + e.pay(), 0)}`);
    ''',
    [('s Ana 8000000\nh Budi 50000 100\n', 'Ana: 8000000\nBudi: 5000000\ntotal: 13000000\n'), ('h Cici 40000 170\n', 'Cici: 7000000\ntotal: 7000000\n'), ('s A 1\ns B 2\nh C 10 160\n', 'A: 1\nB: 2\nC: 1600\ntotal: 1603\n')],
    ('''
    **Theory.** The abstract class fixes the shape every employee must have; each subclass supplies its own `pay`. Code that works with `Employee[]` calls `pay()` without knowing the concrete class (polymorphism).

    **Practice.** Parameter properties (`private monthly: number`) declare and assign fields in the constructor signature; `super(name)` must be called before `this` is used. Overtime is the hours above 160, never negative.
    ''', '''
    **Teori.** Abstract class menetapkan bentuk yang wajib dimiliki setiap karyawan; setiap subclass menyediakan `pay`-nya sendiri. Kode yang bekerja dengan `Employee[]` memanggil `pay()` tanpa tahu class konkretnya (polimorfisme).

    **Praktik.** Parameter property (`private monthly: number`) mendeklarasikan dan mengisi field langsung di signature constructor; `super(name)` harus dipanggil sebelum `this` dipakai. Lembur adalah jam di atas 160, tidak pernah negatif.
    ''')),
])

exam(L, 'interfaces', [
  Q(('Can a plain object literal satisfy an interface?', 'Bisakah object literal biasa memenuhi sebuah interface?'),
    [('No, only classes', 'Tidak, hanya class'), ('Yes, if it has the required members', 'Ya, jika punya anggota yang diwajibkan'), ('Only with `implements`', 'Hanya dengan `implements`')], 1,
    ('Typing is structural.', 'Pengetikannya struktural.')),
  Q(('What does `K extends keyof T` guarantee?', 'Apa yang dijamin `K extends keyof T`?'),
    [('K is a property name of T', 'K adalah nama properti dari T'), ('K is a subclass of T', 'K adalah subclass dari T'), ('K is a number', 'K adalah angka')], 0,
    ('So `T[K]` is a valid type.', 'Sehingga `T[K]` adalah tipe yang sah.')),
  Q(('What does `Omit<User, "password">` produce?', 'Apa yang dihasilkan `Omit<User, "password">`?'),
    [('User without the password property', 'User tanpa properti password'), ('Only the password', 'Hanya password'), ('A User with optional password', 'User dengan password opsional')], 0,
    ('`Pick` is the opposite.', '`Pick` adalah kebalikannya.')),
], [
  T(('Generic stack', 'Stack generic'),
    ('''
    Implement `class Stack<T>` with `push(item)`, `pop(): T | undefined`, `peek(): T | undefined` and a `size` getter. Commands: `push x`, `pop`, `peek`, `size`. Print the result of every command except `push`; print `empty` when `pop` or `peek` finds nothing.
    ''', '''
    Implementasikan `class Stack<T>` dengan `push(item)`, `pop(): T | undefined`, `peek(): T | undefined`, dan getter `size`. Perintah: `push x`, `pop`, `peek`, `size`. Cetak hasil setiap perintah kecuali `push`; cetak `empty` ketika `pop` atau `peek` tidak menemukan apa pun.
    '''),
    '''
    class Stack<T> {
      @TODO@
      push(item: T): void {}
      pop(): T | undefined {
        return undefined;
      }
      peek(): T | undefined {
        return undefined;
      }
      get size(): number {
        return 0;
      }
    }

    const stack = new Stack<string>();
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [cmd, arg] = line.split(" ");
      if (cmd === "push") stack.push(arg);
      else if (cmd === "pop") console.log(stack.pop() ?? "empty");
      else if (cmd === "peek") console.log(stack.peek() ?? "empty");
      else console.log(stack.size);
    }
    ''',
    '''
    class Stack<T> {
      private items: T[] = [];
      push(item: T): void {
        this.items.push(item);
      }
      pop(): T | undefined {
        return this.items.pop();
      }
      peek(): T | undefined {
        return this.items.at(-1);
      }
      get size(): number {
        return this.items.length;
      }
    }

    const stack = new Stack<string>();
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [cmd, arg] = line.split(" ");
      if (cmd === "push") stack.push(arg);
      else if (cmd === "pop") console.log(stack.pop() ?? "empty");
      else if (cmd === "peek") console.log(stack.peek() ?? "empty");
      else console.log(stack.size);
    }
    ''',
    [('push a\npush b\npeek\npop\nsize\n', 'b\nb\n1\n'), ('pop\npeek\nsize\n', 'empty\nempty\n0\n'), ('push x\npop\npop\n', 'x\nempty\n')],
    ('''
    **Theory.** `Stack<T>` is written once and used with any element type; `new Stack<string>()` fixes `T` to `string`, so pushing a number would be a compile error.

    **Practice.** Delegate to a private array: `push`, `pop` and `at(-1)` already return `T | undefined` where needed. Callers handle the empty case with `??`.
    ''', '''
    **Teori.** `Stack<T>` ditulis sekali dan dipakai dengan tipe elemen apa pun; `new Stack<string>()` menetapkan `T` menjadi `string`, sehingga mendorong angka akan menjadi error kompilasi.

    **Praktik.** Serahkan ke array privat: `push`, `pop`, dan `at(-1)` sudah mengembalikan `T | undefined` di tempat yang dibutuhkan. Pemanggil menangani kasus kosong dengan `??`.
    ''')),
  T(('Group by key', 'Kelompokkan menurut kunci'),
    ('''
    Write `groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]>`. Each input line is `name city level`; group the people by the property named on the first line (`city` or `level`) and print `value: name, name` per group, in first-seen order of the values and the names.
    ''', '''
    Tulis `groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]>`. Setiap baris input berisi `nama kota level`; kelompokkan orang-orangnya menurut properti yang disebut di baris pertama (`city` atau `level`) lalu cetak `nilai: nama, nama` per kelompok, sesuai urutan pertama muncul dari nilai dan namanya.
    '''),
    '''
    interface Person {
      name: string;
      city: string;
      level: string;
    }

    function groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]> {
      @TODO@
      return new Map();
    }

    const key = prompt() === "level" ? "level" : "city";
    const people: Person[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, city, level] = line.split(" ");
      people.push({ name, city, level });
    }
    for (const [value, group] of groupBy(people, key)) {
      console.log(`${value}: ${group.map((p) => p.name).join(", ")}`);
    }
    ''',
    '''
    interface Person {
      name: string;
      city: string;
      level: string;
    }

    function groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]> {
      const groups = new Map<T[K], T[]>();
      for (const item of items) {
        const value = item[key];
        const list = groups.get(value);
        if (list) list.push(item);
        else groups.set(value, [item]);
      }
      return groups;
    }

    const key = prompt() === "level" ? "level" : "city";
    const people: Person[] = [];
    let line: string | null;
    while ((line = prompt()) !== null) {
      const [name, city, level] = line.split(" ");
      people.push({ name, city, level });
    }
    for (const [value, group] of groupBy(people, key)) {
      console.log(`${value}: ${group.map((p) => p.name).join(", ")}`);
    }
    ''',
    [('city\nana Medan junior\nbudi Solo senior\ncici Medan senior\n', 'Medan: ana, cici\nSolo: budi\n'), ('level\nana Medan junior\nbudi Solo senior\ncici Medan senior\n', 'junior: ana\nsenior: budi, cici\n'), ('city\nx A a\n', 'A: x\n')],
    ('''
    **Theory.** `K extends keyof T` restricts `key` to real property names, and `T[K]` is the type of that property, which becomes the Map's key type. A typo such as `"cty"` would not compile.

    **Practice.** Get the list for a value, push into it if it exists, otherwise start a new one. A `Map` keeps insertion order, which gives the first-seen order the task asks for.
    ''', '''
    **Teori.** `K extends keyof T` membatasi `key` pada nama properti yang benar-benar ada, dan `T[K]` adalah tipe properti itu, yang menjadi tipe kunci Map. Salah ketik seperti `"cty"` tidak akan terkompilasi.

    **Praktik.** Ambil daftar untuk sebuah nilai, tambahkan ke sana jika sudah ada, kalau tidak mulai daftar baru. `Map` menjaga urutan penambahan, yang memberi urutan pertama muncul seperti yang diminta soal.
    ''')),
])
