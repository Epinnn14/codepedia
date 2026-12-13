import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'java'

exam(L, 'collections', [
  Q(('Which list cannot be changed after creation?', 'List mana yang tidak bisa diubah setelah dibuat?'),
    [('`new ArrayList<>()`', '`new ArrayList<>()`'), ('`List.of(1, 2)`', '`List.of(1, 2)`'), ('`new LinkedList<>()`', '`new LinkedList<>()`')], 1,
    ('add throws UnsupportedOperationException.', 'add melempar UnsupportedOperationException.')),
  Q(('What does `Comparator.comparing(P::age).reversed()` sort by?', 'Menurut apa `Comparator.comparing(P::age).reversed()` mengurutkan?'),
    [('Age, oldest first', 'Umur, yang tertua dulu'), ('Age, youngest first', 'Umur, yang termuda dulu'), ('Name', 'Nama')], 0,
    ('reversed flips the order.', 'reversed membalik urutannya.')),
  Q(('What replaces tuples in modern Java?', 'Apa pengganti tuple di Java modern?'),
    [('Records', 'Record'), ('Arrays of Object', 'Array Object'), ('Maps', 'Map')], 0,
    ('They have named, typed components.', 'Record punya komponen bernama dan bertipe.')),
], [
  T(('Top three', 'Tiga teratas'),
    ('''
    Each line is `name score`. Store the entries as records and print the three highest as `rank. name score` (fewer if there are fewer); ties sorted by name A to Z. Use `List.sort` with a `Comparator`.
    ''', '''
    Setiap baris berisi `nama skor`. Simpan entrinya sebagai record lalu cetak tiga tertinggi sebagai `peringkat. nama skor` (lebih sedikit jika datanya lebih sedikit); skor seri diurutkan menurut nama A sampai Z. Pakai `List.sort` dengan `Comparator`.
    '''),
    '''
    import java.util.*;

    public class Main {
        record Entry(String name, int score) {}

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Entry> entries = new ArrayList<>();
            while (in.hasNext()) entries.add(new Entry(in.next(), in.nextInt()));
            @TODO@
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        record Entry(String name, int score) {}

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Entry> entries = new ArrayList<>();
            while (in.hasNext()) entries.add(new Entry(in.next(), in.nextInt()));
            entries.sort(Comparator.comparingInt(Entry::score).reversed().thenComparing(Entry::name));
            for (int i = 0; i < Math.min(3, entries.size()); i++) {
                Entry e = entries.get(i);
                System.out.println((i + 1) + ". " + e.name() + " " + e.score());
            }
        }
    }
    ''',
    [('ana 70\nbudi 95\ncici 80\ndedi 60\n', '1. budi 95\n2. cici 80\n3. ana 70\n'), ('zaki 50\nadi 50\n', '1. adi 50\n2. zaki 50\n'), ('x 1\ny 3\nz 3\nw 3\n', '1. w 3\n2. y 3\n3. z 3\n')],
    ('''
    **Theory.** A record bundles name and score with typed accessors. `comparingInt(...).reversed().thenComparing(...)` builds a two-level ordering without writing compare logic by hand.

    **Practice.** Sort the whole list, then print up to `Math.min(3, size)` entries so short lists work too.
    ''', '''
    **Teori.** Record menggabungkan nama dan skor dengan accessor bertipe. `comparingInt(...).reversed().thenComparing(...)` membangun urutan dua tingkat tanpa menulis logika pembanding dengan tangan.

    **Praktik.** Urutkan seluruh list, lalu cetak paling banyak `Math.min(3, size)` entri agar list pendek juga berjalan.
    ''')),
  T(('Rotate and chunk', 'Putar dan potong'),
    ('''
    The first line holds numbers, the second `k size`. Write generic `static <T> List<T> rotate(List<T> xs, int k)` (left by k, k may exceed the size, new list) and `static <T> List<List<T>> chunk(List<T> xs, int size)`. Print the rotated list and its chunks.
    ''', '''
    Baris pertama berisi angka-angka, baris kedua `k size`. Tulis `static <T> List<T> rotate(List<T> xs, int k)` (ke kiri sebanyak k, k boleh melebihi ukurannya, list baru) dan `static <T> List<List<T>> chunk(List<T> xs, int size)` yang generic. Cetak list hasil putaran dan potongannya.
    '''),
    '''
    import java.util.*;

    public class Main {
        static <T> List<T> rotate(List<T> xs, int k) {
            @TODO@
            return xs;
        }

        static <T> List<List<T>> chunk(List<T> xs, int size) {
            return List.of();
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Integer> nums = new ArrayList<>();
            for (String s : in.nextLine().strip().split("\\\\s+")) nums.add(Integer.parseInt(s));
            int k = in.nextInt(), size = in.nextInt();
            List<Integer> rotated = rotate(nums, k);
            System.out.println(rotated);
            System.out.println(chunk(rotated, size));
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        static <T> List<T> rotate(List<T> xs, int k) {
            if (xs.isEmpty()) return List.of();
            int s = k % xs.size();
            List<T> out = new ArrayList<>(xs.subList(s, xs.size()));
            out.addAll(xs.subList(0, s));
            return out;
        }

        static <T> List<List<T>> chunk(List<T> xs, int size) {
            List<List<T>> out = new ArrayList<>();
            for (int i = 0; i < xs.size(); i += size) out.add(xs.subList(i, Math.min(i + size, xs.size())));
            return out;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Integer> nums = new ArrayList<>();
            for (String s : in.nextLine().strip().split("\\\\s+")) nums.add(Integer.parseInt(s));
            int k = in.nextInt(), size = in.nextInt();
            List<Integer> rotated = rotate(nums, k);
            System.out.println(rotated);
            System.out.println(chunk(rotated, size));
        }
    }
    ''',
    [('1 2 3 4 5\n2 2\n', '[3, 4, 5, 1, 2]\n[[3, 4], [5, 1], [2]]\n'), ('7 8 9\n4 3\n', '[8, 9, 7]\n[[8, 9, 7]]\n'), ('1 2 3 4\n0 1\n', '[1, 2, 3, 4]\n[[1], [2], [3], [4]]\n')],
    ('''
    **Theory.** A type parameter `<T>` makes the methods work for any element type while keeping it: `rotate` of a `List<Integer>` returns `List<Integer>`. `subList` is a view of the original, so copy it into a new list before adding.

    **Practice.** `k % size` handles large shifts (guard the empty list first). Chunks use `Math.min(i + size, size())` so the last one may be shorter.
    ''', '''
    **Teori.** Parameter tipe `<T>` membuat method bekerja untuk tipe elemen apa pun sambil mempertahankannya: `rotate` dari `List<Integer>` mengembalikan `List<Integer>`. `subList` adalah tampilan atas list aslinya, jadi salin ke list baru sebelum menambah.

    **Praktik.** `k % size` menangani pergeseran besar (jaga list kosong lebih dulu). Potongan memakai `Math.min(i + size, size())` sehingga yang terakhir boleh lebih pendek.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('Which map keeps insertion order?', 'Map mana yang menjaga urutan penambahan?'),
    [('`HashMap`', '`HashMap`'), ('`LinkedHashMap`', '`LinkedHashMap`'), ('`TreeMap`', '`TreeMap`')], 1,
    ('TreeMap sorts by key.', 'TreeMap mengurutkan menurut kunci.')),
  Q(('What does `map.getOrDefault("x", 0)` return for a missing key?', 'Apa yang dikembalikan `map.getOrDefault("x", 0)` untuk kunci yang tidak ada?'),
    [('`null`', '`null`'), ('`0`', '`0`'), ('It throws', 'Melempar error')], 1,
    ('get would return null.', 'get akan mengembalikan null.')),
  Q(('What does `set.add(x)` return when x is already present?', 'Apa yang dikembalikan `set.add(x)` ketika x sudah ada?'),
    [('`true`', '`true`'), ('`false`', '`false`'), ('It throws', 'Melempar error')], 1,
    ('Handy for detecting duplicates.', 'Berguna untuk mendeteksi duplikat.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all words, lower-case them and strip the characters `.,!?` from both ends; skip words that become empty. Print `word count` lines, most frequent first and A to Z on ties. Use `merge` to count.
    ''', '''
    Baca semua kata, ubah ke huruf kecil, dan buang karakter `.,!?` dari kedua ujungnya; lewati kata yang menjadi kosong. Cetak baris `kata jumlah`, dari yang paling sering dan A sampai Z jika seri. Pakai `merge` untuk menghitung.
    '''),
    '''
    import java.util.*;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Map<String, Integer> counts = new HashMap<>();
            while (in.hasNext()) {
                String w = in.next();
                @TODO@
            }
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Map<String, Integer> counts = new HashMap<>();
            while (in.hasNext()) {
                String w = in.next().toLowerCase().replaceAll("^[.,!?]+|[.,!?]+$", "");
                if (!w.isEmpty()) counts.merge(w, 1, Integer::sum);
            }
            List<Map.Entry<String, Integer>> entries = new ArrayList<>(counts.entrySet());
            entries.sort(Map.Entry.<String, Integer>comparingByValue().reversed().thenComparing(Map.Entry.comparingByKey()));
            for (Map.Entry<String, Integer> e : entries) System.out.println(e.getKey() + " " + e.getValue());
        }
    }
    ''',
    [('The cat. The hat!\n', 'the 2\ncat 1\nhat 1\n'), ('Go, go, GO?\nstop\n', 'go 3\nstop 1\n'), ('!!! ...\n', '')],
    ('''
    **Theory.** `merge(w, 1, Integer::sum)` starts a new key at 1 and adds 1 to an existing one. A `HashMap` has no order, so copy its entries into a list and sort them.

    **Practice.** The anchored regular expression trims punctuation only at the ends. `comparingByValue().reversed().thenComparing(comparingByKey())` gives "count descending, then word".
    ''', '''
    **Teori.** `merge(w, 1, Integer::sum)` memulai kunci baru dari 1 dan menambah 1 pada kunci yang sudah ada. `HashMap` tidak berurutan, jadi salin entrinya ke list lalu urutkan.

    **Praktik.** Regular expression berjangkar hanya memangkas tanda baca di ujung. `comparingByValue().reversed().thenComparing(comparingByKey())` memberi "jumlah menurun, lalu kata".
    ''')),
  T(('Course overlap', 'Irisan kelas'),
    ('''
    Two lines list student names for two courses. Print `both: …`, `only first: …` and `only second: …` with names sorted and joined by `, `, or `-` when empty. Use `TreeSet` with `retainAll` and `removeAll` on copies.
    ''', '''
    Dua baris mendaftar nama siswa untuk dua kelas. Cetak `both: …`, `only first: …`, dan `only second: …` dengan nama terurut dan digabung `, `, atau `-` jika kosong. Pakai `TreeSet` dengan `retainAll` dan `removeAll` pada salinan.
    '''),
    '''
    import java.util.*;

    public class Main {
        static Set<String> toSet(String line) {
            return new TreeSet<>(Arrays.asList(line.strip().split("\\\\s+")));
        }

        static String show(Set<String> s) {
            @TODO@
            return "-";
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Set<String> first = toSet(in.nextLine()), second = toSet(in.nextLine());
            System.out.println("both: " + show(first) + " " + second.size());
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        static Set<String> toSet(String line) {
            return new TreeSet<>(Arrays.asList(line.strip().split("\\\\s+")));
        }

        static String show(Set<String> s) {
            return s.isEmpty() ? "-" : String.join(", ", s);
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Set<String> first = toSet(in.nextLine()), second = toSet(in.nextLine());
            Set<String> both = new TreeSet<>(first);
            both.retainAll(second);
            Set<String> onlyFirst = new TreeSet<>(first);
            onlyFirst.removeAll(second);
            Set<String> onlySecond = new TreeSet<>(second);
            onlySecond.removeAll(first);
            System.out.println("both: " + show(both));
            System.out.println("only first: " + show(onlyFirst));
            System.out.println("only second: " + show(onlySecond));
        }
    }
    ''',
    [('ana budi cici\ncici dedi ana\n', 'both: ana, cici\nonly first: budi\nonly second: dedi\n'), ('x y\nx y\n', 'both: x, y\nonly first: -\nonly second: -\n'), ('a\nb\n', 'both: -\nonly first: a\nonly second: b\n')],
    ('''
    **Theory.** `retainAll` keeps only common elements (intersection) and `removeAll` drops the other set's elements (difference); both change the set they are called on, so work on copies.

    **Practice.** A `TreeSet` keeps names sorted, so `String.join` prints them in order without a separate sort.
    ''', '''
    **Teori.** `retainAll` hanya menyimpan elemen yang sama (irisan) dan `removeAll` membuang elemen milik set lain (selisih); keduanya mengubah set tempat ia dipanggil, jadi kerjakan pada salinan.

    **Praktik.** `TreeSet` menjaga nama tetap terurut, sehingga `String.join` mencetaknya berurutan tanpa pengurutan terpisah.
    ''')),
])

exam(L, 'oop', [
  Q(('What does `private` on a field achieve?', 'Apa yang dicapai `private` pada sebuah field?'),
    [('Faster access', 'Akses lebih cepat'), ('Only the class itself can touch it', 'Hanya class itu sendiri yang bisa menyentuhnya'), ('It becomes constant', 'Ia menjadi konstanta')], 1,
    ('Methods guard the rules.', 'Method yang menjaga aturannya.')),
  Q(('What does `super(name)` in a constructor do?', 'Apa yang dilakukan `super(name)` di sebuah constructor?'),
    [('Calls the parent class constructor', 'Memanggil constructor class induk'), ('Creates a new parent object', 'Membuat objek induk baru'), ('Nothing', 'Tidak ada')], 0,
    ('It must be the first statement.', 'Ia harus menjadi pernyataan pertama.')),
  Q(('Which methods should be overridden together?', 'Method mana yang sebaiknya di-override bersamaan?'),
    [('`equals` and `hashCode`', '`equals` dan `hashCode`'), ('`toString` and `clone`', '`toString` dan `clone`'), ('`main` and `run`', '`main` dan `run`')], 0,
    ('Equal objects need equal hash codes.', 'Objek yang sama butuh hash code yang sama.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Implement class `Account` with a private balance, `deposit(long)` and `withdraw(long)` that throw `IllegalArgumentException` with `amount must be positive` for amounts `<= 0` and `IllegalStateException` with `insufficient funds` when the balance is too small, and `getBalance()`. Input: owner name, then `d n` / `w n` lines. Print `owner: balance` after each, or `error: <message>`.
    ''', '''
    Implementasikan class `Account` dengan saldo privat, `deposit(long)` dan `withdraw(long)` yang melempar `IllegalArgumentException` dengan `amount must be positive` untuk nominal `<= 0` dan `IllegalStateException` dengan `insufficient funds` ketika saldonya kurang, serta `getBalance()`. Input: nama pemilik, lalu baris `d n` / `w n`. Cetak `pemilik: saldo` setelah setiap perintah, atau `error: <pesan>`.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static class Account {
            final String owner;
            @TODO@
            Account(String owner) { this.owner = owner; }
            void deposit(long n) {}
            void withdraw(long n) {}
            long getBalance() { return 0; }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Account acc = new Account(in.next());
            while (in.hasNext()) {
                String cmd = in.next();
                long n = in.nextLong();
                try {
                    if (cmd.equals("d")) acc.deposit(n);
                    else acc.withdraw(n);
                    System.out.println(acc.owner + ": " + acc.getBalance());
                } catch (IllegalArgumentException | IllegalStateException e) {
                    System.out.println("error: " + e.getMessage());
                }
            }
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        static class Account {
            final String owner;
            private long balance;
            Account(String owner) { this.owner = owner; }

            void deposit(long n) {
                if (n <= 0) throw new IllegalArgumentException("amount must be positive");
                balance += n;
            }

            void withdraw(long n) {
                if (n <= 0) throw new IllegalArgumentException("amount must be positive");
                if (n > balance) throw new IllegalStateException("insufficient funds");
                balance -= n;
            }

            long getBalance() { return balance; }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Account acc = new Account(in.next());
            while (in.hasNext()) {
                String cmd = in.next();
                long n = in.nextLong();
                try {
                    if (cmd.equals("d")) acc.deposit(n);
                    else acc.withdraw(n);
                    System.out.println(acc.owner + ": " + acc.getBalance());
                } catch (IllegalArgumentException | IllegalStateException e) {
                    System.out.println("error: " + e.getMessage());
                }
            }
        }
    }
    ''',
    [('Nina\nd 100\nw 30\n', 'Nina: 100\nNina: 70\n'), ('Budi\nw 5\nd -1\nd 5\nw 5\n', 'error: insufficient funds\nerror: amount must be positive\nBudi: 5\nBudi: 0\n'), ('X\nd 0\n', 'error: amount must be positive\n')],
    ('''
    **Theory.** Encapsulation: the balance is private and only changes through methods that check their arguments first, so the object can never reach an invalid state. Unchecked exceptions report misuse to the caller.

    **Practice.** Validate the amount before the balance so messages follow the rules in order; a multi-catch (`A | B e`) handles both exception types in one block.
    ''', '''
    **Teori.** Enkapsulasi: saldo bersifat privat dan hanya berubah lewat method yang memeriksa argumennya lebih dulu, sehingga objek tidak pernah mencapai keadaan yang tidak sah. Exception unchecked melaporkan pemakaian yang salah kepada pemanggil.

    **Praktik.** Validasi nominal sebelum saldo agar pesannya mengikuti urutan aturannya; multi-catch (`A | B e`) menangani kedua tipe exception dalam satu blok.
    ''')),
  T(('Employees and pay', 'Karyawan dan gaji'),
    ('''
    Create an abstract class `Employee(String name)` with abstract `long pay()`, and subclasses `Salaried(name, monthly)` and `Hourly(name, rate, hours)` where hours above 160 pay 1.5×. Lines are `s name monthly` or `h name rate hours`; print `name: pay` per employee and `total: <sum>`.
    ''', '''
    Buat abstract class `Employee(String name)` dengan `long pay()` yang abstrak, serta subclass `Salaried(name, monthly)` dan `Hourly(name, rate, hours)` dengan jam di atas 160 dibayar 1,5×. Barisnya `s nama bulanan` atau `h nama tarif jam`; cetak `nama: gaji` per karyawan dan `total: <jumlah>`.
    '''),
    '''
    import java.util.*;

    public class Main {
        static abstract class Employee {
            final String name;
            Employee(String name) { this.name = name; }
            abstract long pay();
        }
        @TODO@

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Employee> staff = new ArrayList<>();
            while (in.hasNext()) {
                String kind = in.next(), name = in.next();
            }
            System.out.println("total: " + staff.size());
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        static abstract class Employee {
            final String name;
            Employee(String name) { this.name = name; }
            abstract long pay();
        }

        static class Salaried extends Employee {
            private final long monthly;
            Salaried(String name, long monthly) { super(name); this.monthly = monthly; }
            @Override long pay() { return monthly; }
        }

        static class Hourly extends Employee {
            private final long rate, hours;
            Hourly(String name, long rate, long hours) { super(name); this.rate = rate; this.hours = hours; }
            @Override long pay() {
                long extra = Math.max(0, hours - 160);
                return rate * (hours - extra) + rate * extra * 3 / 2;
            }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Employee> staff = new ArrayList<>();
            while (in.hasNext()) {
                String kind = in.next(), name = in.next();
                if (kind.equals("s")) staff.add(new Salaried(name, in.nextLong()));
                else staff.add(new Hourly(name, in.nextLong(), in.nextLong()));
            }
            long total = 0;
            for (Employee e : staff) {
                System.out.println(e.name + ": " + e.pay());
                total += e.pay();
            }
            System.out.println("total: " + total);
        }
    }
    ''',
    [('s Ana 8000000\nh Budi 50000 100\n', 'Ana: 8000000\nBudi: 5000000\ntotal: 13000000\n'), ('h Cici 40000 170\n', 'Cici: 7000000\ntotal: 7000000\n'), ('s A 1\ns B 2\nh C 10 160\n', 'A: 1\nB: 2\nC: 1600\ntotal: 1603\n')],
    ('''
    **Theory.** The abstract class fixes what every employee has; each subclass supplies its own `pay`. A `List<Employee>` holds both kinds and each call runs the right override (polymorphism).

    **Practice.** Call `super(name)` first in each constructor. Multiply by 3 before dividing by 2 so integer arithmetic keeps the half.
    ''', '''
    **Teori.** Abstract class menetapkan apa yang dimiliki setiap karyawan; setiap subclass menyediakan `pay` miliknya. `List<Employee>` menampung kedua jenis dan setiap pemanggilan menjalankan override yang tepat (polimorfisme).

    **Praktik.** Panggil `super(name)` lebih dulu di setiap constructor. Kalikan 3 sebelum membagi 2 agar aritmetika bilangan bulat tidak kehilangan setengahnya.
    ''')),
])

exam(L, 'interfaces', [
  Q(('What does a `default` method in an interface provide?', 'Apa yang disediakan method `default` di sebuah interface?'),
    [('A body every implementer gets unless it overrides it', 'Isi yang didapat setiap pengimplementasi kecuali ia meng-override-nya'), ('A constructor', 'Constructor'), ('A static field', 'Field static')], 0,
    ('Interfaces can evolve without breaking implementers.', 'Interface bisa berkembang tanpa merusak pengimplementasinya.')),
  Q(('What does `<T extends Comparable<T>>` allow inside the method?', 'Apa yang diizinkan `<T extends Comparable<T>>` di dalam method?'),
    [('Calling compareTo on T values', 'Memanggil compareTo pada nilai T'), ('Creating new T objects', 'Membuat objek T baru'), ('Nothing', 'Tidak ada')], 0,
    ('The bound guarantees the method exists.', 'Batasannya menjamin method itu ada.')),
  Q(('Why return `Optional<T>` from `pop()`?', 'Mengapa mengembalikan `Optional<T>` dari `pop()`?'),
    [('To show in the type that the stack may be empty', 'Untuk menunjukkan di tipe bahwa stack bisa kosong'), ('For speed', 'Agar cepat'), ('Generics require it', 'Generic mewajibkannya')], 0,
    ('Callers handle it with orElse.', 'Pemanggil menanganinya dengan orElse.')),
], [
  T(('Generic stack', 'Stack generic'),
    ('''
    Implement `class Stack<T>` with `push(T)`, `Optional<T> pop()`, `Optional<T> peek()` and `int size()`. Commands: `push x`, `pop`, `peek`, `size`. Print the result of every command except `push`, with `empty` when pop or peek finds nothing.
    ''', '''
    Implementasikan `class Stack<T>` dengan `push(T)`, `Optional<T> pop()`, `Optional<T> peek()`, dan `int size()`. Perintah: `push x`, `pop`, `peek`, `size`. Cetak hasil setiap perintah kecuali `push`, dengan `empty` ketika pop atau peek tidak menemukan apa pun.
    '''),
    '''
    import java.util.*;

    public class Main {
        static class Stack<T> {
            @TODO@
            void push(T item) {}
            Optional<T> pop() { return Optional.empty(); }
            Optional<T> peek() { return Optional.empty(); }
            int size() { return 0; }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Stack<String> stack = new Stack<>();
            while (in.hasNext()) {
                switch (in.next()) {
                    case "push" -> stack.push(in.next());
                    case "pop" -> System.out.println(stack.pop().orElse("empty"));
                    case "peek" -> System.out.println(stack.peek().orElse("empty"));
                    default -> System.out.println(stack.size());
                }
            }
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        static class Stack<T> {
            private final List<T> items = new ArrayList<>();
            void push(T item) { items.add(item); }
            Optional<T> pop() { return items.isEmpty() ? Optional.empty() : Optional.of(items.remove(items.size() - 1)); }
            Optional<T> peek() { return items.isEmpty() ? Optional.empty() : Optional.of(items.get(items.size() - 1)); }
            int size() { return items.size(); }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Stack<String> stack = new Stack<>();
            while (in.hasNext()) {
                switch (in.next()) {
                    case "push" -> stack.push(in.next());
                    case "pop" -> System.out.println(stack.pop().orElse("empty"));
                    case "peek" -> System.out.println(stack.peek().orElse("empty"));
                    default -> System.out.println(stack.size());
                }
            }
        }
    }
    ''',
    [('push a\npush b\npeek\npop\nsize\n', 'b\nb\n1\n'), ('pop\npeek\nsize\n', 'empty\nempty\n0\n'), ('push x\npop\npop\n', 'x\nempty\n')],
    ('''
    **Theory.** `Stack<T>` is written once for every element type; `new Stack<String>()` fixes `T`, so pushing an `Integer` would not compile. `Optional` puts "maybe empty" into the return type.

    **Practice.** Delegate to a private `ArrayList`: the top of the stack is the last element. Check `isEmpty()` before removing so no exception is thrown.
    ''', '''
    **Teori.** `Stack<T>` ditulis sekali untuk setiap tipe elemen; `new Stack<String>()` menetapkan `T`, sehingga mendorong `Integer` tidak akan terkompilasi. `Optional` memasukkan "mungkin kosong" ke dalam tipe kembali.

    **Praktik.** Serahkan ke `ArrayList` privat: puncak stack adalah elemen terakhir. Periksa `isEmpty()` sebelum menghapus agar tidak ada exception yang dilempar.
    ''')),
  T(('Sealed payments', 'Pembayaran sealed'),
    ('''
    Define `sealed interface Payment` with records `Cash(long amount)`, `Card(long amount, String last4)` and `Transfer(long amount, String bank)`, and an interface method `long fee()`: cash 0, card 2% rounded down, transfer 2500. Lines are `cash 50000`, `card 120000 4242` or `transfer 75000 BCA`. Print a description with a pattern switch (`cash 50000 fee 0`, `card ****4242 120000 fee 2400`, `transfer BCA 75000 fee 2500`), then `fees <total>`.
    ''', '''
    Definisikan `sealed interface Payment` dengan record `Cash(long amount)`, `Card(long amount, String last4)`, dan `Transfer(long amount, String bank)`, serta method interface `long fee()`: cash 0, card 2% dibulatkan ke bawah, transfer 2500. Barisnya `cash 50000`, `card 120000 4242`, atau `transfer 75000 BCA`. Cetak deskripsi dengan pattern switch (`cash 50000 fee 0`, `card ****4242 120000 fee 2400`, `transfer BCA 75000 fee 2500`), lalu `fees <total>`.
    '''),
    '''
    import java.util.*;

    public class Main {
        @TODO@

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            long fees = 0;
            while (in.hasNextLine()) {
                String[] p = in.nextLine().split(" ");
                System.out.println(String.join("/", p));
            }
            System.out.println("fees " + fees);
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        sealed interface Payment permits Cash, Card, Transfer {
            long fee();
        }
        record Cash(long amount) implements Payment {
            public long fee() { return 0; }
        }
        record Card(long amount, String last4) implements Payment {
            public long fee() { return amount * 2 / 100; }
        }
        record Transfer(long amount, String bank) implements Payment {
            public long fee() { return 2500; }
        }

        static Payment parse(String[] p) {
            long amount = Long.parseLong(p[1]);
            return switch (p[0]) {
                case "cash" -> new Cash(amount);
                case "card" -> new Card(amount, p[2]);
                default -> new Transfer(amount, p[2]);
            };
        }

        static String describe(Payment pay) {
            return switch (pay) {
                case Cash c -> "cash " + c.amount();
                case Card c -> "card ****" + c.last4() + " " + c.amount();
                case Transfer t -> "transfer " + t.bank() + " " + t.amount();
            } + " fee " + pay.fee();
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            long fees = 0;
            while (in.hasNextLine()) {
                Payment pay = parse(in.nextLine().split(" "));
                System.out.println(describe(pay));
                fees += pay.fee();
            }
            System.out.println("fees " + fees);
        }
    }
    ''',
    [('cash 50000\n', 'cash 50000 fee 0\nfees 0\n'), ('card 120000 4242\ntransfer 75000 BCA\n', 'card ****4242 120000 fee 2400\ntransfer BCA 75000 fee 2500\nfees 4900\n'), ('card 99 1111\ncash 1\n', 'card ****1111 99 fee 1\ncash 1 fee 0\nfees 1\n')],
    ('''
    **Theory.** The interface method `fee()` is polymorphic behaviour each record implements; the sealed hierarchy lets a pattern `switch` cover every type without a `default`, and adding a fourth payment type would break the build until `describe` handles it.

    **Practice.** Record methods implementing an interface must be `public`. `amount * 2 / 100` multiplies first so integer division rounds down at the end.
    ''', '''
    **Teori.** Method interface `fee()` adalah perilaku polimorfik yang diimplementasikan setiap record; hierarki sealed memungkinkan `switch` pola mencakup setiap tipe tanpa `default`, dan menambahkan tipe pembayaran keempat akan menggagalkan build sampai `describe` menanganinya.

    **Praktik.** Method record yang mengimplementasikan interface harus `public`. `amount * 2 / 100` mengalikan lebih dulu agar pembagian bilangan bulat membulatkan ke bawah di akhir.
    ''')),
])
