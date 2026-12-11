---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Apa bedanya case switch expression `case A, B -> x` dengan `case A:`?
   - [ ] Tidak ada
   - [x] Tanpa fall-through dan bisa menghasilkan nilai
   - [ ] Lebih lambat
   > Case panah berakhir dengan sendirinya.
2. Apa yang dicocokkan `case Integer i when i > 0 ->`?
   - [x] Integer positif
   - [ ] Integer apa pun
   - [ ] Hanya nol
   > `when` menambahkan penjaga.
3. Di switch klasik, apa yang terjadi tanpa break?
   - [x] Jatuh ke case berikutnya
   - [ ] Error kompilasi
   - [ ] Tidak ada
   > Sumber bug yang umum.
<!-- /quiz -->

<!-- task -->
## Harga tiket

Setiap baris berisi `umur hari` (hari `weekday` atau `weekend`). Di bawah 3 gratis (`0`), 3 sampai 12 harganya 20000, 60 ke atas 25000, selain itu 40000; akhir pekan menambah 10000 untuk tiket yang tidak gratis. Cetak harganya, atau `invalid` untuk umur di bawah 0 atau di atas 130 atau hari yang tidak dikenal. Pakai switch expression untuk harinya.

```java starter
import java.util.Scanner;

public class Main {
    static String price(int age, String day) {
        // tulis kodemu di sini
        return "invalid";
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(price(in.nextInt(), in.next()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String price(int age, String day) {
        int surcharge = switch (day) {
            case "weekday" -> 0;
            case "weekend" -> 10000;
            default -> -1;
        };
        if (age < 0 || age > 130 || surcharge < 0) return "invalid";
        if (age < 3) return "0";
        int base = age <= 12 ? 20000 : age >= 60 ? 25000 : 40000;
        return String.valueOf(base + surcharge);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(price(in.nextInt(), in.next()));
    }
}
```

```tests
in:
2 weekend
out:
0
---
in:
12 weekday
13 weekend
60 weekday
out:
20000
50000
25000
---
in:
30 holiday
-1 weekday
131 weekend
out:
invalid
invalid
invalid
```

<!-- explain -->
**Teori.** Switch expression mengembalikan nilai dari case panah yang cocok; `default` mencakup string lainnya. Ternary berantai memilih harga dasar dalam satu ekspresi, dibaca dari kiri ke kanan.

**Praktik.** Hitung biaya tambahan lebih dulu agar hari yang tidak dikenal bisa ditolak bersama umur yang tidak sah. Tiket gratis kembali sebelum biaya tambahan ditambahkan.
<!-- /task -->

<!-- task -->
## Bangun datar

Setiap baris berisi `circle r`, `rect w h`, atau `triangle b h`. Urai menjadi record dari sealed interface `Shape` lalu hitung luasnya dengan switch pattern matching. Cetak luasnya dengan 2 desimal, atau `unknown shape` untuk lainnya.

```java starter
import java.util.Scanner;

public class Main {
    sealed interface Shape permits Circle, Rect, Triangle {}
    record Circle(double r) implements Shape {}
    record Rect(double w, double h) implements Shape {}
    record Triangle(double b, double h) implements Shape {}

    static Shape parse(String line) {
        String[] p = line.split(" ");
        // tulis kodemu di sini
        return null;
    }

    static double area(Shape s) {
        return 0;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            Shape s = parse(in.nextLine());
            System.out.println(s == null ? "unknown shape" : String.format("%.2f", area(s)));
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    sealed interface Shape permits Circle, Rect, Triangle {}
    record Circle(double r) implements Shape {}
    record Rect(double w, double h) implements Shape {}
    record Triangle(double b, double h) implements Shape {}

    static Shape parse(String line) {
        String[] p = line.split(" ");
        return switch (p[0]) {
            case "circle" -> new Circle(Double.parseDouble(p[1]));
            case "rect" -> new Rect(Double.parseDouble(p[1]), Double.parseDouble(p[2]));
            case "triangle" -> new Triangle(Double.parseDouble(p[1]), Double.parseDouble(p[2]));
            default -> null;
        };
    }

    static double area(Shape s) {
        return switch (s) {
            case Circle c -> Math.PI * c.r() * c.r();
            case Rect r -> r.w() * r.h();
            case Triangle t -> t.b() * t.h() / 2;
        };
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            Shape s = parse(in.nextLine());
            System.out.println(s == null ? "unknown shape" : String.format("%.2f", area(s)));
        }
    }
}
```

```tests
in:
circle 1
out:
3.14
---
in:
rect 2 3
triangle 4 5
out:
6.00
10.00
---
in:
hexagon 2
circle 2
out:
unknown shape
12.57
```

<!-- explain -->
**Teori.** Karena `Shape` bersifat sealed, compiler tahu semua implementasinya, sehingga `switch` di `area` tidak butuh `default` dan akan gagal dikompilasi jika ada case yang terlewat. Setiap case mengikat variabel bertipe untuk membaca field record-nya.

**Praktik.** Urai dengan switch pada kata pertama dan kembalikan `null` untuk nama yang tidak dikenal; pemanggil memeriksa `null` sebelum menghitung luas.
<!-- /task -->
