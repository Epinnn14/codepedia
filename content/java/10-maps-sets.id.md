---
title: Map, dictionary, dan set
level: intermediate
minutes: 25
summary: HashMap, TreeMap, dan LinkedHashMap, get, getOrDefault, merge, dan computeIfAbsent, urutan iterasi, HashSet dan TreeSet, serta mengapa kunci butuh equals dan hashCode.
---

## Map

`Map<K, V>` menyimpan nilai berdasarkan kunci. `put` menambah atau mengganti, `get` mengembalikan nilainya atau `null`, `getOrDefault` memberi nilai cadangan, `containsKey` menguji, `remove` menghapus. Tiga implementasi yang penting:

| Class | Urutan kunci |
| --- | --- |
| `HashMap` | tanpa urutan yang dijamin (paling cepat) |
| `LinkedHashMap` | urutan penambahan |
| `TreeMap` | terurut menurut kunci |

<!-- diagram: hash-buckets -->

```java run
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> stock = new LinkedHashMap<>();
        stock.put("rice", 25);
        stock.put("salt", 4);
        stock.put("coffee", 7);
        stock.put("salt", stock.get("salt") - 1);
        System.out.println(stock + " " + stock.size());
        System.out.println(stock.get("tea") + " " + stock.getOrDefault("tea", 0) + " " + stock.containsKey("rice"));
        stock.remove("rice");
        System.out.println(new TreeMap<>(stock));
    }
}
```
```output
{rice=25, salt=3, coffee=7} 3
null 0 true
{coffee=7, salt=3}
```

`get` mengembalikan `null` untuk kunci yang tidak ada; membuka `null` itu menjadi `int` melempar `NullPointerException`, itulah sebabnya `getOrDefault` ada.

## Menghitung dan mengelompokkan

`merge(kunci, 1, Integer::sum)` menambahkan 1 pada hitungan, dimulai dari 1 ketika kuncinya baru. `computeIfAbsent(kunci, k -> new ArrayList<>())` mengembalikan list untuk sebuah kunci, membuatnya pada kali pertama; cocok sekali untuk mengelompokkan.

```java run
import java.util.*;

public class Main {
    public static void main(String[] args) {
        String[] words = "the cat and the hat and the bat".split(" ");
        Map<String, Integer> counts = new TreeMap<>();
        for (String w : words) counts.merge(w, 1, Integer::sum);
        System.out.println(counts);

        Map<Character, List<String>> byLetter = new TreeMap<>();
        for (String w : words) {
            byLetter.computeIfAbsent(w.charAt(0), k -> new ArrayList<>()).add(w);
        }
        System.out.println(byLetter);

        List<Map.Entry<String, Integer>> top = new ArrayList<>(counts.entrySet());
        top.sort(Map.Entry.<String, Integer>comparingByValue().reversed());
        System.out.println(top.subList(0, 2));
    }
}
```
```output
{and=2, bat=1, cat=1, hat=1, the=3}
{a=[and, and], b=[bat], c=[cat], h=[hat], t=[the, the, the]}
[the=3, and=2]
```

## Set

`Set<E>` menyimpan setiap nilai paling banyak sekali. `HashSet` tidak berurutan, `LinkedHashSet` menjaga urutan penambahan, `TreeSet` menjaga nilainya terurut. `add` mengembalikan `false` jika nilainya sudah ada. Aljabar himpunan memakai method massal `retainAll` (irisan), `addAll` (gabungan), dan `removeAll` (selisih), yang mengubah set-nya, jadi kerjakan pada salinan.

```java run
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Set<String> morning = new TreeSet<>(List.of("Ana", "Budi", "Cici"));
        Set<String> evening = new TreeSet<>(List.of("Cici", "Dedi"));
        System.out.println(morning.add("Ana") + " " + morning.contains("Budi"));

        Set<String> both = new TreeSet<>(morning);
        both.retainAll(evening);
        Set<String> all = new TreeSet<>(morning);
        all.addAll(evening);
        Set<String> onlyMorning = new TreeSet<>(morning);
        onlyMorning.removeAll(evening);
        System.out.println(both + " " + all + " " + onlyMorning);

        List<Integer> unique = new ArrayList<>(new LinkedHashSet<>(List.of(3, 1, 3, 2, 1)));
        System.out.println(unique);
    }
}
```
```output
false true
[Cici] [Ana, Budi, Cici, Dedi] [Ana, Budi]
[3, 1, 2]
```

## Kunci butuh equals dan hashCode

Koleksi berbasis hash menemukan kunci dengan `hashCode()` dan memastikannya dengan `equals()`. Dua objek yang "sama" harus punya hash code yang sama. Record dan `String` sudah melakukannya dengan benar; untuk class buatanmu sendiri, pakai record atau buat kedua method itu bersamaan (pelajaran 11).

```java run
import java.util.*;

public class Main {
    record Cell(int row, int col) {}

    static class Plain {
        final int row, col;
        Plain(int row, int col) { this.row = row; this.col = col; }
    }

    public static void main(String[] args) {
        Map<Cell, String> board = new HashMap<>();
        board.put(new Cell(1, 1), "X");
        System.out.println(board.get(new Cell(1, 1)));

        Map<Plain, String> broken = new HashMap<>();
        broken.put(new Plain(1, 1), "X");
        System.out.println(broken.get(new Plain(1, 1)));
    }
}
```
```output
X
null
```

`Plain` mewarisi `equals` dari `Object`, yang membandingkan identitas, sehingga `new Plain(1, 1)` kedua adalah kunci yang berbeda dan pencariannya mengembalikan `null`.

<!-- quiz -->
1. Map mana yang menjaga kuncinya terurut?
   - [ ] `HashMap`
   - [x] `TreeMap`
   - [ ] `LinkedHashMap`
   > LinkedHashMap menjaga urutan penambahan.
2. Apa yang dilakukan `counts.merge(w, 1, Integer::sum)`?
   - [ ] Mengatur hitungan menjadi 1
   - [x] Menambah 1, dimulai dari 1 untuk kunci baru
   - [ ] Menggabungkan dua map
   > Fungsinya menggabungkan nilai lama dan baru.
3. Apa yang dihitung `set.retainAll(other)`?
   - [ ] Gabungan, di set baru
   - [x] Irisan, sambil mengubah `set`
   - [ ] Selisih
   > Kerjakan pada salinan untuk menjaga aslinya.
4. Mengapa HashMap bisa gagal menemukan kunci yang terlihat sama?
   - [ ] HashMap rusak
   - [x] Class kuncinya tidak meng-override equals dan hashCode
   - [ ] Kunci harus string
   > Record meng-override keduanya secara otomatis.
<!-- /quiz -->
