---
title: Memori, referensi, dan mutabilitas
level: advanced
minutes: 25
summary: Stack dan heap, primitif versus referensi, aliasing, salinan defensif, objek dan koleksi yang tidak bisa diubah, dan cara garbage collector membebaskan memori.
---

## Primitif dan referensi

Variabel lokal primitif (`int`, `double`, …) menyimpan nilainya secara langsung. Setiap objek berada di **heap**, dan variabel bertipe objek menyimpan **referensi** ke sana. Memberikan atau mengoper referensi menyalin referensinya, sehingga dua variabel bisa menunjuk objek yang sama (**aliasing**): perubahan lewat yang satu terlihat lewat yang lain.

<!-- diagram: names-objects -->

```java run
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
```
```output
5 6
[tea, cake] true
[tea, cake] [tea, cake, rice] false true
```

`new ArrayList<>(cart)` membuat **salinan dangkal**: list baru yang memuat referensi elemen yang sama. Itu cukup untuk string, yang tidak bisa diubah, tetapi list berisi objek yang bisa diubah tetap berbagi objek-objek itu.

## Salinan defensif

Class yang menyimpan list yang diberikan kepadanya, atau mengembalikan list internalnya, membiarkan kode luar mengubah keadaannya diam-diam. Salin saat data masuk dan berikan tampilan yang tidak bisa diubah saat data keluar.

<!-- diagram: shallow-copy -->

```java run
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
```
```output
[Ana, Budi] [Ana, Budi, Mallory]
cannot change the team from outside
```

## Objek yang tidak bisa diubah

Objek yang semua field-nya `final` dan tidak pernah membuka bagian dalam yang bisa diubah bersifat **immutable**: ia bisa dipakai bersama dengan bebas, dipakai sebagai kunci map, dan dioper antar-thread tanpa lock. `String`, `Integer`, `LocalDate`, `BigDecimal`, dan setiap record dengan field yang tidak bisa diubah adalah immutable. Untuk "mengubahnya", method mengembalikan objek baru.

```java run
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
        System.out.println(t + "\n" + finished);

        LocalDate day = LocalDate.of(2026, 8, 17);
        day.plusDays(1); // the result is thrown away
        System.out.println(day + " " + day.plusDays(1));

        List<Todo> todos = List.of(t, new Todo(2, "Call grandma", false));
        List<Todo> updated = todos.stream().map(x -> x.id() == 2 ? x.finish() : x).toList();
        System.out.println(updated.get(1).done() + " " + todos.get(1).done() + " " + (updated.get(0) == todos.get(0)));
    }
}
```
```output
Todo[id=1, title=Buy rice, done=false]
Todo[id=1, title=Buy rice, done=true]
2026-08-17 2026-08-18
true false true
```

`day.plusDays(1)` di barisnya sendiri tidak berguna: method immutable mengembalikan nilai baru, dan mengabaikannya adalah bug umum yang ditandai alat seperti IntelliJ.

## Garbage collection

Java membebaskan memori secara otomatis. **Garbage collector** menemukan objek yang tidak bisa lagi dijangkau referensi hidup mana pun lalu mengambil kembali ruangnya. "Kebocoran" memori di Java adalah referensi yang tersimpan tanpa sengaja: list atau cache static yang terus membesar, listener yang tidak pernah dihapus, map berumur panjang dengan kunci objek yang seharusnya sudah mati. `WeakHashMap` menyimpan kunci tanpa membuatnya tetap hidup. Primitif dalam array (`int[]`) memakai memori jauh lebih sedikit daripada list `Integer` yang di-box.

<!-- quiz -->
1. Setelah `List<String> b = a; b.add("x");`, apa isi `a`?
   - [ ] Tidak berubah
   - [x] Berisi "x": kedua nama merujuk satu list
   - [ ] Sebuah salinan
   > Penugasan menyalin referensinya.
2. Apa yang disalin `new ArrayList<>(list)`?
   - [ ] List dan setiap elemennya sampai ke dalam
   - [x] Struktur list-nya; elemennya dipakai bersama
   - [ ] Tidak ada
   > Itu salinan dangkal.
3. Mengapa `date.plusDays(1);` saja adalah bug?
   - [ ] plusDays sudah usang
   - [x] LocalDate immutable; tanggal barunya dibuang
   - [ ] Melempar error
   > Berikan hasilnya: `date = date.plusDays(1)`.
4. Apa penyebab sebagian besar kebocoran memori di Java?
   - [ ] Lupa free()
   - [x] Referensi yang tersimpan tanpa sengaja, seperti cache yang terus membesar
   - [ ] Memakai record
   > Objek yang terjangkau tidak pernah dikumpulkan.
<!-- /quiz -->
