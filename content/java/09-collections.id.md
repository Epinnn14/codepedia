---
title: List, array, dan tuple
level: intermediate
minutes: 25
summary: Array dan helper Arrays, ArrayList dan interface List, List.of yang tidak bisa diubah, mengurutkan dengan Comparator, dan record sebagai tuple ringan.
---

## Array

Array punya panjang tetap yang dipilih saat dibuat: `new int[5]` (diisi nol) atau `{3, 1, 2}`. Elemen diindeks mulai 0 dan `length` adalah field, bukan method. `Arrays.toString`, `Arrays.sort`, `Arrays.fill`, dan `Arrays.copyOf` adalah helper sehari-hari. Mencetak array secara langsung menampilkan tipe dan alamat yang membingungkan, jadi pakai `Arrays.toString`.

<!-- diagram: list-index -->

```java run
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] scores = {78, 92, 85};
        String[] names = new String[2];
        names[0] = "Ana";
        System.out.println(Arrays.toString(scores) + " " + scores.length + " " + scores[scores.length - 1]);
        System.out.println(Arrays.toString(names));
        int[] sorted = Arrays.copyOf(scores, scores.length);
        Arrays.sort(sorted);
        System.out.println(Arrays.toString(sorted) + " " + Arrays.toString(scores));
        int[][] grid = new int[2][3];
        grid[1][2] = 7;
        System.out.println(Arrays.deepToString(grid));
    }
}
```
```output
[78, 92, 85] 3 85
[Ana, null]
[78, 85, 92] [78, 92, 85]
[[0, 0, 0], [0, 0, 7]]
```

Slot yang tidak terpakai pada array objek berisi `null`. Di JVM desktop, membaca di luar array melempar `ArrayIndexOutOfBoundsException`; di build browser ini batasnya tidak diperiksa, jadi selalu jaga indeks di dalam `0 .. length - 1`.

## ArrayList dan List

`ArrayList<E>` adalah list yang ukurannya bisa berubah: `add`, `get`, `set`, `remove`, `size`, `contains`, `indexOf`. Deklarasikan variabel dengan tipe **interface** `List<String>` agar implementasinya bisa diganti nanti. List hanya menampung objek, jadi angka disimpan sebagai `Integer` (Java membungkus dan membukanya secara otomatis).

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> queue = new ArrayList<>();
        queue.add("Ana");
        queue.add("Budi");
        queue.add("Cici");
        queue.add(0, "Dedi");
        queue.remove("Budi");
        queue.set(1, "Eka");
        System.out.println(queue + " " + queue.size() + " " + queue.get(0) + " " + queue.contains("Cici"));

        List<Integer> nums = new ArrayList<>(List.of(10, 20, 30));
        nums.remove(Integer.valueOf(20)); // the value 20
        nums.remove(0);                   // the element at index 0
        System.out.println(nums);
    }
}
```
```output
[Dedi, Eka, Cici] 3 Dedi true
[30]
```

`remove(int)` menghapus berdasarkan **indeks** sedangkan `remove(Object)` menghapus berdasarkan **nilai**; dengan `List<Integer>` perbedaannya penting.

## List yang tidak bisa diubah

`List.of(…)` membuat list yang **tidak bisa diubah**: memanggil `add` melempar `UnsupportedOperationException`. Pakai untuk data tetap; bungkus dengan `new ArrayList<>(…)` ketika kamu perlu mengubahnya. `List.copyOf` membuat salinan yang tidak bisa diubah.

```java run
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> days = List.of("Mon", "Tue", "Wed");
        try {
            days.add("Thu");
        } catch (UnsupportedOperationException e) {
            System.out.println("List.of cannot change");
        }
        System.out.println(days);
    }
}
```
```output
List.of cannot change
[Mon, Tue, Wed]
```

## Mengurutkan dengan Comparator

`list.sort(comparator)` mengurutkan di tempat. `Comparator.comparing(Product::price)` membangun comparator dari sebuah kunci; `.reversed()` membaliknya dan `.thenComparing(…)` memutuskan yang seri. `Collections.sort(list)` dan `list.sort(null)` memakai urutan alaminya.

```java run
import java.util.*;

public class Main {
    record Product(String name, int price) {}

    public static void main(String[] args) {
        List<Integer> nums = new ArrayList<>(List.of(10, 9, 1, 25));
        Collections.sort(nums);
        System.out.println(nums + " max " + Collections.max(nums));

        List<Product> products = new ArrayList<>(List.of(
            new Product("tea", 5000), new Product("cake", 18000), new Product("rice", 12000), new Product("milk", 12000)));
        products.sort(Comparator.comparingInt(Product::price).reversed().thenComparing(Product::name));
        for (Product p : products) System.out.println(p.name() + " " + p.price());
    }
}
```
```output
[1, 9, 10, 25] max 25
cake 18000
milk 12000
rice 12000
tea 5000
```

## Record sebagai tuple

Java tidak punya tipe tuple. **Record** (Java 16) adalah pengganti yang idiomatik: `record Pair(String key, int value) {}` mendeklarasikan class yang tidak bisa diubah lengkap dengan constructor, accessor `key()` dan `value()`, `equals`, `hashCode`, serta `toString` yang mudah dibaca, dalam satu baris. Pakai untuk mengembalikan beberapa nilai dari sebuah method.

```java run
public class Main {
    record MinMax(int min, int max) {}

    static MinMax minMax(int... values) {
        int lo = values[0], hi = values[0];
        for (int v : values) {
            lo = Math.min(lo, v);
            hi = Math.max(hi, v);
        }
        return new MinMax(lo, hi);
    }

    public static void main(String[] args) {
        MinMax r = minMax(7, 3, 9, 4);
        System.out.println(r + " range " + (r.max() - r.min()));
        System.out.println(r.equals(new MinMax(3, 9)));
    }
}
```
```output
MinMax[min=3, max=9] range 6
true
```

<!-- quiz -->
1. Bagaimana mencetak array int agar mudah dibaca?
   - [ ] `System.out.println(arr)`
   - [x] `Arrays.toString(arr)`
   - [ ] `arr.toString()`
   > Mencetak array langsung menampilkan tipe dan alamatnya.
2. Apa yang dilakukan `list.remove(0)` pada `List<Integer>`?
   - [ ] Menghapus nilai 0
   - [x] Menghapus elemen di indeks 0
   - [ ] Mengosongkan list
   > Pakai `remove(Integer.valueOf(0))` untuk nilainya.
3. Apa yang terjadi pada `List.of(1, 2).add(3)`?
   - [ ] Mengembalikan [1, 2, 3]
   - [x] Melempar UnsupportedOperationException
   - [ ] Error kompilasi
   > List dari List.of tidak bisa diubah.
4. Apa yang diberikan `record` secara gratis?
   - [ ] Field yang bisa diubah
   - [x] Constructor, accessor, equals, hashCode, dan toString
   - [ ] Tabel database
   > Record adalah pembawa data yang tidak bisa diubah.
<!-- /quiz -->
