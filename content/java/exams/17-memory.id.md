---
title: Ujian: Memori, referensi, dan mutabilitas
---

<!-- quiz -->
1. Apa yang disalin `List<String> b = a;`?
   - [ ] List-nya
   - [x] Hanya referensinya
   - [ ] Setiap string
   > Kedua nama kini merujuk satu list.
2. Mengapa menyalin list yang dioper ke constructor?
   - [x] Agar pemanggil tidak bisa mengubah keadaan objek kemudian
   - [ ] Agar cepat
   - [ ] List tidak bisa disimpan
   > Inilah salinan defensif.
3. Apa yang salah dengan `date.plusDays(1);` sendirian?
   - [ ] Tidak ada
   - [x] Tanggal barunya dibuang; LocalDate immutable
   - [ ] Melempar error
   > Berikan hasilnya.
<!-- /quiz -->

<!-- task -->
## Pembaruan imutabel

Sebuah todo adalah `record Todo(int id, String title, boolean done)`. Baris pertama mendaftar judul yang dipisah `;` (id mulai 1). Setiap baris berikutnya berisi `done <id>`, `rename <id> <judul…>`, atau `remove <id>`; terapkan masing-masing dengan membangun list **baru** (id yang tidak dikenal tidak mengubah apa pun). Cetak list asli dan list akhirnya, satu todo per baris sebagai `id judul [x]` atau `id judul [ ]`, dengan baris `===` di antaranya.

```java starter
import java.util.*;

public class Main {
    record Todo(int id, String title, boolean done) {}

    static List<Todo> apply(List<Todo> todos, String command) {
        // tulis kodemu di sini
        return todos;
    }

    static void print(List<Todo> todos) {
        for (Todo t : todos) System.out.println(t.id() + " " + t.title() + (t.done() ? " [x]" : " [ ]"));
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Todo> original = new ArrayList<>();
        String[] titles = in.nextLine().split(";");
        for (int i = 0; i < titles.length; i++) original.add(new Todo(i + 1, titles[i], false));
        List<Todo> todos = List.copyOf(original);
        while (in.hasNextLine()) todos = apply(todos, in.nextLine());
        print(original);
        System.out.println("===");
        print(todos);
    }
}
```

```java solution
import java.util.*;

public class Main {
    record Todo(int id, String title, boolean done) {}

    static List<Todo> apply(List<Todo> todos, String command) {
        String[] p = command.split(" ", 3);
        int id = Integer.parseInt(p[1]);
        return switch (p[0]) {
            case "done" -> todos.stream().map(t -> t.id() == id ? new Todo(id, t.title(), true) : t).toList();
            case "rename" -> todos.stream().map(t -> t.id() == id ? new Todo(id, p[2], t.done()) : t).toList();
            case "remove" -> todos.stream().filter(t -> t.id() != id).toList();
            default -> todos;
        };
    }

    static void print(List<Todo> todos) {
        for (Todo t : todos) System.out.println(t.id() + " " + t.title() + (t.done() ? " [x]" : " [ ]"));
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Todo> original = new ArrayList<>();
        String[] titles = in.nextLine().split(";");
        for (int i = 0; i < titles.length; i++) original.add(new Todo(i + 1, titles[i], false));
        List<Todo> todos = List.copyOf(original);
        while (in.hasNextLine()) todos = apply(todos, in.nextLine());
        print(original);
        System.out.println("===");
        print(todos);
    }
}
```

```tests
in:
Buy rice;Call grandma
done 2
rename 1 Buy rice and eggs
out:
1 Buy rice [ ]
2 Call grandma [ ]
===
1 Buy rice and eggs [ ]
2 Call grandma [x]
---
in:
a;b;c
remove 2
done 3
out:
1 a [ ]
2 b [ ]
3 c [ ]
===
1 a [ ]
3 c [x]
---
in:
x
done 9
remove 7
out:
1 x [ ]
===
1 x [ ]
```

<!-- explain -->
**Teori.** Record tidak bisa diubah, jadi "mengubah" sebuah todo berarti membuat yang baru; stream dengan `map` dan `filter` membangun list baru dan membiarkan input tidak tersentuh. Itulah sebabnya mencetak `original` di akhir tetap menampilkan keadaan pertama.

**Praktik.** `split(" ", 3)` menyimpan sisa perintah rename (yang mungkin berisi spasi) sebagai satu potong. Todo yang tidak berubah dipakai ulang apa adanya, sehingga pembaruan tetap murah.
<!-- /task -->

<!-- task -->
## Tim yang defensif

Implementasikan `class Team` yang menyalin list yang diberikan ke constructor-nya, memperlihatkan anggota hanya lewat tampilan `members()` yang tidak bisa diubah, dan punya `add(String)`. Program membangun tim dari baris pertama, lalu mengubah list aslinya dengan nama di baris kedua, lalu mencoba menambah `Eve` lewat `members()`. Cetak timnya, `blocked` atau `allowed`, dan timnya lagi setelah `team.add("Zed")`.

```java starter
import java.util.*;

public class Main {
    static class Team {
        // tulis kodemu di sini
        Team(List<String> names) {}
        List<String> members() { return new ArrayList<>(); }
        void add(String name) {}
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<String> names = new ArrayList<>(Arrays.asList(in.nextLine().split(" ")));
        Team team = new Team(names);
        names.addAll(Arrays.asList(in.nextLine().split(" ")));
        System.out.println(team.members());
        try {
            team.members().add("Eve");
            System.out.println("allowed");
        } catch (UnsupportedOperationException e) {
            System.out.println("blocked");
        }
        team.add("Zed");
        System.out.println(team.members());
    }
}
```

```java solution
import java.util.*;

public class Main {
    static class Team {
        private final List<String> members;
        Team(List<String> names) { members = new ArrayList<>(names); }
        List<String> members() { return Collections.unmodifiableList(members); }
        void add(String name) { members.add(name); }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<String> names = new ArrayList<>(Arrays.asList(in.nextLine().split(" ")));
        Team team = new Team(names);
        names.addAll(Arrays.asList(in.nextLine().split(" ")));
        System.out.println(team.members());
        try {
            team.members().add("Eve");
            System.out.println("allowed");
        } catch (UnsupportedOperationException e) {
            System.out.println("blocked");
        }
        team.add("Zed");
        System.out.println(team.members());
    }
}
```

```tests
in:
Ana Budi
Mallory
out:
[Ana, Budi]
blocked
[Ana, Budi, Zed]
---
in:
X
Y Z
out:
[X]
blocked
[X, Zed]
---
in:
A B C
D
out:
[A, B, C]
blocked
[A, B, C, Zed]
```

<!-- explain -->
**Teori.** Menyimpan list milik pemanggil secara langsung berarti berbagi list itu (aliasing), sehingga perubahan dari luar class kemudian ikut masuk. Menyalin saat masuk dan mengembalikan `Collections.unmodifiableList` saat keluar menjaga keadaan tim tetap di bawah kendalinya sendiri.

**Praktik.** Tampilan itu tetap mencerminkan perubahan berikutnya yang dibuat lewat `add`, karena ia membungkus list privat yang sama; hanya perubahan lewat tampilannya yang diblokir.
<!-- /task -->
