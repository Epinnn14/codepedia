---
title: Idiom dan gaya penulisan yang baik
level: advanced
minutes: 25
summary: Konvensi penamaan, record untuk data, immutability sebagai bawaan, Optional alih-alih null, stream dengan bijak, switch dan pattern matching, serta alat dalam proyek Java.
---

## Konvensi

Class dan record ditulis `PascalCase`, method dan variabel `camelCase`, konstanta `UPPER_SNAKE_CASE`, package seluruhnya huruf kecil (`com.example.shop`). Kurung kurawal di akhir baris, indentasi empat spasi. Formatter seperti google-java-format atau Spotless menerapkannya secara otomatis.

## Java modern dalam beberapa aturan

- Pakai **record** untuk data biasa, dan field `final` di tempat lain kecuali ada yang harus berubah.
- Kembalikan **koleksi kosong** atau `Optional`, jangan pernah `null`, dari method yang mungkin tidak punya apa-apa untuk diberikan.
- Utamakan **interface** di deklarasi (`List`, `Map`) dan class konkret hanya di `new`.
- Pakai `var` untuk variabel lokal ketika tipenya jelas dari sisi kanan.
- Pakai **switch expression** dan pattern matching alih-alih rangkaian `if`/`else` yang panjang dan cast.

```java run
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
```
```output
ana ana@example.com 1
zaki (unknown) 0
```

## Stream dengan bijak

Stream mengungkapkan "saring, ubah, kumpulkan" dengan jelas, tetapi loop biasa juga tidak apa-apa (dan sering lebih jelas) ketika kamu butuh keluar lebih awal, beberapa hasil sekaligus, atau hitung-hitungan indeks. Jaga lambda tetap pendek dan bebas efek samping; ekstrak method bernama ketika lambda membesar.

## Gagal cepat dengan pesan yang jelas

Validasi argumen di awal method publik (`Objects.requireNonNull`, `IllegalArgumentException` dengan pesan yang membantu), agar bug muncul di tempat asalnya, bukan tiga pemanggilan kemudian.

```java run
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
```
```output
tea×2, rice×1 = 22,000
nothing to show
qty must not be negative: -1
```

## Alat

- **Build**: Gradle atau Maven, dengan versi Java yang tetap (sebuah toolchain) untuk semua orang.
- **Analisis statis**: peringatan compiler `-Xlint:all`, ditambah Error Prone, SpotBugs, atau SonarLint.
- **Tes**: JUnit 5, AssertJ untuk assertion yang mudah dibaca, Mockito untuk tiruan.
- **Gaya**: google-java-format atau Spotless di build, agar format tidak pernah muncul di review.
- **Bacaan**: *Effective Java* karya Joshua Bloch tetap menjadi buku standar tentang menulis Java yang baik.

<!-- quiz -->
1. Nama mana yang mengikuti konvensi Java untuk konstanta?
   - [ ] `maxUsers`
   - [x] `MAX_USERS`
   - [ ] `Max_Users`
   > Konstanta adalah static final dan UPPER_SNAKE_CASE.
2. Apa yang sebaiknya dikembalikan method yang tidak menemukan apa pun?
   - [ ] `null`
   - [x] Koleksi kosong atau `Optional.empty()`
   - [ ] Selalu -1
   > Pemanggil jadi tidak bisa lupa memeriksa null.
3. Di mana validasi argumen sebaiknya terjadi?
   - [x] Di awal method (gagal cepat)
   - [ ] Tidak pernah
   - [ ] Hanya di pemanggil
   > Error-nya lalu menunjuk penyebab sebenarnya.
4. Kapan loop biasa lebih baik daripada stream?
   - [ ] Tidak pernah
   - [x] Dengan keluar lebih awal, beberapa hasil sekaligus, atau hitung-hitungan indeks
   - [ ] Hanya untuk list
   > Pilih yang lebih mudah dibaca.
<!-- /quiz -->
