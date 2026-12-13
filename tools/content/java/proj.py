import sys; sys.path.insert(0, 'tools/content')
from pgen import project
project('java', 'Java', 'java',
  [('**`Task`** holds one task: final fields for what never changes, a mutable `done` flag, and methods `line()` and `json()` that show it.',
    '**`Task`** menyimpan satu tugas: field final untuk yang tidak pernah berubah, flag `done` yang bisa diubah, serta method `line()` dan `json()` yang menampilkannya.'),
   ('**`TaskList`** owns the tasks in a `LinkedHashMap` keyed by id: adding, finding, removing, sorting and counting. It never prints; it returns values or throws the checked `TaskException`.',
    '**`TaskList`** memiliki tugas-tugas dalam `LinkedHashMap` dengan kunci id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ia mengembalikan nilai atau melempar `TaskException` yang checked.'),
   ('**`run()`** turns one command into the lines to print with a `switch`. It is the only place that knows the command names.',
    '**`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak dengan sebuah `switch`. Hanya di sinilah nama-nama perintah dikenal.'),
   ('**`main()`** reads standard input with a `BufferedReader`, prints each command after `>` and its result, and turns a `TaskException` into an `error:` line.',
    '**`main()`** membaca standard input dengan `BufferedReader`, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskException` menjadi baris `error:`.')],
  [('`System.out.println`, the Javadoc comment', '`System.out.println`, komentar Javadoc'),
   ('`static final` maps `PRIORITIES` and `MARKS`, `final` fields', 'map `static final` `PRIORITIES` dan `MARKS`, field `final`'),
   ('`Math.round(100.0 * done / total)`, `&&`, `\\|\\|`, the ternary in `line()`', '`Math.round(100.0 * done / total)`, `&&`, `\\|\\|`, ternary di `line()`'),
   ('`String.format("%3d …")`, `strip`, `split("\\\\s+")`, `String.join`', '`String.format("%3d …")`, `strip`, `split("\\\\s+")`, `String.join`'),
   ('`BufferedReader.readLine()` until `null`', '`BufferedReader.readLine()` sampai `null`'),
   ('the arrow `switch` in `run()`, `if`/`else if` in `add`', '`switch` panah di `run()`, `if`/`else if` di `add`'),
   ('enhanced `for` over words and tasks, the `while` loop in `main()`', 'enhanced `for` atas kata dan tugas, loop `while` di `main()`'),
   ('static methods `run`, `lines`, `quote`', 'method static `run`, `lines`, `quote`'),
   ('`List<String>` for title words, `List.copyOf`, `subList`', '`List<String>` untuk kata judul, `List.copyOf`, `subList`'),
   ('`LinkedHashMap` keyed by id, a `TreeMap` of tag counts with `merge`', '`LinkedHashMap` dengan kunci id, `TreeMap` hitungan tag dengan `merge`'),
   ('the nested classes `Task` and `TaskList` with private fields', 'class bersarang `Task` dan `TaskList` dengan field privat'),
   ('`Comparator.comparing(...).thenComparing(...)` built from lambdas', '`Comparator.comparing(...).thenComparing(...)` yang dibangun dari lambda'),
   ('the checked `TaskException`, `throws`, `try`/`catch`', '`TaskException` yang checked, `throws`, `try`/`catch`'),
   ('imports from `java.io`, `java.util` and `java.util.stream`', 'import dari `java.io`, `java.util`, dan `java.util.stream`'),
   ('hand-written JSON with escaping in `json()` and `quote()`', 'JSON yang ditulis tangan dengan escaping di `json()` dan `quote()`'),
   ('streams with `filter`, `map` and `Collectors.joining`', 'stream dengan `filter`, `map`, dan `Collectors.joining`'),
   ('`List.copyOf(tags)` keeps each task’s tags its own', '`List.copyOf(tags)` menjaga tag setiap tugas tetap miliknya sendiri'),
   ('one thread: each command finishes before the next', 'satu thread: setiap perintah selesai sebelum berikutnya'),
   ('`TaskList` never prints, so it is easy to test', '`TaskList` tidak pernah mencetak, sehingga mudah diuji'),
   ('text blocks for `HELP`, `switch` expressions, `var`-free clear types', 'text block untuk `HELP`, switch expression, tipe yang jelas')],
  [dict(title=('A closer look: parsing a command', 'Lebih dekat: mengurai perintah'),
        intro=('`add` has to separate the title from tags and the priority. Each word is checked in turn; anything that is not a tag or a known priority is part of the title. A small record carries the three results.',
               '`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran; apa pun yang bukan tag atau prioritas yang dikenal menjadi bagian judul. Sebuah record kecil membawa ketiga hasilnya.'),
        code=('''
        import java.util.*;

        public class Main {
            static final Map<String, Integer> PRIORITIES = Map.of("high", 0, "normal", 1, "low", 2);

            record Parsed(String title, List<String> tags, String priority) {}

            static Parsed splitAdd(List<String> words) {
                List<String> title = new ArrayList<>(), tags = new ArrayList<>();
                String priority = "normal";
                for (String w : words) {
                    String rest = w.substring(1);
                    if (w.startsWith("#") && !rest.isEmpty()) tags.add(rest.toLowerCase());
                    else if (w.startsWith("!") && PRIORITIES.containsKey(rest)) priority = rest;
                    else title.add(w);
                }
                return new Parsed(String.join(" ", title), tags, priority);
            }

            public static void main(String[] args) {
                System.out.println(splitAdd(List.of("Buy rice #Home !high".split(" "))));
                System.out.println(splitAdd(List.of("Pay 100! bill #".split(" "))));
            }
        }
        ''', '''
        import java.util.*;

        public class Main {
            static final Map<String, Integer> PRIORITAS = Map.of("high", 0, "normal", 1, "low", 2);

            record Hasil(String judul, List<String> tag, String prioritas) {}

            static Hasil pisahAdd(List<String> kataKata) {
                List<String> judul = new ArrayList<>(), tag = new ArrayList<>();
                String prioritas = "normal";
                for (String k : kataKata) {
                    String sisa = k.substring(1);
                    if (k.startsWith("#") && !sisa.isEmpty()) tag.add(sisa.toLowerCase());
                    else if (k.startsWith("!") && PRIORITAS.containsKey(sisa)) prioritas = sisa;
                    else judul.add(k);
                }
                return new Hasil(String.join(" ", judul), tag, prioritas);
            }

            public static void main(String[] args) {
                System.out.println(pisahAdd(List.of("Beli beras #Rumah !high".split(" "))));
                System.out.println(pisahAdd(List.of("Bayar 100! tagihan #".split(" "))));
            }
        }
        '''),
        after=('The second line shows the edge cases: `100!` is not a priority and a lone `#` is not a tag, so both stay in the title. The record prints itself readably with no extra code.',
               'Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Record mencetak dirinya dengan rapi tanpa kode tambahan.')),
   dict(title=('A closer look: the sort order', 'Lebih dekat: urutan tampilan'),
        intro=('`list` shows unfinished tasks first, then high before normal before low, then oldest first. `Comparator.comparing` builds the first key, and each `thenComparing` only decides when the earlier keys tie. `Boolean` sorts `false` before `true`.',
               '`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `Comparator.comparing` membangun kunci pertama, dan setiap `thenComparing` hanya memutuskan ketika kunci sebelumnya seri. `Boolean` mengurutkan `false` sebelum `true`.'),
        code=('''
        import java.util.*;

        public class Main {
            record T(int id, boolean done, int priority) {}

            public static void main(String[] args) {
                List<T> tasks = new ArrayList<>(List.of(new T(1, true, 0), new T(2, false, 1), new T(4, false, 2), new T(5, false, 0)));
                tasks.sort(Comparator.comparing(T::done).thenComparingInt(T::priority).thenComparingInt(T::id));
                System.out.println(tasks.stream().map(T::id).toList());
            }
        }
        ''', '''
        import java.util.*;

        public class Main {
            record T(int id, boolean selesai, int prioritas) {}

            public static void main(String[] args) {
                List<T> tugas = new ArrayList<>(List.of(new T(1, true, 0), new T(2, false, 1), new T(4, false, 2), new T(5, false, 0)));
                tugas.sort(Comparator.comparing(T::selesai).thenComparingInt(T::prioritas).thenComparingInt(T::id));
                System.out.println(tugas.stream().map(T::id).toList());
            }
        }
        '''))],
  [('Add a `rename <id> <new title>` command. `title` is final, so either make it mutable or replace the task with a new one; decide which you prefer and why.',
    'Tambahkan perintah `rename <id> <judul baru>`. `title` bersifat final, jadi jadikan bisa diubah atau ganti tugas itu dengan yang baru; putuskan mana yang kamu sukai dan mengapa.'),
   ('Add a `due:2026-08-17` word parsed with `LocalDate.parse`, and show overdue tasks first.',
    'Tambahkan kata `due:2026-08-17` yang diurai dengan `LocalDate.parse`, lalu tampilkan tugas yang lewat tenggat lebih dulu.'),
   ('With a JDK, save the tasks to `tasks.json` using Jackson after each change and load them at start; treat a missing file as an empty list (lesson 15).',
    'Dengan JDK, simpan tugas ke `tasks.json` memakai Jackson setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).'),
   ('Move `Task` and `TaskList` into their own files in a package and write JUnit 5 tests for adding, finishing and removing a missing id (lessons 14 and 19).',
    'Pindahkan `Task` dan `TaskList` ke file masing-masing di sebuah package lalu tulis tes JUnit 5 untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).')])
