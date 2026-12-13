import sys; sys.path.insert(0, 'tools/content')
from gen import *
L = 'java'

exam(L, 'memory', [
  Q(('What does `List<String> b = a;` copy?', 'Apa yang disalin `List<String> b = a;`?'),
    [('The list', 'List-nya'), ('The reference only', 'Hanya referensinya'), ('Each string', 'Setiap string')], 1,
    ('Both names now refer to one list.', 'Kedua nama kini merujuk satu list.')),
  Q(('Why copy a list passed into a constructor?', 'Mengapa menyalin list yang dioper ke constructor?'),
    [('So the caller cannot change the object’s state later', 'Agar pemanggil tidak bisa mengubah keadaan objek kemudian'), ('For speed', 'Agar cepat'), ('Lists cannot be stored', 'List tidak bisa disimpan')], 0,
    ('This is a defensive copy.', 'Inilah salinan defensif.')),
  Q(('What is wrong with `date.plusDays(1);` on its own?', 'Apa yang salah dengan `date.plusDays(1);` sendirian?'),
    [('Nothing', 'Tidak ada'), ('The new date is discarded; LocalDate is immutable', 'Tanggal barunya dibuang; LocalDate immutable'), ('It throws', 'Melempar error')], 1,
    ('Assign the result.', 'Berikan hasilnya.')),
], [
  T(('Immutable updates', 'Pembaruan imutabel'),
    ('''
    A todo is `record Todo(int id, String title, boolean done)`. The first line lists titles separated by `;` (ids start at 1). Each later line is `done <id>`, `rename <id> <title…>` or `remove <id>`; apply each by building a **new** list (unknown ids change nothing). Print the original list and the final list, one todo per line as `id title [x]` or `id title [ ]`, with a `===` line between them.
    ''', '''
    Sebuah todo adalah `record Todo(int id, String title, boolean done)`. Baris pertama mendaftar judul yang dipisah `;` (id mulai 1). Setiap baris berikutnya berisi `done <id>`, `rename <id> <judul…>`, atau `remove <id>`; terapkan masing-masing dengan membangun list **baru** (id yang tidak dikenal tidak mengubah apa pun). Cetak list asli dan list akhirnya, satu todo per baris sebagai `id judul [x]` atau `id judul [ ]`, dengan baris `===` di antaranya.
    '''),
    '''
    import java.util.*;

    public class Main {
        record Todo(int id, String title, boolean done) {}

        static List<Todo> apply(List<Todo> todos, String command) {
            @TODO@
            return todos;
        }

        static void print(List<Todo> todos) {
            for (Todo t : todos) System.out.println(t.id() + " " + t.title() + (t.done() ? " [x]" : " [ ]"));
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Todo> original = new ArrayList<>();
            String[] titles = in.nextLine().split(";");
            for (int i = 0; i < titles.length; i++) original.add(new Todo(i + 1, titles[i], false));
            List<Todo> todos = List.copyOf(original);
            while (in.hasNextLine()) todos = apply(todos, in.nextLine());
            print(original);
            System.out.println("===");
            print(todos);
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        record Todo(int id, String title, boolean done) {}

        static List<Todo> apply(List<Todo> todos, String command) {
            String[] p = command.split(" ", 3);
            int id = Integer.parseInt(p[1]);
            return switch (p[0]) {
                case "done" -> todos.stream().map(t -> t.id() == id ? new Todo(id, t.title(), true) : t).toList();
                case "rename" -> todos.stream().map(t -> t.id() == id ? new Todo(id, p[2], t.done()) : t).toList();
                case "remove" -> todos.stream().filter(t -> t.id() != id).toList();
                default -> todos;
            };
        }

        static void print(List<Todo> todos) {
            for (Todo t : todos) System.out.println(t.id() + " " + t.title() + (t.done() ? " [x]" : " [ ]"));
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Todo> original = new ArrayList<>();
            String[] titles = in.nextLine().split(";");
            for (int i = 0; i < titles.length; i++) original.add(new Todo(i + 1, titles[i], false));
            List<Todo> todos = List.copyOf(original);
            while (in.hasNextLine()) todos = apply(todos, in.nextLine());
            print(original);
            System.out.println("===");
            print(todos);
        }
    }
    ''',
    [('Buy rice;Call grandma\ndone 2\nrename 1 Buy rice and eggs\n', '1 Buy rice [ ]\n2 Call grandma [ ]\n===\n1 Buy rice and eggs [ ]\n2 Call grandma [x]\n'),
     ('a;b;c\nremove 2\ndone 3\n', '1 a [ ]\n2 b [ ]\n3 c [ ]\n===\n1 a [ ]\n3 c [x]\n'), ('x\ndone 9\nremove 7\n', '1 x [ ]\n===\n1 x [ ]\n')],
    ('''
    **Theory.** A record is immutable, so "changing" a todo means creating a new one; streams with `map` and `filter` build new lists and leave the input untouched. That is why printing `original` at the end still shows the first state.

    **Practice.** `split(" ", 3)` keeps the rest of a rename (which may contain spaces) as one piece. Unchanged todos are reused as-is, which keeps updates cheap.
    ''', '''
    **Teori.** Record tidak bisa diubah, jadi "mengubah" sebuah todo berarti membuat yang baru; stream dengan `map` dan `filter` membangun list baru dan membiarkan input tidak tersentuh. Itulah sebabnya mencetak `original` di akhir tetap menampilkan keadaan pertama.

    **Praktik.** `split(" ", 3)` menyimpan sisa perintah rename (yang mungkin berisi spasi) sebagai satu potong. Todo yang tidak berubah dipakai ulang apa adanya, sehingga pembaruan tetap murah.
    ''')),
  T(('Defensive team', 'Tim yang defensif'),
    ('''
    Implement `class Team` that copies the list given to its constructor, exposes members only through an unmodifiable `members()` view, and has `add(String)`. The program builds a team from the first line, then changes the original list with the second line's names, then tries to add `Eve` through `members()`. Print the team, `blocked` or `allowed`, and the team again after `team.add("Zed")`.
    ''', '''
    Implementasikan `class Team` yang menyalin list yang diberikan ke constructor-nya, memperlihatkan anggota hanya lewat tampilan `members()` yang tidak bisa diubah, dan punya `add(String)`. Program membangun tim dari baris pertama, lalu mengubah list aslinya dengan nama di baris kedua, lalu mencoba menambah `Eve` lewat `members()`. Cetak timnya, `blocked` atau `allowed`, dan timnya lagi setelah `team.add("Zed")`.
    '''),
    '''
    import java.util.*;

    public class Main {
        static class Team {
            @TODO@
            Team(List<String> names) {}
            List<String> members() { return new ArrayList<>(); }
            void add(String name) {}
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<String> names = new ArrayList<>(Arrays.asList(in.nextLine().split(" ")));
            Team team = new Team(names);
            names.addAll(Arrays.asList(in.nextLine().split(" ")));
            System.out.println(team.members());
            try {
                team.members().add("Eve");
                System.out.println("allowed");
            } catch (UnsupportedOperationException e) {
                System.out.println("blocked");
            }
            team.add("Zed");
            System.out.println(team.members());
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        static class Team {
            private final List<String> members;
            Team(List<String> names) { members = new ArrayList<>(names); }
            List<String> members() { return Collections.unmodifiableList(members); }
            void add(String name) { members.add(name); }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<String> names = new ArrayList<>(Arrays.asList(in.nextLine().split(" ")));
            Team team = new Team(names);
            names.addAll(Arrays.asList(in.nextLine().split(" ")));
            System.out.println(team.members());
            try {
                team.members().add("Eve");
                System.out.println("allowed");
            } catch (UnsupportedOperationException e) {
                System.out.println("blocked");
            }
            team.add("Zed");
            System.out.println(team.members());
        }
    }
    ''',
    [('Ana Budi\nMallory\n', '[Ana, Budi]\nblocked\n[Ana, Budi, Zed]\n'), ('X\nY Z\n', '[X]\nblocked\n[X, Zed]\n'), ('A B C\nD\n', '[A, B, C]\nblocked\n[A, B, C, Zed]\n')],
    ('''
    **Theory.** Storing the caller's list directly would share it (aliasing), so later changes outside the class would leak in. Copying on the way in and returning `Collections.unmodifiableList` on the way out keep the team's state under its own control.

    **Practice.** The view still reflects later changes made through `add`, because it wraps the same private list; only modification through the view is blocked.
    ''', '''
    **Teori.** Menyimpan list milik pemanggil secara langsung berarti berbagi list itu (aliasing), sehingga perubahan dari luar class kemudian ikut masuk. Menyalin saat masuk dan mengembalikan `Collections.unmodifiableList` saat keluar menjaga keadaan tim tetap di bawah kendalinya sendiri.

    **Praktik.** Tampilan itu tetap mencerminkan perubahan berikutnya yang dibuat lewat `add`, karena ia membungkus list privat yang sama; hanya perubahan lewat tampilannya yang diblokir.
    ''')),
])

exam(L, 'concurrency', [
  Q(('Why can two threads doing `count++` lose an update?', 'Mengapa dua thread yang melakukan `count++` bisa kehilangan pembaruan?'),
    [('`count++` is read, add, write, and the steps can interleave', '`count++` adalah baca, tambah, tulis, dan langkahnya bisa saling menyela'), ('ints are too small', 'int terlalu kecil'), ('Threads cannot write fields', 'Thread tidak bisa menulis field')], 0,
    ('Use synchronized or AtomicInteger.', 'Pakai synchronized atau AtomicInteger.')),
  Q(('What does an ExecutorService give you?', 'Apa yang diberikan ExecutorService?'),
    [('A pool of threads that runs submitted tasks', 'Kumpulan thread yang menjalankan tugas yang dikirim'), ('A database', 'Database'), ('A faster CPU', 'CPU yang lebih cepat')], 0,
    ('submit returns a Future.', 'submit mengembalikan Future.')),
  Q(('Which Java 21 feature makes one thread per task cheap?', 'Fitur Java 21 mana yang membuat satu thread per tugas menjadi murah?'),
    [('Virtual threads', 'Virtual thread'), ('Records', 'Record'), ('Text blocks', 'Text block')], 0,
    ('Executors.newVirtualThreadPerTaskExecutor().', 'Executors.newVirtualThreadPerTaskExecutor().')),
], [
  T(('Schedule a worker pool', 'Menjadwalkan worker pool'),
    ('''
    Model a thread pool on paper. The first line is the number of workers `k`; each further line is `name ms`. Jobs are taken in input order by whichever worker becomes free first (lowest worker number on ties). Print `worker <w> runs <name> from <start> to <end>` for each job, then `all done at <time>`.
    ''', '''
    Modelkan thread pool di atas kertas. Baris pertama adalah jumlah worker `k`; setiap baris berikutnya berisi `nama ms`. Pekerjaan diambil sesuai urutan input oleh worker yang paling dulu bebas (nomor worker terkecil jika seri). Cetak `worker <w> runs <nama> from <mulai> to <selesai>` untuk setiap pekerjaan, lalu `all done at <waktu>`.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            int k = in.nextInt();
            int[] freeAt = new int[k];
            while (in.hasNext()) {
                String name = in.next();
                int ms = in.nextInt();
                @TODO@
            }
            System.out.println("all done at 0");
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            int k = in.nextInt();
            int[] freeAt = new int[k];
            while (in.hasNext()) {
                String name = in.next();
                int ms = in.nextInt();
                int w = 0;
                for (int i = 1; i < k; i++) {
                    if (freeAt[i] < freeAt[w]) w = i;
                }
                int start = freeAt[w];
                freeAt[w] = start + ms;
                System.out.println("worker " + (w + 1) + " runs " + name + " from " + start + " to " + freeAt[w]);
            }
            int end = 0;
            for (int t : freeAt) end = Math.max(end, t);
            System.out.println("all done at " + end);
        }
    }
    ''',
    [('2\na 100\nb 40\nc 40\nd 10\n', 'worker 1 runs a from 0 to 100\nworker 2 runs b from 0 to 40\nworker 2 runs c from 40 to 80\nworker 2 runs d from 80 to 90\nall done at 100\n'),
     ('1\nx 20\ny 30\n', 'worker 1 runs x from 0 to 20\nworker 1 runs y from 20 to 50\nall done at 50\n'), ('3\np 5\n', 'worker 1 runs p from 0 to 5\nall done at 5\n')],
    ('''
    **Theory.** A fixed pool of `k` threads limits how many jobs run at once; a job waits until a worker is free. Total time is set by the busiest worker, not the sum of all jobs, which is why pools speed up independent work.

    **Practice.** Keep the time each worker becomes free; pick the minimum with strict `<` so the lowest number wins ties. This is the same bookkeeping an `ExecutorService` does for you with real threads.
    ''', '''
    **Teori.** Pool tetap berisi `k` thread membatasi berapa pekerjaan yang berjalan sekaligus; sebuah pekerjaan menunggu sampai ada worker yang bebas. Total waktunya ditentukan oleh worker tersibuk, bukan jumlah semua pekerjaan, itulah sebabnya pool mempercepat pekerjaan yang saling bebas.

    **Praktik.** Simpan waktu setiap worker menjadi bebas; pilih yang minimum dengan `<` yang ketat agar nomor terkecil menang ketika seri. Ini pembukuan yang sama dengan yang dikerjakan `ExecutorService` untukmu dengan thread sungguhan.
    ''')),
  T(('Thread-safe counters', 'Penghitung yang thread-safe'),
    ('''
    Implement `class Stats` safe for many threads: `synchronized void record(String key)` counts per key in a `HashMap`, an `AtomicInteger total` counts all calls, and `synchronized Map<String, Integer> snapshot()` returns a sorted copy. Read words from the input, record each, then print the snapshot and `total <n>`.
    ''', '''
    Implementasikan `class Stats` yang aman untuk banyak thread: `synchronized void record(String key)` menghitung per kunci di `HashMap`, `AtomicInteger total` menghitung semua pemanggilan, dan `synchronized Map<String, Integer> snapshot()` mengembalikan salinan yang terurut. Baca kata dari input, catat masing-masing, lalu cetak snapshot-nya dan `total <n>`.
    '''),
    '''
    import java.util.*;
    import java.util.concurrent.atomic.AtomicInteger;

    public class Main {
        static class Stats {
            @TODO@
            void record(String key) {}
            Map<String, Integer> snapshot() { return Map.of(); }
            int total() { return 0; }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Stats stats = new Stats();
            while (in.hasNext()) stats.record(in.next());
            System.out.println(stats.snapshot());
            System.out.println("total " + stats.total());
        }
    }
    ''',
    '''
    import java.util.*;
    import java.util.concurrent.atomic.AtomicInteger;

    public class Main {
        static class Stats {
            private final Map<String, Integer> counts = new HashMap<>();
            private final AtomicInteger total = new AtomicInteger();

            synchronized void record(String key) {
                counts.merge(key, 1, Integer::sum);
                total.incrementAndGet();
            }

            synchronized Map<String, Integer> snapshot() { return new TreeMap<>(counts); }

            int total() { return total.get(); }
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            Stats stats = new Stats();
            while (in.hasNext()) stats.record(in.next());
            System.out.println(stats.snapshot());
            System.out.println("total " + stats.total());
        }
    }
    ''',
    [('get post get\n', '{get=2, post=1}\ntotal 3\n'), ('a\n', '{a=1}\ntotal 1\n'), ('x y x y x\n', '{x=3, y=2}\ntotal 5\n')],
    ('''
    **Theory.** `synchronized` methods hold the object's lock, so a `merge` on the non-thread-safe `HashMap` never runs in two threads at once. `AtomicInteger` updates one number safely without a lock. Returning a copy means callers never read the map while another thread changes it.

    **Practice.** The program here runs on one thread, but the class would behave the same under an `ExecutorService` with many threads calling `record`. A `TreeMap` copy also gives sorted output.
    ''', '''
    **Teori.** Method `synchronized` memegang lock objeknya, sehingga `merge` pada `HashMap` yang tidak thread-safe tidak pernah berjalan di dua thread sekaligus. `AtomicInteger` memperbarui satu angka dengan aman tanpa lock. Mengembalikan salinan berarti pemanggil tidak pernah membaca map ketika thread lain sedang mengubahnya.

    **Praktik.** Program di sini berjalan di satu thread, tetapi class-nya akan berperilaku sama di bawah `ExecutorService` dengan banyak thread yang memanggil `record`. Salinan berupa `TreeMap` juga memberi output yang terurut.
    ''')),
])

exam(L, 'testing', [
  Q(('Which annotation runs one test per row of data?', 'Anotasi mana yang menjalankan satu tes per baris data?'),
    [('`@ParameterizedTest`', '`@ParameterizedTest`'), ('`@RepeatedTest`', '`@RepeatedTest`'), ('`@Data`', '`@Data`')], 0,
    ('Rows come from @CsvSource or similar.', 'Barisnya berasal dari @CsvSource atau sejenisnya.')),
  Q(('What does `assertEquals(expected, actual)` report on failure?', 'Apa yang dilaporkan `assertEquals(diharapkan, sebenarnya)` saat gagal?'),
    [('Nothing', 'Tidak ada'), ('Both values', 'Kedua nilai'), ('Only the line', 'Hanya barisnya')], 1,
    ('Argument order matters for the message.', 'Urutan argumen penting untuk pesannya.')),
  Q(('Why pass a `LocalTime` into a method instead of calling `LocalTime.now()` inside?', 'Mengapa mengoper `LocalTime` ke method alih-alih memanggil `LocalTime.now()` di dalamnya?'),
    [('Tests can use fixed times', 'Tes bisa memakai waktu tetap'), ('It is faster', 'Lebih cepat'), ('now() is removed', 'now() sudah dihapus')], 0,
    ('Explicit inputs make code testable.', 'Input yang eksplisit membuat kode mudah diuji.')),
], [
  T(('Make the tests pass', 'Buat tesnya lolos'),
    ('''
    The starter has a tiny test harness and a buggy `slug`. A slug is lower case, with each run of characters other than `a`–`z` and `0`–`9` replaced by one `-`, and no `-` at either end. Fix `slug`; the program prints the test summary, then the slug of each input line.
    ''', '''
    Kode awal berisi harness tes kecil dan `slug` yang punya bug. Slug berhuruf kecil, setiap rangkaian karakter selain `a`–`z` dan `0`–`9` diganti satu `-`, dan tidak ada `-` di kedua ujung. Perbaiki `slug`; program mencetak ringkasan tes, lalu slug dari setiap baris input.
    '''),
    '''
    import java.util.Scanner;

    public class Main {
        static String slug(String title) {
            @TODO@
            return title.toLowerCase().replace(" ", "-");
        }

        public static void main(String[] args) {
            String[][] cases = {
                {"Hello World", "hello-world"},
                {"  Java 21: what's new?  ", "java-21-what-s-new"},
                {"!!!", ""},
            };
            int failed = 0;
            for (String[] c : cases) {
                String got = slug(c[0]);
                if (!got.equals(c[1])) {
                    failed++;
                    System.out.println("FAIL \\"" + c[0] + "\\": got \\"" + got + "\\"");
                }
            }
            System.out.println(failed == 0 ? "all tests pass" : failed + " failed");
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) System.out.println(slug(in.nextLine()));
        }
    }
    ''',
    '''
    import java.util.Scanner;

    public class Main {
        static String slug(String title) {
            return title.toLowerCase().replaceAll("[^a-z0-9]+", "-").replaceAll("^-+|-+$", "");
        }

        public static void main(String[] args) {
            String[][] cases = {
                {"Hello World", "hello-world"},
                {"  Java 21: what's new?  ", "java-21-what-s-new"},
                {"!!!", ""},
            };
            int failed = 0;
            for (String[] c : cases) {
                String got = slug(c[0]);
                if (!got.equals(c[1])) {
                    failed++;
                    System.out.println("FAIL \\"" + c[0] + "\\": got \\"" + got + "\\"");
                }
            }
            System.out.println(failed == 0 ? "all tests pass" : failed + " failed");
            Scanner in = new Scanner(System.in);
            while (in.hasNextLine()) System.out.println(slug(in.nextLine()));
        }
    }
    ''',
    [('Learn Rust in 2026!\n', 'all tests pass\nlearn-rust-in-2026\n'), ('a--b\n', 'all tests pass\na-b\n'), ('Café au lait\n', 'all tests pass\ncaf-au-lait\n')],
    ('''
    **Theory.** A table of cases with expected outputs is what a JUnit `@ParameterizedTest` runs; here a loop plays that role and reports every failure. The edge cases (spaces at the ends, punctuation, nothing left) are where the naive version fails.

    **Practice.** `replaceAll("[^a-z0-9]+", "-")` turns each run of unwanted characters into one dash, then `replaceAll("^-+|-+$", "")` trims dashes at both ends.
    ''', '''
    **Teori.** Tabel kasus dengan output yang diharapkan adalah yang dijalankan `@ParameterizedTest` di JUnit; di sini sebuah loop mengambil peran itu dan melaporkan setiap kegagalan. Kasus tepian (spasi di ujung, tanda baca, tidak ada yang tersisa) adalah tempat versi naif gagal.

    **Praktik.** `replaceAll("[^a-z0-9]+", "-")` mengubah setiap rangkaian karakter yang tidak diinginkan menjadi satu tanda strip, lalu `replaceAll("^-+|-+$", "")` memangkas tanda strip di kedua ujung.
    ''')),
  T(('Testable opening hours', 'Jam buka yang bisa diuji'),
    ('''
    Write `static boolean isOpen(DayOfWeek day, LocalTime time)` for a shop open Monday to Friday 08:00–17:00 and Saturday 09:00–13:00, closed Sunday; the closing minute is closed. Input lines are `DAY HH:MM` (for example `MONDAY 08:00`); print `open` or `closed`.
    ''', '''
    Tulis `static boolean isOpen(DayOfWeek day, LocalTime time)` untuk toko yang buka Senin sampai Jumat 08:00–17:00 dan Sabtu 09:00–13:00, tutup hari Minggu; tepat di menit tutup sudah dianggap tutup. Baris input berupa `HARI HH:MM` (misalnya `MONDAY 08:00`); cetak `open` atau `closed`.
    '''),
    '''
    import java.time.DayOfWeek;
    import java.time.LocalTime;
    import java.util.Scanner;

    public class Main {
        static boolean isOpen(DayOfWeek day, LocalTime time) {
            @TODO@
            return false;
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNext()) {
                DayOfWeek day = DayOfWeek.valueOf(in.next());
                LocalTime time = LocalTime.parse(in.next());
                System.out.println(isOpen(day, time) ? "open" : "closed");
            }
        }
    }
    ''',
    '''
    import java.time.DayOfWeek;
    import java.time.LocalTime;
    import java.util.Scanner;

    public class Main {
        static boolean isOpen(DayOfWeek day, LocalTime time) {
            return switch (day) {
                case SUNDAY -> false;
                case SATURDAY -> !time.isBefore(LocalTime.of(9, 0)) && time.isBefore(LocalTime.of(13, 0));
                default -> !time.isBefore(LocalTime.of(8, 0)) && time.isBefore(LocalTime.of(17, 0));
            };
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            while (in.hasNext()) {
                DayOfWeek day = DayOfWeek.valueOf(in.next());
                LocalTime time = LocalTime.parse(in.next());
                System.out.println(isOpen(day, time) ? "open" : "closed");
            }
        }
    }
    ''',
    [('MONDAY 08:00\n', 'open\n'), ('FRIDAY 16:59\nFRIDAY 17:00\nSATURDAY 12:30\nSATURDAY 13:00\n', 'open\nclosed\nopen\nclosed\n'), ('SUNDAY 10:00\nWEDNESDAY 07:59\nSATURDAY 08:30\n', 'closed\nclosed\nclosed\n')],
    ('''
    **Theory.** Taking the day and time as parameters makes `isOpen` a pure function that a test can call with any moment, instead of depending on the real clock.

    **Practice.** A switch over the `DayOfWeek` enum handles each kind of day. `!time.isBefore(open) && time.isBefore(close)` is the half-open range `open <= time < close`.
    ''', '''
    **Teori.** Menerima hari dan waktu sebagai parameter menjadikan `isOpen` fungsi murni yang bisa dipanggil tes dengan momen apa pun, alih-alih bergantung pada jam sungguhan.

    **Praktik.** Switch atas enum `DayOfWeek` menangani setiap jenis hari. `!time.isBefore(buka) && time.isBefore(tutup)` adalah rentang setengah terbuka `buka <= time < tutup`.
    ''')),
])

exam(L, 'idioms', [
  Q(('What should a method return when there is no result?', 'Apa yang sebaiknya dikembalikan method ketika tidak ada hasil?'),
    [('`null`', '`null`'), ('`Optional.empty()` or an empty collection', '`Optional.empty()` atau koleksi kosong'), ('-1', '-1')], 1,
    ('Callers cannot forget a null check that does not exist.', 'Pemanggil tidak bisa lupa memeriksa null yang memang tidak ada.')),
  Q(('Which type should a variable usually be declared as?', 'Sebagai tipe apa sebuah variabel biasanya dideklarasikan?'),
    [('The interface (List, Map)', 'Interface-nya (List, Map)'), ('The concrete class (ArrayList)', 'Class konkretnya (ArrayList)'), ('Object', 'Object')], 0,
    ('The implementation can change in one place.', 'Implementasinya bisa diganti di satu tempat.')),
  Q(('What is the modern way to model plain data?', 'Apa cara modern untuk memodelkan data biasa?'),
    [('A class with getters and setters', 'Class dengan getter dan setter'), ('A record', 'Record'), ('A Map<String, Object>', 'Map<String, Object>')], 1,
    ('Records are concise and immutable.', 'Record ringkas dan tidak bisa diubah.')),
], [
  T(('Optional lookup', 'Pencarian dengan Optional'),
    ('''
    The first line has `id=email` pairs. Write `static Optional<String> email(String id)`. For each further line (an id), print `<id>: <email>` or `<id>: (unknown)`, then on one line the domains of the found emails in lower case, sorted and unique, joined by `, ` (or `-`). Use `Optional.map` and `orElse`, never `null` checks in the caller.
    ''', '''
    Baris pertama berisi pasangan `id=email`. Tulis `static Optional<String> email(String id)`. Untuk setiap baris berikutnya (sebuah id), cetak `<id>: <email>` atau `<id>: (unknown)`, lalu dalam satu baris domain dari email yang ditemukan dalam huruf kecil, terurut dan unik, digabung `, ` (atau `-`). Pakai `Optional.map` dan `orElse`, jangan pernah memeriksa `null` di pemanggil.
    '''),
    '''
    import java.util.*;

    public class Main {
        static final Map<String, String> EMAILS = new HashMap<>();

        static Optional<String> email(String id) {
            @TODO@
            return Optional.empty();
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            for (String pair : in.nextLine().split(" ")) {
                String[] kv = pair.split("=");
                EMAILS.put(kv[0], kv[1]);
            }
            Set<String> domains = new TreeSet<>();
            while (in.hasNext()) {
                String id = in.next();
                System.out.println(id + ": " + email(id).orElse("(unknown)"));
            }
            System.out.println(domains.isEmpty() ? "-" : String.join(", ", domains));
        }
    }
    ''',
    '''
    import java.util.*;

    public class Main {
        static final Map<String, String> EMAILS = new HashMap<>();

        static Optional<String> email(String id) {
            return Optional.ofNullable(EMAILS.get(id));
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            for (String pair : in.nextLine().split(" ")) {
                String[] kv = pair.split("=");
                EMAILS.put(kv[0], kv[1]);
            }
            Set<String> domains = new TreeSet<>();
            while (in.hasNext()) {
                String id = in.next();
                Optional<String> found = email(id);
                System.out.println(id + ": " + found.orElse("(unknown)"));
                found.map(e -> e.substring(e.indexOf('@') + 1).toLowerCase()).ifPresent(domains::add);
            }
            System.out.println(domains.isEmpty() ? "-" : String.join(", ", domains));
        }
    }
    ''',
    [('ana=ana@Example.com budi=b@mail.id\nana\nzaki\nbudi\n', 'ana: ana@Example.com\nzaki: (unknown)\nbudi: b@mail.id\nexample.com, mail.id\n'), ('x=x@a.io\nnope\n', 'nope: (unknown)\n-\n'), ('a=1@z.com b=2@z.com\na\nb\n', 'a: 1@z.com\nb: 2@z.com\nz.com\n')],
    ('''
    **Theory.** `Optional.ofNullable` turns a possibly-null lookup into an explicit "maybe". The caller then uses `orElse` for a default and `map` plus `ifPresent` to act only when there is a value, with no `null` in sight.

    **Practice.** A `TreeSet` collects domains uniquely and in order. Lower-case after extracting the part after `@`.
    ''', '''
    **Teori.** `Optional.ofNullable` mengubah pencarian yang mungkin null menjadi "mungkin ada" yang eksplisit. Pemanggil lalu memakai `orElse` untuk nilai bawaan serta `map` ditambah `ifPresent` untuk bertindak hanya ketika ada nilai, tanpa `null` sama sekali.

    **Praktik.** `TreeSet` mengumpulkan domain secara unik dan berurutan. Ubah ke huruf kecil setelah mengambil bagian sesudah `@`.
    ''')),
  T(('Clean up the code', 'Rapikan kodenya'),
    ('''
    The starter works but uses parallel arrays and index loops. Rewrite `summary` to take a `List<Item>` of records and use streams; keep the same output. Each input line is `name qty price`; print `name×qty` for items with qty ≥ 1 joined by `, ` and ` = <total with , thousands>`, or `nothing to show`.
    ''', '''
    Kode awal sudah bekerja tetapi memakai array paralel dan loop indeks. Tulis ulang `summary` agar menerima `List<Item>` berisi record dan memakai stream; output harus tetap sama. Setiap baris input berisi `nama jumlah harga`; cetak `nama×jumlah` untuk item dengan jumlah ≥ 1 digabung `, ` dan ` = <total dengan pemisah ribuan ,>`, atau `nothing to show`.
    '''),
    '''
    import java.util.*;

    public class Main {
        record Item(String name, int qty, int price) {}

        static String summary(List<Item> items) {
            @TODO@
            String[] names = new String[items.size()];
            int[] qtys = new int[items.size()];
            int[] prices = new int[items.size()];
            for (int i = 0; i < items.size(); i++) {
                names[i] = items.get(i).name();
                qtys[i] = items.get(i).qty();
                prices[i] = items.get(i).price();
            }
            String out = "";
            int total = 0;
            for (int i = 0; i < names.length; i++) {
                if (qtys[i] >= 1) {
                    if (!out.isEmpty()) out = out + ", ";
                    out = out + names[i] + "×" + qtys[i];
                    total = total + qtys[i] * prices[i];
                }
            }
            if (out.isEmpty()) return "nothing to show";
            return out + " = " + String.format("%,d", total);
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Item> items = new ArrayList<>();
            while (in.hasNext()) items.add(new Item(in.next(), in.nextInt(), in.nextInt()));
            System.out.println(summary(items));
        }
    }
    ''',
    '''
    import java.util.*;
    import java.util.stream.Collectors;

    public class Main {
        record Item(String name, int qty, int price) {}

        static String summary(List<Item> items) {
            List<Item> kept = items.stream().filter(i -> i.qty() >= 1).toList();
            if (kept.isEmpty()) return "nothing to show";
            String names = kept.stream().map(i -> i.name() + "×" + i.qty()).collect(Collectors.joining(", "));
            int total = kept.stream().mapToInt(i -> i.qty() * i.price()).sum();
            return "%s = %,d".formatted(names, total);
        }

        public static void main(String[] args) {
            Scanner in = new Scanner(System.in);
            List<Item> items = new ArrayList<>();
            while (in.hasNext()) items.add(new Item(in.next(), in.nextInt(), in.nextInt()));
            System.out.println(summary(items));
        }
    }
    ''',
    [('tea 2 5000\ncake 0 18000\nrice 1 12000\n', 'tea×2, rice×1 = 22,000\n'), ('cake 0 1\n', 'nothing to show\n'), ('salt 3 1500\n', 'salt×3 = 4,500\n')],
    ('''
    **Theory.** Parallel arrays split one concept across three variables that can drift apart; a record keeps each item together. Streams state the steps (keep, describe, total) instead of managing indexes and string concatenation by hand.

    **Practice.** Filter once, then build the text with `Collectors.joining(", ")` and the total with `mapToInt(...).sum()`. Return early for the empty case.
    ''', '''
    **Teori.** Array paralel memecah satu konsep menjadi tiga variabel yang bisa tidak selaras; record menjaga setiap item tetap bersama. Stream menyatakan langkah-langkahnya (simpan, deskripsikan, jumlahkan) alih-alih mengurus indeks dan penggabungan string dengan tangan.

    **Praktik.** Saring sekali, lalu bangun teksnya dengan `Collectors.joining(", ")` dan totalnya dengan `mapToInt(...).sum()`. Kembali lebih awal untuk kasus kosong.
    ''')),
])
