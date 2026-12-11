---
title: Konkurensi
level: advanced
minutes: 30
summary: Thread dan masalah state bersama, race condition, synchronized dan variabel atomik, executor dan future, CompletableFuture, dan virtual thread.
---

## Thread

Program JVM bisa menjalankan banyak **thread** sekaligus, benar-benar paralel di beberapa inti CPU, semuanya berbagi heap yang sama. Itu membuat Java kuat untuk server dan komputasi berat, dan dari situ pula bug tersulit berasal: dua thread mengubah objek yang sama pada waktu yang sama.

Halaman ini menjalankan Java di browser lewat TeaVM, yang hanya punya **satu thread**: `Thread`, executor, dan `CompletableFuture` tidak bisa berjalan di sini. Contoh yang ditandai sebagai kode untuk dibaca bekerja di JDK mana pun; contoh yang bisa dijalankan menunjukkan gagasan yang tidak butuh thread kedua.

```java
public class Main {
    public static void main(String[] args) throws InterruptedException {
        Thread worker = new Thread(() -> System.out.println("hello from " + Thread.currentThread().getName()));
        worker.start();   // runs concurrently with main
        worker.join();    // wait for it to finish
        Thread.ofVirtual().start(() -> System.out.println("a virtual thread")).join();
    }
}
```

## Race condition

`count++` terlihat seperti satu langkah padahal tiga: baca, tambah, tulis. Jika dua thread menyelang langkah-langkah itu, satu pembaruan hilang. Program di bawah memutar ulang penyelangan seperti itu langkah demi langkah, sehingga kamu bisa melihatnya tanpa thread sungguhan.

```java run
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
```
```output
two increments, count = 1
```

## synchronized dan atomic

Method atau blok `synchronized` hanya mengizinkan satu thread pada satu waktu memegang **lock** sebuah objek, sehingga baca, tambah, dan tulis terjadi bersamaan. `AtomicInteger` dan kawan-kawannya di `java.util.concurrent.atomic` melakukan hal yang sama untuk satu variabel tanpa lock. Objek immutable sama sekali tidak butuh perlindungan.

```java run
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
```
```output
1000 1000 1005 true 0
```

## Executor dan future

Membuat thread dengan tangan jarang tepat. **ExecutorService** menyimpan kumpulan thread dan menjalankan tugas yang kamu kirimkan; setiap `submit` mengembalikan `Future` yang `get()`-nya menunggu hasilnya. **CompletableFuture** merangkai langkah asinkron (`thenApply`, `thenCombine`) dan **virtual thread** (Java 21) membuat setiap tugas murah untuk diberi thread sendiri.

```java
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
```

## Koleksi yang thread-safe

`ConcurrentHashMap`, `CopyOnWriteArrayList`, dan implementasi `BlockingQueue` bisa dipakai dari beberapa thread sekaligus. `BlockingQueue` adalah cara klasik menyerahkan pekerjaan dari producer ke consumer. Model antrean kerja satu thread di bawah menunjukkan bentuk pola itu: producer memasukkan pekerjaan, sejumlah worker tetap mengambilnya secara berurutan.

```java run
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
```
```output
worker 1 runs a from 0 to 100 ms
worker 2 runs b from 0 to 40 ms
worker 2 runs c from 40 to 80 ms
worker 2 runs d from 80 to 90 ms
all done at 100 ms
```

<!-- quiz -->
1. Mengapa `count++` bisa kehilangan pembaruan dengan beberapa thread?
   - [x] Ia tidak atomik: baca, tambah, dan tulis bisa saling menyela
   - [ ] Integer meluap
   - [ ] Thread tidak bisa membaca field
   > Pakai synchronized atau AtomicInteger.
2. Apa yang dijamin `synchronized`?
   - [ ] Kode lebih cepat
   - [x] Hanya satu thread pada satu waktu menjalankan kode yang dijaga untuk lock itu
   - [ ] Tidak ada exception
   > Ia juga membuat perubahan terlihat oleh thread lain.
3. Apa yang dilakukan `future.get()`?
   - [ ] Memulai tugasnya
   - [x] Menunggu hasil tugasnya
   - [ ] Membatalkannya
   > Submit dulu, get belakangan, agar tugasnya tumpang tindih.
4. Objek mana yang tidak butuh lock ketika dipakai bersama?
   - [x] Yang immutable
   - [ ] ArrayList
   - [ ] Objek apa pun
   > Tidak ada yang bisa berubah, jadi tidak ada yang bisa berebut.
<!-- /quiz -->
