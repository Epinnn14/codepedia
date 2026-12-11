---
title: Ujian: Konkurensi
---

<!-- quiz -->
1. Mengapa dua thread yang melakukan `count++` bisa kehilangan pembaruan?
   - [x] `count++` adalah baca, tambah, tulis, dan langkahnya bisa saling menyela
   - [ ] int terlalu kecil
   - [ ] Thread tidak bisa menulis field
   > Pakai synchronized atau AtomicInteger.
2. Apa yang diberikan ExecutorService?
   - [x] Kumpulan thread yang menjalankan tugas yang dikirim
   - [ ] Database
   - [ ] CPU yang lebih cepat
   > submit mengembalikan Future.
3. Fitur Java 21 mana yang membuat satu thread per tugas menjadi murah?
   - [x] Virtual thread
   - [ ] Record
   - [ ] Text block
   > Executors.newVirtualThreadPerTaskExecutor().
<!-- /quiz -->

<!-- task -->
## Menjadwalkan worker pool

Modelkan thread pool di atas kertas. Baris pertama adalah jumlah worker `k`; setiap baris berikutnya berisi `nama ms`. Pekerjaan diambil sesuai urutan input oleh worker yang paling dulu bebas (nomor worker terkecil jika seri). Cetak `worker <w> runs <nama> from <mulai> to <selesai>` untuk setiap pekerjaan, lalu `all done at <waktu>`.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int k = in.nextInt();
        int[] freeAt = new int[k];
        while (in.hasNext()) {
            String name = in.next();
            int ms = in.nextInt();
            // tulis kodemu di sini
        }
        System.out.println("all done at 0");
    }
}
```

```java solution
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
```

```tests
in:
2
a 100
b 40
c 40
d 10
out:
worker 1 runs a from 0 to 100
worker 2 runs b from 0 to 40
worker 2 runs c from 40 to 80
worker 2 runs d from 80 to 90
all done at 100
---
in:
1
x 20
y 30
out:
worker 1 runs x from 0 to 20
worker 1 runs y from 20 to 50
all done at 50
---
in:
3
p 5
out:
worker 1 runs p from 0 to 5
all done at 5
```

<!-- explain -->
**Teori.** Pool tetap berisi `k` thread membatasi berapa pekerjaan yang berjalan sekaligus; sebuah pekerjaan menunggu sampai ada worker yang bebas. Total waktunya ditentukan oleh worker tersibuk, bukan jumlah semua pekerjaan, itulah sebabnya pool mempercepat pekerjaan yang saling bebas.

**Praktik.** Simpan waktu setiap worker menjadi bebas; pilih yang minimum dengan `<` yang ketat agar nomor terkecil menang ketika seri. Ini pembukuan yang sama dengan yang dikerjakan `ExecutorService` untukmu dengan thread sungguhan.
<!-- /task -->

<!-- task -->
## Penghitung yang thread-safe

Implementasikan `class Stats` yang aman untuk banyak thread: `synchronized void record(String key)` menghitung per kunci di `HashMap`, `AtomicInteger total` menghitung semua pemanggilan, dan `synchronized Map<String, Integer> snapshot()` mengembalikan salinan yang terurut. Baca kata dari input, catat masing-masing, lalu cetak snapshot-nya dan `total <n>`.

```java starter
import java.util.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Main {
    static class Stats {
        // tulis kodemu di sini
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
```

```java solution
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
```

```tests
in:
get post get
out:
{get=2, post=1}
total 3
---
in:
a
out:
{a=1}
total 1
---
in:
x y x y x
out:
{x=3, y=2}
total 5
```

<!-- explain -->
**Teori.** Method `synchronized` memegang lock objeknya, sehingga `merge` pada `HashMap` yang tidak thread-safe tidak pernah berjalan di dua thread sekaligus. `AtomicInteger` memperbarui satu angka dengan aman tanpa lock. Mengembalikan salinan berarti pemanggil tidak pernah membaca map ketika thread lain sedang mengubahnya.

**Praktik.** Program di sini berjalan di satu thread, tetapi class-nya akan berperilaku sama di bawah `ExecutorService` dengan banyak thread yang memanggil `record`. Salinan berupa `TreeMap` juga memberi output yang terurut.
<!-- /task -->
