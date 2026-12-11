---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Map mana yang menjaga urutan penambahan?
   - [ ] `HashMap`
   - [x] `LinkedHashMap`
   - [ ] `TreeMap`
   > TreeMap mengurutkan menurut kunci.
2. Apa yang dikembalikan `map.getOrDefault("x", 0)` untuk kunci yang tidak ada?
   - [ ] `null`
   - [x] `0`
   - [ ] Melempar error
   > get akan mengembalikan null.
3. Apa yang dikembalikan `set.add(x)` ketika x sudah ada?
   - [ ] `true`
   - [x] `false`
   - [ ] Melempar error
   > Berguna untuk mendeteksi duplikat.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca semua kata, ubah ke huruf kecil, dan buang karakter `.,!?` dari kedua ujungnya; lewati kata yang menjadi kosong. Cetak baris `kata jumlah`, dari yang paling sering dan A sampai Z jika seri. Pakai `merge` untuk menghitung.

```java starter
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Map<String, Integer> counts = new HashMap<>();
        while (in.hasNext()) {
            String w = in.next();
            // tulis kodemu di sini
        }
    }
}
```

```java solution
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
```

```tests
in:
The cat. The hat!
out:
the 2
cat 1
hat 1
---
in:
Go, go, GO?
stop
out:
go 3
stop 1
---
in:
!!! ...
out:

```

<!-- explain -->
**Teori.** `merge(w, 1, Integer::sum)` memulai kunci baru dari 1 dan menambah 1 pada kunci yang sudah ada. `HashMap` tidak berurutan, jadi salin entrinya ke list lalu urutkan.

**Praktik.** Regular expression berjangkar hanya memangkas tanda baca di ujung. `comparingByValue().reversed().thenComparing(comparingByKey())` memberi "jumlah menurun, lalu kata".
<!-- /task -->

<!-- task -->
## Irisan kelas

Dua baris mendaftar nama siswa untuk dua kelas. Cetak `both: …`, `only first: …`, dan `only second: …` dengan nama terurut dan digabung `, `, atau `-` jika kosong. Pakai `TreeSet` dengan `retainAll` dan `removeAll` pada salinan.

```java starter
import java.util.*;

public class Main {
    static Set<String> toSet(String line) {
        return new TreeSet<>(Arrays.asList(line.strip().split("\\s+")));
    }

    static String show(Set<String> s) {
        // tulis kodemu di sini
        return "-";
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Set<String> first = toSet(in.nextLine()), second = toSet(in.nextLine());
        System.out.println("both: " + show(first) + " " + second.size());
    }
}
```

```java solution
import java.util.*;

public class Main {
    static Set<String> toSet(String line) {
        return new TreeSet<>(Arrays.asList(line.strip().split("\\s+")));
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
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only first: budi
only second: dedi
---
in:
x y
x y
out:
both: x, y
only first: -
only second: -
---
in:
a
b
out:
both: -
only first: a
only second: b
```

<!-- explain -->
**Teori.** `retainAll` hanya menyimpan elemen yang sama (irisan) dan `removeAll` membuang elemen milik set lain (selisih); keduanya mengubah set tempat ia dipanggil, jadi kerjakan pada salinan.

**Praktik.** `TreeSet` menjaga nama tetap terurut, sehingga `String.join` mencetaknya berurutan tanpa pengurutan terpisah.
<!-- /task -->
