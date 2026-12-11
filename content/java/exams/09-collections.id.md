---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. List mana yang tidak bisa diubah setelah dibuat?
   - [ ] `new ArrayList<>()`
   - [x] `List.of(1, 2)`
   - [ ] `new LinkedList<>()`
   > add melempar UnsupportedOperationException.
2. Menurut apa `Comparator.comparing(P::age).reversed()` mengurutkan?
   - [x] Umur, yang tertua dulu
   - [ ] Umur, yang termuda dulu
   - [ ] Nama
   > reversed membalik urutannya.
3. Apa pengganti tuple di Java modern?
   - [x] Record
   - [ ] Array Object
   - [ ] Map
   > Record punya komponen bernama dan bertipe.
<!-- /quiz -->

<!-- task -->
## Tiga teratas

Setiap baris berisi `nama skor`. Simpan entrinya sebagai record lalu cetak tiga tertinggi sebagai `peringkat. nama skor` (lebih sedikit jika datanya lebih sedikit); skor seri diurutkan menurut nama A sampai Z. Pakai `List.sort` dengan `Comparator`.

```java starter
import java.util.*;

public class Main {
    record Entry(String name, int score) {}

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Entry> entries = new ArrayList<>();
        while (in.hasNext()) entries.add(new Entry(in.next(), in.nextInt()));
        // tulis kodemu di sini
    }
}
```

```java solution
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
```

```tests
in:
ana 70
budi 95
cici 80
dedi 60
out:
1. budi 95
2. cici 80
3. ana 70
---
in:
zaki 50
adi 50
out:
1. adi 50
2. zaki 50
---
in:
x 1
y 3
z 3
w 3
out:
1. w 3
2. y 3
3. z 3
```

<!-- explain -->
**Teori.** Record menggabungkan nama dan skor dengan accessor bertipe. `comparingInt(...).reversed().thenComparing(...)` membangun urutan dua tingkat tanpa menulis logika pembanding dengan tangan.

**Praktik.** Urutkan seluruh list, lalu cetak paling banyak `Math.min(3, size)` entri agar list pendek juga berjalan.
<!-- /task -->

<!-- task -->
## Putar dan potong

Baris pertama berisi angka-angka, baris kedua `k size`. Tulis `static <T> List<T> rotate(List<T> xs, int k)` (ke kiri sebanyak k, k boleh melebihi ukurannya, list baru) dan `static <T> List<List<T>> chunk(List<T> xs, int size)` yang generic. Cetak list hasil putaran dan potongannya.

```java starter
import java.util.*;

public class Main {
    static <T> List<T> rotate(List<T> xs, int k) {
        // tulis kodemu di sini
        return xs;
    }

    static <T> List<List<T>> chunk(List<T> xs, int size) {
        return List.of();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Integer> nums = new ArrayList<>();
        for (String s : in.nextLine().strip().split("\\s+")) nums.add(Integer.parseInt(s));
        int k = in.nextInt(), size = in.nextInt();
        List<Integer> rotated = rotate(nums, k);
        System.out.println(rotated);
        System.out.println(chunk(rotated, size));
    }
}
```

```java solution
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
        for (String s : in.nextLine().strip().split("\\s+")) nums.add(Integer.parseInt(s));
        int k = in.nextInt(), size = in.nextInt();
        List<Integer> rotated = rotate(nums, k);
        System.out.println(rotated);
        System.out.println(chunk(rotated, size));
    }
}
```

```tests
in:
1 2 3 4 5
2 2
out:
[3, 4, 5, 1, 2]
[[3, 4], [5, 1], [2]]
---
in:
7 8 9
4 3
out:
[8, 9, 7]
[[8, 9, 7]]
---
in:
1 2 3 4
0 1
out:
[1, 2, 3, 4]
[[1], [2], [3], [4]]
```

<!-- explain -->
**Teori.** Parameter tipe `<T>` membuat method bekerja untuk tipe elemen apa pun sambil mempertahankannya: `rotate` dari `List<Integer>` mengembalikan `List<Integer>`. `subList` adalah tampilan atas list aslinya, jadi salin ke list baru sebelum menambah.

**Praktik.** `k % size` menangani pergeseran besar (jaga list kosong lebih dulu). Potongan memakai `Math.min(i + size, size())` sehingga yang terakhir boleh lebih pendek.
<!-- /task -->
