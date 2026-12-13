import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'java'

lesson(L, 'memory', ('Memory, references and mutability', 'Memori, referensi, dan mutabilitas'),
  ('Stack and heap, primitives versus references, aliasing, defensive copies, immutable objects and collections, and how the garbage collector frees memory.',
   'Stack dan heap, primitif versus referensi, aliasing, salinan defensif, objek dan koleksi yang tidak bisa diubah, dan cara garbage collector membebaskan memori.'),
  25, [
  M('''
  ## Primitives and references

  Local primitive variables (`int`, `double`, …) hold their value directly. Every object lives on the **heap**, and a variable of an object type holds a **reference** to it. Assigning or passing a reference copies the reference, so two variables can point at the same object (**aliasing**): a change through one is visible through the other.
  ''', '''
  ## Primitif dan referensi

  Variabel lokal primitif (`int`, `double`, …) menyimpan nilainya secara langsung. Setiap objek berada di **heap**, dan variabel bertipe objek menyimpan **referensi** ke sana. Memberikan atau mengoper referensi menyalin referensinya, sehingga dua variabel bisa menunjuk objek yang sama (**aliasing**): perubahan lewat yang satu terlihat lewat yang lain.
  '''),
  D('names-objects'),
  R('''
  import java.util.ArrayList;
  import java.util.List;

  public class Main {
      public static void main(String[] args) {
          int a = 5;
          int b = a;
          b++;
          System.out.println(a + " " + b);

          List<String> cart = new ArrayList<>(List.of("tea"));
          List<String> same = cart;
          same.add("cake");
          System.out.println(cart + " " + (cart == same));

          List<String> other = new ArrayList<>(cart);
          other.add("rice");
          System.out.println(cart + " " + other + " " + (cart == other) + " " + cart.equals(List.of("tea", "cake")));
      }
  }
  '''),
  M('''
  `new ArrayList<>(cart)` makes a **shallow copy**: a new list holding the same element references. That is enough for strings, which are immutable, but a list of mutable objects would still share those objects.

  ## Defensive copies

  A class that stores a list it was given, or returns its internal list, lets outside code change its state behind its back. Copy on the way in and hand out unmodifiable views on the way out.
  ''', '''
  `new ArrayList<>(cart)` membuat **salinan dangkal**: list baru yang memuat referensi elemen yang sama. Itu cukup untuk string, yang tidak bisa diubah, tetapi list berisi objek yang bisa diubah tetap berbagi objek-objek itu.

  ## Salinan defensif

  Class yang menyimpan list yang diberikan kepadanya, atau mengembalikan list internalnya, membiarkan kode luar mengubah keadaannya diam-diam. Salin saat data masuk dan berikan tampilan yang tidak bisa diubah saat data keluar.
  '''),
  D('shallow-copy'),
  R('''
  import java.util.*;

  public class Main {
      static class Team {
          private final List<String> members;
          Team(List<String> members) { this.members = new ArrayList<>(members); } // copy in
          List<String> members() { return Collections.unmodifiableList(members); }  // read-only view out
          void add(String name) { members.add(name); }
      }

      static class LeakyTeam {
          final List<String> members;
          LeakyTeam(List<String> members) { this.members = members; }
      }

      public static void main(String[] args) {
          List<String> names = new ArrayList<>(List.of("Ana", "Budi"));
          Team safe = new Team(names);
          LeakyTeam leaky = new LeakyTeam(names);
          names.add("Mallory");
          System.out.println(safe.members() + " " + leaky.members);
          try {
              safe.members().add("Eve");
          } catch (UnsupportedOperationException e) {
              System.out.println("cannot change the team from outside");
          }
      }
  }
  '''),
  M('''
  ## Immutable objects

  An object whose fields are all `final` and never expose mutable internals is **immutable**: it can be shared freely, used as a map key, and passed between threads without locks. `String`, `Integer`, `LocalDate`, `BigDecimal` and every record with immutable fields are immutable. To "change" one, methods return a new object.
  ''', '''
  ## Objek yang tidak bisa diubah

  Objek yang semua field-nya `final` dan tidak pernah membuka bagian dalam yang bisa diubah bersifat **immutable**: ia bisa dipakai bersama dengan bebas, dipakai sebagai kunci map, dan dioper antar-thread tanpa lock. `String`, `Integer`, `LocalDate`, `BigDecimal`, dan setiap record dengan field yang tidak bisa diubah adalah immutable. Untuk "mengubahnya", method mengembalikan objek baru.
  '''),
  R('''
  import java.time.LocalDate;
  import java.util.List;

  public class Main {
      record Todo(int id, String title, boolean done) {
          Todo finish() { return new Todo(id, title, true); }
          Todo rename(String newTitle) { return new Todo(id, newTitle, done); }
      }

      public static void main(String[] args) {
          Todo t = new Todo(1, "Buy rice", false);
          Todo finished = t.finish();
          System.out.println(t + "\\n" + finished);

          LocalDate day = LocalDate.of(2026, 8, 17);
          day.plusDays(1); // the result is thrown away
          System.out.println(day + " " + day.plusDays(1));

          List<Todo> todos = List.of(t, new Todo(2, "Call grandma", false));
          List<Todo> updated = todos.stream().map(x -> x.id() == 2 ? x.finish() : x).toList();
          System.out.println(updated.get(1).done() + " " + todos.get(1).done() + " " + (updated.get(0) == todos.get(0)));
      }
  }
  '''),
  M('''
  `day.plusDays(1)` on its own line does nothing useful: immutable methods return the new value, and ignoring it is a common bug that tools such as IntelliJ flag.

  ## Garbage collection

  Java frees memory automatically. The **garbage collector** finds objects that no live reference can reach and reclaims their space. Memory "leaks" in Java are references kept by accident: an ever-growing static list or cache, listeners never removed, a long-lived map keyed by objects that should have died. `WeakHashMap` holds keys without keeping them alive. Primitives in arrays (`int[]`) use far less memory than boxed `Integer` lists.
  ''', '''
  `day.plusDays(1)` di barisnya sendiri tidak berguna: method immutable mengembalikan nilai baru, dan mengabaikannya adalah bug umum yang ditandai alat seperti IntelliJ.

  ## Garbage collection

  Java membebaskan memori secara otomatis. **Garbage collector** menemukan objek yang tidak bisa lagi dijangkau referensi hidup mana pun lalu mengambil kembali ruangnya. "Kebocoran" memori di Java adalah referensi yang tersimpan tanpa sengaja: list atau cache static yang terus membesar, listener yang tidak pernah dihapus, map berumur panjang dengan kunci objek yang seharusnya sudah mati. `WeakHashMap` menyimpan kunci tanpa membuatnya tetap hidup. Primitif dalam array (`int[]`) memakai memori jauh lebih sedikit daripada list `Integer` yang di-box.
  '''),
], [
  Q(('After `List<String> b = a; b.add("x");`, what is in `a`?', 'Setelah `List<String> b = a; b.add("x");`, apa isi `a`?'),
    [('Unchanged', 'Tidak berubah'), ('It contains "x": both names refer to one list', 'Berisi "x": kedua nama merujuk satu list'), ('A copy', 'Sebuah salinan')], 1,
    ('Assignment copies the reference.', 'Penugasan menyalin referensinya.')),
  Q(('What does `new ArrayList<>(list)` copy?', 'Apa yang disalin `new ArrayList<>(list)`?'),
    [('The list and every element deeply', 'List dan setiap elemennya sampai ke dalam'), ('The list structure; elements are shared', 'Struktur list-nya; elemennya dipakai bersama'), ('Nothing', 'Tidak ada')], 1,
    ('It is a shallow copy.', 'Itu salinan dangkal.')),
  Q(('Why is `date.plusDays(1);` alone a bug?', 'Mengapa `date.plusDays(1);` saja adalah bug?'),
    [('plusDays is deprecated', 'plusDays sudah usang'), ('LocalDate is immutable; the new date is discarded', 'LocalDate immutable; tanggal barunya dibuang'), ('It throws', 'Melempar error')], 1,
    ('Assign the result: `date = date.plusDays(1)`.', 'Berikan hasilnya: `date = date.plusDays(1)`.')),
  Q(('What causes most memory leaks in Java?', 'Apa penyebab sebagian besar kebocoran memori di Java?'),
    [('Forgetting free()', 'Lupa free()'), ('References kept by accident, such as a growing cache', 'Referensi yang tersimpan tanpa sengaja, seperti cache yang terus membesar'), ('Using records', 'Memakai record')], 1,
    ('Reachable objects are never collected.', 'Objek yang terjangkau tidak pernah dikumpulkan.')),
])

lesson(L, 'concurrency', ('Concurrency', 'Konkurensi'),
  ('Threads and the problems of shared state, race conditions, synchronized and atomic variables, executors and futures, CompletableFuture, and virtual threads.',
   'Thread dan masalah state bersama, race condition, synchronized dan variabel atomik, executor dan future, CompletableFuture, dan virtual thread.'),
  30, [
  M('''
  ## Threads

  A JVM program can run many **threads** at once, truly in parallel on several CPU cores, all sharing the same heap. That makes Java strong for servers and heavy computation, and it is also where the hardest bugs come from: two threads changing the same object at the same time.

  This page runs Java in the browser through TeaVM, which has **one thread**: `Thread`, executors and `CompletableFuture` cannot run here. The examples marked as code to read work on any JDK; the runnable ones show the ideas that do not need a second thread.
  ''', '''
  ## Thread

  Program JVM bisa menjalankan banyak **thread** sekaligus, benar-benar paralel di beberapa inti CPU, semuanya berbagi heap yang sama. Itu membuat Java kuat untuk server dan komputasi berat, dan dari situ pula bug tersulit berasal: dua thread mengubah objek yang sama pada waktu yang sama.

  Halaman ini menjalankan Java di browser lewat TeaVM, yang hanya punya **satu thread**: `Thread`, executor, dan `CompletableFuture` tidak bisa berjalan di sini. Contoh yang ditandai sebagai kode untuk dibaca bekerja di JDK mana pun; contoh yang bisa dijalankan menunjukkan gagasan yang tidak butuh thread kedua.
  '''),
  S('''
  public class Main {
      public static void main(String[] args) throws InterruptedException {
          Thread worker = new Thread(() -> System.out.println("hello from " + Thread.currentThread().getName()));
          worker.start();   // runs concurrently with main
          worker.join();    // wait for it to finish
          Thread.ofVirtual().start(() -> System.out.println("a virtual thread")).join();
      }
  }
  '''),
  M('''
  ## Race conditions

  `count++` looks like one step but is three: read, add, write. If two threads interleave those steps, one update is lost. The program below replays such an interleaving step by step, so you can see it without real threads.
  ''', '''
  ## Race condition

  `count++` terlihat seperti satu langkah padahal tiga: baca, tambah, tulis. Jika dua thread menyelang langkah-langkah itu, satu pembaruan hilang. Program di bawah memutar ulang penyelangan seperti itu langkah demi langkah, sehingga kamu bisa melihatnya tanpa thread sungguhan.
  '''),
  R('''
  public class Main {
      static int count = 0;

      public static void main(String[] args) {
          // thread A and thread B both run "count++"
          int a = count;     // A reads 0
          int b = count;     // B reads 0 (before A wrote)
          a = a + 1;         // A computes 1
          b = b + 1;         // B computes 1
          count = a;         // A writes 1
          count = b;         // B writes 1: A's update is lost
          System.out.println("two increments, count = " + count);
      }
  }
  '''),
  M('''
  ## synchronized and atomics

  `synchronized` methods or blocks let only one thread at a time hold an object's **lock**, so read, add and write happen together. `AtomicInteger` and friends in `java.util.concurrent.atomic` do the same for single variables without a lock. Immutable objects need no protection at all.
  ''', '''
  ## synchronized dan atomic

  Method atau blok `synchronized` hanya mengizinkan satu thread pada satu waktu memegang **lock** sebuah objek, sehingga baca, tambah, dan tulis terjadi bersamaan. `AtomicInteger` dan kawan-kawannya di `java.util.concurrent.atomic` melakukan hal yang sama untuk satu variabel tanpa lock. Objek immutable sama sekali tidak butuh perlindungan.
  '''),
  R('''
  import java.util.concurrent.atomic.AtomicInteger;

  public class Main {
      static class Counter {
          private int value;
          synchronized void increment() { value++; }
          synchronized int get() { return value; }
      }

      public static void main(String[] args) {
          Counter c = new Counter();
          AtomicInteger hits = new AtomicInteger();
          for (int i = 0; i < 1000; i++) {
              c.increment();
              hits.incrementAndGet();
          }
          System.out.println(c.get() + " " + hits.get() + " " + hits.addAndGet(5) + " " + hits.compareAndSet(1005, 0) + " " + hits.get());
      }
  }
  '''),
  M('''
  The code runs on one thread here, but with many threads calling `increment` it would still count correctly, which is the point of these tools.

  ## Executors and futures

  Creating threads by hand is rarely right. An **ExecutorService** keeps a pool of threads and runs tasks you submit; each `submit` returns a `Future` whose `get()` waits for the result. **CompletableFuture** chains asynchronous steps (`thenApply`, `thenCombine`) and **virtual threads** (Java 21) make it cheap to give every task its own thread.
  ''', '''
  ## Executor dan future

  Membuat thread dengan tangan jarang tepat. **ExecutorService** menyimpan kumpulan thread dan menjalankan tugas yang kamu kirimkan; setiap `submit` mengembalikan `Future` yang `get()`-nya menunggu hasilnya. **CompletableFuture** merangkai langkah asinkron (`thenApply`, `thenCombine`) dan **virtual thread** (Java 21) membuat setiap tugas murah untuk diberi thread sendiri.
  '''),
  S('''
  import java.util.List;
  import java.util.concurrent.*;

  public class Main {
      static String fetch(String name, long ms) throws InterruptedException {
          Thread.sleep(ms);
          return name + " done";
      }

      public static void main(String[] args) throws Exception {
          try (ExecutorService pool = Executors.newVirtualThreadPerTaskExecutor()) {
              List<Future<String>> futures = List.of(
                  pool.submit(() -> fetch("a", 200)),
                  pool.submit(() -> fetch("b", 100)));
              for (Future<String> f : futures) System.out.println(f.get()); // about 200 ms in total
          }

          CompletableFuture<Integer> price = CompletableFuture.supplyAsync(() -> 12_500);
          CompletableFuture<Integer> qty = CompletableFuture.supplyAsync(() -> 3);
          System.out.println(price.thenCombine(qty, (p, q) -> p * q).orTimeout(1, TimeUnit.SECONDS).join());
      }
  }
  '''),
  M('''
  ## Thread-safe collections

  `ConcurrentHashMap`, `CopyOnWriteArrayList` and the `BlockingQueue` implementations can be used from several threads at once. A `BlockingQueue` is the classic way to hand work from producers to consumers. The single-threaded model of a work queue below shows the shape of that pattern: producers put jobs in, a fixed number of workers take them out in order.
  ''', '''
  ## Koleksi yang thread-safe

  `ConcurrentHashMap`, `CopyOnWriteArrayList`, dan implementasi `BlockingQueue` bisa dipakai dari beberapa thread sekaligus. `BlockingQueue` adalah cara klasik menyerahkan pekerjaan dari producer ke consumer. Model antrean kerja satu thread di bawah menunjukkan bentuk pola itu: producer memasukkan pekerjaan, sejumlah worker tetap mengambilnya secara berurutan.
  '''),
  R('''
  import java.util.*;

  public class Main {
      record Job(String name, int ms) {}

      public static void main(String[] args) {
          Deque<Job> queue = new ArrayDeque<>(List.of(new Job("a", 100), new Job("b", 40), new Job("c", 40), new Job("d", 10)));
          int workers = 2;
          int[] freeAt = new int[workers];
          while (!queue.isEmpty()) {
              Job job = queue.poll();
              int w = freeAt[0] <= freeAt[1] ? 0 : 1; // the worker that is free first
              int start = freeAt[w];
              freeAt[w] = start + job.ms();
              System.out.printf("worker %d runs %s from %d to %d ms%n", w + 1, job.name(), start, freeAt[w]);
          }
          System.out.println("all done at " + Math.max(freeAt[0], freeAt[1]) + " ms");
      }
  }
  '''),
], [
  Q(('Why can `count++` lose updates with several threads?', 'Mengapa `count++` bisa kehilangan pembaruan dengan beberapa thread?'),
    [('It is not atomic: read, add and write can interleave', 'Ia tidak atomik: baca, tambah, dan tulis bisa saling menyela'), ('Integers overflow', 'Integer meluap'), ('Threads cannot read fields', 'Thread tidak bisa membaca field')], 0,
    ('Use synchronized or AtomicInteger.', 'Pakai synchronized atau AtomicInteger.')),
  Q(('What does `synchronized` guarantee?', 'Apa yang dijamin `synchronized`?'),
    [('Faster code', 'Kode lebih cepat'), ('Only one thread at a time runs the guarded code for that lock', 'Hanya satu thread pada satu waktu menjalankan kode yang dijaga untuk lock itu'), ('No exceptions', 'Tidak ada exception')], 1,
    ('It also makes changes visible to other threads.', 'Ia juga membuat perubahan terlihat oleh thread lain.')),
  Q(('What does `future.get()` do?', 'Apa yang dilakukan `future.get()`?'),
    [('Starts the task', 'Memulai tugasnya'), ('Waits for the task’s result', 'Menunggu hasil tugasnya'), ('Cancels it', 'Membatalkannya')], 1,
    ('Submit first, get later, so tasks overlap.', 'Submit dulu, get belakangan, agar tugasnya tumpang tindih.')),
  Q(('Which objects need no locking when shared?', 'Objek mana yang tidak butuh lock ketika dipakai bersama?'),
    [('Immutable ones', 'Yang immutable'), ('ArrayLists', 'ArrayList'), ('Any object', 'Objek apa pun')], 0,
    ('Nothing can change, so nothing can race.', 'Tidak ada yang bisa berubah, jadi tidak ada yang bisa berebut.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('Unit tests with JUnit 5, assertions and parameterized tests, test structure, designing code for testing, assert statements, and debugging with stack traces and breakpoints.',
   'Unit test dengan JUnit 5, assertion dan parameterized test, struktur tes, merancang kode agar mudah diuji, pernyataan assert, serta debugging dengan stack trace dan breakpoint.'),
  25, [
  M('''
  ## JUnit

  **JUnit 5** is the standard test framework. Tests are methods annotated `@Test` in classes under `src/test/java`; assertions such as `assertEquals(expected, actual)` and `assertThrows` check results. `./gradlew test` or `mvn test` runs them all and reports failures with the expected and actual values.
  ''', '''
  ## JUnit

  **JUnit 5** adalah framework tes standar. Tes adalah method yang diberi anotasi `@Test` di class di bawah `src/test/java`; assertion seperti `assertEquals(diharapkan, sebenarnya)` dan `assertThrows` memeriksa hasilnya. `./gradlew test` atau `mvn test` menjalankan semuanya dan melaporkan kegagalan beserta nilai yang diharapkan dan yang sebenarnya.
  '''),
  S('''
  import static org.junit.jupiter.api.Assertions.*;

  import org.junit.jupiter.api.Test;
  import org.junit.jupiter.params.ParameterizedTest;
  import org.junit.jupiter.params.provider.CsvSource;

  class SlugTest {
      @Test
      void joinsWordsWithDashes() {
          assertEquals("hello-world", Slug.make("Hello World"));
      }

      @ParameterizedTest
      @CsvSource({
          "'Java 21: what''s new?', java-21-what-s-new",
          "'  a  b  ', a-b",
          "'!!!', ''",
      })
      void cleansText(String input, String expected) {
          assertEquals(expected, Slug.make(input));
      }

      @Test
      void rejectsNull() {
          assertThrows(NullPointerException.class, () -> Slug.make(null));
      }
  }
  '''),
  M('''
  A **parameterized test** runs one method for every row of data, the Java form of a table of cases. Tests are named for the behaviour they check, so a failure report reads like a broken requirement.

  JUnit cannot run on this page, so here is the same idea as a plain program: a tiny checker that runs named cases and reports every failure.
  ''', '''
  **Parameterized test** menjalankan satu method untuk setiap baris data, bentuk Java dari tabel kasus. Tes dinamai sesuai perilaku yang diperiksanya, sehingga laporan kegagalan terbaca seperti persyaratan yang dilanggar.

  JUnit tidak bisa berjalan di halaman ini, jadi berikut ide yang sama sebagai program biasa: pemeriksa kecil yang menjalankan kasus bernama dan melaporkan setiap kegagalan.
  '''),
  R('''
  public class Main {
      static String slug(String title) {
          return title.toLowerCase().replaceAll("[^a-z0-9]+", "-");
      }

      static int failures = 0;

      static void check(String name, String expected, String actual) {
          if (!expected.equals(actual)) {
              failures++;
              System.out.printf("FAIL %s: expected \\"%s\\" but was \\"%s\\"%n", name, expected, actual);
          }
      }

      public static void main(String[] args) {
          check("simple", "hello-world", slug("Hello World"));
          check("punctuation", "java-21-what-s-new", slug("Java 21: what's new?"));
          check("only symbols", "", slug("!!!"));
          System.out.println(failures == 0 ? "all tests pass" : failures + " failed");
      }
  }
  '''),
  M('''
  Two cases fail: this version leaves dashes at the ends. Adding `.replaceAll("^-+|-+$", "")` fixes both, and the tests prove it.

  ## Design for testing

  Code is easy to test when its inputs are explicit. Pass in what varies (a `Clock` or `LocalTime` instead of calling `LocalTime.now()`, a `Reader` instead of a file name, an interface instead of a concrete database) and tests can supply fixed values or simple fakes. Libraries such as **Mockito** create fakes for interfaces when writing them by hand gets long.
  ''', '''
  Dua kasus gagal: versi ini meninggalkan tanda strip di ujung. Menambahkan `.replaceAll("^-+|-+$", "")` memperbaiki keduanya, dan tesnya membuktikan hal itu.

  ## Merancang agar mudah diuji

  Kode mudah diuji ketika inputnya eksplisit. Oper apa yang berubah-ubah (`Clock` atau `LocalTime` alih-alih memanggil `LocalTime.now()`, `Reader` alih-alih nama file, interface alih-alih database konkret) sehingga tes bisa memberikan nilai tetap atau tiruan sederhana. Pustaka seperti **Mockito** membuat tiruan untuk interface ketika menulisnya dengan tangan menjadi panjang.
  '''),
  R('''
  import java.time.LocalTime;

  public class Main {
      static String greeting(LocalTime now) {
          int h = now.getHour();
          if (h >= 5 && h < 12) return "Good morning";
          if (h >= 12 && h < 18) return "Good afternoon";
          return "Good evening";
      }

      public static void main(String[] args) {
          for (String t : new String[] {"07:30", "12:00", "23:15"}) {
              System.out.println(t + " " + greeting(LocalTime.parse(t)));
          }
      }
  }
  '''),
  M('''
  ## assert and debugging

  The `assert condition : message;` statement checks an assumption, but only when the JVM runs with `-ea`; it is for catching programming mistakes during development, not for validating input. For debugging:

  - read the **stack trace** from the top: the first `at` line in your own code is usually where to look;
  - use your IDE's **debugger**: breakpoints, stepping, watching variables;
  - log with `System.err.println` or a logging library (`java.util.logging`, SLF4J) rather than leaving `println` calls around.
  ''', '''
  ## assert dan debugging

  Pernyataan `assert kondisi : pesan;` memeriksa sebuah asumsi, tetapi hanya ketika JVM berjalan dengan `-ea`; ia untuk menangkap kesalahan pemrograman selama pengembangan, bukan untuk memvalidasi input. Untuk debugging:

  - baca **stack trace** dari atas: baris `at` pertama di kodemu sendiri biasanya tempat yang perlu dilihat;
  - pakai **debugger** di IDE-mu: breakpoint, melangkah baris demi baris, memantau variabel;
  - catat log dengan `System.err.println` atau pustaka logging (`java.util.logging`, SLF4J) daripada membiarkan pemanggilan `println` berserakan.
  '''),
], [
  Q(('Which annotation marks a JUnit 5 test method?', 'Anotasi mana yang menandai method tes JUnit 5?'),
    [('`@Check`', '`@Check`'), ('`@Test`', '`@Test`'), ('`@Run`', '`@Run`')], 1,
    ('`@ParameterizedTest` runs one test per data row.', '`@ParameterizedTest` menjalankan satu tes per baris data.')),
  Q(('What does `assertThrows(X.class, () -> code)` check?', 'Apa yang diperiksa `assertThrows(X.class, () -> code)`?'),
    [('That the code throws an X', 'Bahwa kodenya melempar X'), ('That it does not throw', 'Bahwa ia tidak melempar'), ('That X is a class', 'Bahwa X adalah class')], 0,
    ('Tests of failure are as important as tests of success.', 'Tes kegagalan sama pentingnya dengan tes keberhasilan.')),
  Q(('When are `assert` statements checked?', 'Kapan pernyataan `assert` diperiksa?'),
    [('Always', 'Selalu'), ('Only when the JVM runs with -ea', 'Hanya ketika JVM berjalan dengan -ea'), ('Only in tests', 'Hanya di tes')], 1,
    ('Do not use them to validate input.', 'Jangan dipakai untuk memvalidasi input.')),
  Q(('Why pass a `LocalTime` into `greeting` instead of calling `now()` inside?', 'Mengapa mengoper `LocalTime` ke `greeting` alih-alih memanggil `now()` di dalamnya?'),
    [('It is faster', 'Lebih cepat'), ('Tests can use fixed times', 'Tes bisa memakai waktu tetap'), ('now() is deprecated', 'now() sudah usang')], 1,
    ('Explicit inputs make code testable.', 'Input yang eksplisit membuat kode mudah diuji.')),
])

lesson(L, 'idioms', ('Idioms and good style', 'Idiom dan gaya penulisan yang baik'),
  ('Naming conventions, records for data, immutability by default, Optional instead of null, streams with care, switch and pattern matching, and the tools of a Java project.',
   'Konvensi penamaan, record untuk data, immutability sebagai bawaan, Optional alih-alih null, stream dengan bijak, switch dan pattern matching, serta alat dalam proyek Java.'),
  25, [
  M('''
  ## Conventions

  Classes and records are `PascalCase`, methods and variables `camelCase`, constants `UPPER_SNAKE_CASE`, packages all lower case (`com.example.shop`). Braces go at the end of the line, indentation is four spaces. Formatters such as google-java-format or Spotless apply these automatically.

  ## Modern Java in a few rules

  - Use **records** for plain data, and `final` fields elsewhere unless something must change.
  - Return **empty collections** or `Optional`, never `null`, from methods that may have nothing to give.
  - Prefer **interfaces** in declarations (`List`, `Map`) and the concrete class only at `new`.
  - Use `var` for local variables when the type is obvious from the right-hand side.
  - Use **switch expressions** and pattern matching instead of long `if`/`else` chains and casts.
  ''', '''
  ## Konvensi

  Class dan record ditulis `PascalCase`, method dan variabel `camelCase`, konstanta `UPPER_SNAKE_CASE`, package seluruhnya huruf kecil (`com.example.shop`). Kurung kurawal di akhir baris, indentasi empat spasi. Formatter seperti google-java-format atau Spotless menerapkannya secara otomatis.

  ## Java modern dalam beberapa aturan

  - Pakai **record** untuk data biasa, dan field `final` di tempat lain kecuali ada yang harus berubah.
  - Kembalikan **koleksi kosong** atau `Optional`, jangan pernah `null`, dari method yang mungkin tidak punya apa-apa untuk diberikan.
  - Utamakan **interface** di deklarasi (`List`, `Map`) dan class konkret hanya di `new`.
  - Pakai `var` untuk variabel lokal ketika tipenya jelas dari sisi kanan.
  - Pakai **switch expression** dan pattern matching alih-alih rangkaian `if`/`else` yang panjang dan cast.
  '''),
  R('''
  import java.util.*;

  public class Main {
      record User(String name, String email) {}

      private static final Map<String, User> USERS = Map.of(
          "ana", new User("Ana", "ana@example.com"),
          "budi", new User("Budi", "budi@example.com"));

      static Optional<User> findUser(String id) {
          return Optional.ofNullable(USERS.get(id));
      }

      static List<String> tagsFor(String id) {
          return id.equals("ana") ? List.of("admin") : List.of(); // empty, never null
      }

      public static void main(String[] args) {
          for (var id : List.of("ana", "zaki")) {
              String email = findUser(id).map(User::email).orElse("(unknown)");
              System.out.println(id + " " + email + " " + tagsFor(id).size());
          }
      }
  }
  '''),
  M('''
  ## Streams with care

  Streams express "filter, transform, collect" clearly, but a plain loop is fine (and often clearer) when you need early exits, several results at once, or index arithmetic. Keep lambdas short and free of side effects; extract a named method when one grows.

  ## Fail fast with clear messages

  Validate arguments at the start of public methods (`Objects.requireNonNull`, `IllegalArgumentException` with a helpful message), so a bug shows up where it starts, not three calls later.
  ''', '''
  ## Stream dengan bijak

  Stream mengungkapkan "saring, ubah, kumpulkan" dengan jelas, tetapi loop biasa juga tidak apa-apa (dan sering lebih jelas) ketika kamu butuh keluar lebih awal, beberapa hasil sekaligus, atau hitung-hitungan indeks. Jaga lambda tetap pendek dan bebas efek samping; ekstrak method bernama ketika lambda membesar.

  ## Gagal cepat dengan pesan yang jelas

  Validasi argumen di awal method publik (`Objects.requireNonNull`, `IllegalArgumentException` dengan pesan yang membantu), agar bug muncul di tempat asalnya, bukan tiga pemanggilan kemudian.
  '''),
  R('''
  import java.util.List;
  import java.util.Objects;

  public class Main {
      record Item(String name, int qty, int price) {
          Item {
              Objects.requireNonNull(name, "name");
              if (qty < 0) throw new IllegalArgumentException("qty must not be negative: " + qty);
          }
          int total() { return qty * price; }
      }

      static String summary(List<Item> items) {
          var kept = items.stream().filter(i -> i.qty() > 0).toList();
          if (kept.isEmpty()) return "nothing to show";
          int total = kept.stream().mapToInt(Item::total).sum();
          String names = String.join(", ", kept.stream().map(i -> i.name() + "×" + i.qty()).toList());
          return "%s = %,d".formatted(names, total);
      }

      public static void main(String[] args) {
          System.out.println(summary(List.of(new Item("tea", 2, 5000), new Item("cake", 0, 18000), new Item("rice", 1, 12000))));
          System.out.println(summary(List.of()));
          try {
              new Item("milk", -1, 8000);
          } catch (IllegalArgumentException e) {
              System.out.println(e.getMessage());
          }
      }
  }
  '''),
  M('''
  ## Tools

  - **Build**: Gradle or Maven, with a fixed Java version (a toolchain) for everyone.
  - **Static analysis**: the compiler's `-Xlint:all` warnings, plus Error Prone, SpotBugs or SonarLint.
  - **Tests**: JUnit 5, AssertJ for readable assertions, Mockito for fakes.
  - **Style**: google-java-format or Spotless in the build, so formatting never comes up in review.
  - **Reading**: *Effective Java* by Joshua Bloch remains the standard book on writing good Java.
  ''', '''
  ## Alat

  - **Build**: Gradle atau Maven, dengan versi Java yang tetap (sebuah toolchain) untuk semua orang.
  - **Analisis statis**: peringatan compiler `-Xlint:all`, ditambah Error Prone, SpotBugs, atau SonarLint.
  - **Tes**: JUnit 5, AssertJ untuk assertion yang mudah dibaca, Mockito untuk tiruan.
  - **Gaya**: google-java-format atau Spotless di build, agar format tidak pernah muncul di review.
  - **Bacaan**: *Effective Java* karya Joshua Bloch tetap menjadi buku standar tentang menulis Java yang baik.
  '''),
], [
  Q(('Which name follows Java conventions for a constant?', 'Nama mana yang mengikuti konvensi Java untuk konstanta?'),
    [('`maxUsers`', '`maxUsers`'), ('`MAX_USERS`', '`MAX_USERS`'), ('`Max_Users`', '`Max_Users`')], 1,
    ('Constants are static final and UPPER_SNAKE_CASE.', 'Konstanta adalah static final dan UPPER_SNAKE_CASE.')),
  Q(('What should a method that finds nothing return?', 'Apa yang sebaiknya dikembalikan method yang tidak menemukan apa pun?'),
    [('`null`', '`null`'), ('An empty collection or `Optional.empty()`', 'Koleksi kosong atau `Optional.empty()`'), ('-1 always', 'Selalu -1')], 1,
    ('Callers then cannot forget the null check.', 'Pemanggil jadi tidak bisa lupa memeriksa null.')),
  Q(('Where should argument validation happen?', 'Di mana validasi argumen sebaiknya terjadi?'),
    [('At the start of the method (fail fast)', 'Di awal method (gagal cepat)'), ('Never', 'Tidak pernah'), ('In the caller only', 'Hanya di pemanggil')], 0,
    ('The error then points at the real cause.', 'Error-nya lalu menunjuk penyebab sebenarnya.')),
  Q(('When is a plain loop better than a stream?', 'Kapan loop biasa lebih baik daripada stream?'),
    [('Never', 'Tidak pernah'), ('With early exits, several results at once or index arithmetic', 'Dengan keluar lebih awal, beberapa hasil sekaligus, atau hitung-hitungan indeks'), ('For lists only', 'Hanya untuk list')], 1,
    ('Choose whichever reads more clearly.', 'Pilih yang lebih mudah dibaca.')),
])
