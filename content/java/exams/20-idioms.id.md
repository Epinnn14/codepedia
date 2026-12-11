---
title: Ujian: Idiom dan gaya penulisan yang baik
---

<!-- quiz -->
1. Apa yang sebaiknya dikembalikan method ketika tidak ada hasil?
   - [ ] `null`
   - [x] `Optional.empty()` atau koleksi kosong
   - [ ] -1
   > Pemanggil tidak bisa lupa memeriksa null yang memang tidak ada.
2. Sebagai tipe apa sebuah variabel biasanya dideklarasikan?
   - [x] Interface-nya (List, Map)
   - [ ] Class konkretnya (ArrayList)
   - [ ] Object
   > Implementasinya bisa diganti di satu tempat.
3. Apa cara modern untuk memodelkan data biasa?
   - [ ] Class dengan getter dan setter
   - [x] Record
   - [ ] Map<String, Object>
   > Record ringkas dan tidak bisa diubah.
<!-- /quiz -->

<!-- task -->
## Pencarian dengan Optional

Baris pertama berisi pasangan `id=email`. Tulis `static Optional<String> email(String id)`. Untuk setiap baris berikutnya (sebuah id), cetak `<id>: <email>` atau `<id>: (unknown)`, lalu dalam satu baris domain dari email yang ditemukan dalam huruf kecil, terurut dan unik, digabung `, ` (atau `-`). Pakai `Optional.map` dan `orElse`, jangan pernah memeriksa `null` di pemanggil.

```java starter
import java.util.*;

public class Main {
    static final Map<String, String> EMAILS = new HashMap<>();

    static Optional<String> email(String id) {
        // tulis kodemu di sini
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
```

```java solution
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
```

```tests
in:
ana=ana@Example.com budi=b@mail.id
ana
zaki
budi
out:
ana: ana@Example.com
zaki: (unknown)
budi: b@mail.id
example.com, mail.id
---
in:
x=x@a.io
nope
out:
nope: (unknown)
-
---
in:
a=1@z.com b=2@z.com
a
b
out:
a: 1@z.com
b: 2@z.com
z.com
```

<!-- explain -->
**Teori.** `Optional.ofNullable` mengubah pencarian yang mungkin null menjadi "mungkin ada" yang eksplisit. Pemanggil lalu memakai `orElse` untuk nilai bawaan serta `map` ditambah `ifPresent` untuk bertindak hanya ketika ada nilai, tanpa `null` sama sekali.

**Praktik.** `TreeSet` mengumpulkan domain secara unik dan berurutan. Ubah ke huruf kecil setelah mengambil bagian sesudah `@`.
<!-- /task -->

<!-- task -->
## Rapikan kodenya

Kode awal sudah bekerja tetapi memakai array paralel dan loop indeks. Tulis ulang `summary` agar menerima `List<Item>` berisi record dan memakai stream; output harus tetap sama. Setiap baris input berisi `nama jumlah harga`; cetak `nama×jumlah` untuk item dengan jumlah ≥ 1 digabung `, ` dan ` = <total dengan pemisah ribuan ,>`, atau `nothing to show`.

```java starter
import java.util.*;

public class Main {
    record Item(String name, int qty, int price) {}

    static String summary(List<Item> items) {
        // tulis kodemu di sini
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
```

```java solution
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
```

```tests
in:
tea 2 5000
cake 0 18000
rice 1 12000
out:
tea×2, rice×1 = 22,000
---
in:
cake 0 1
out:
nothing to show
---
in:
salt 3 1500
out:
salt×3 = 4,500
```

<!-- explain -->
**Teori.** Array paralel memecah satu konsep menjadi tiga variabel yang bisa tidak selaras; record menjaga setiap item tetap bersama. Stream menyatakan langkah-langkahnya (simpan, deskripsikan, jumlahkan) alih-alih mengurus indeks dan penggabungan string dengan tangan.

**Praktik.** Saring sekali, lalu bangun teksnya dengan `Collectors.joining(", ")` dan totalnya dengan `mapToInt(...).sum()`. Kembali lebih awal untuk kasus kosong.
<!-- /task -->
