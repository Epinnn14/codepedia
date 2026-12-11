---
title: Percabangan
level: beginner
minutes: 25
summary: if, else if, dan else, pernyataan switch klasik, switch expression dengan panah dan yield, serta pattern matching dengan instanceof dan switch.
---

## if dan else

Kondisinya harus `boolean` di dalam tanda kurung. Kurung kurawal boleh dihilangkan untuk satu pernyataan, tetapi selalu menuliskannya menghindari bug klasik ketika baris kedua ditambahkan kemudian.

```java run
public class Main {
    static String grade(int score) {
        if (score >= 85) {
            return "A";
        } else if (score >= 70) {
            return "B";
        } else if (score >= 55) {
            return "C";
        }
        return "D";
    }

    public static void main(String[] args) {
        for (int s : new int[] {92, 70, 54}) {
            System.out.println(s + " " + grade(s));
        }
    }
}
```
```output
92 A
70 B
54 D
```

## Pernyataan switch

`switch` klasik melompat ke `case` yang cocok dan berjalan **sampai `break`**; lupa menulis `break` membuat eksekusi "jatuh" ke case berikutnya. Ia bekerja dengan bilangan bulat, `char`, string, dan enum.

```java run
public class Main {
    public static void main(String[] args) {
        String day = "Saturday";
        switch (day) {
            case "Saturday":
            case "Sunday":
                System.out.println("weekend");
                break;
            case "Friday":
                System.out.println("almost weekend");
                // no break: falls through!
            default:
                System.out.println("weekday");
        }
        day = "Friday";
        switch (day) {
            case "Friday":
                System.out.println("almost weekend");
            default:
                System.out.println("weekday");
        }
    }
}
```
```output
weekend
almost weekend
weekday
```

## Switch expression

Java modern (14+) menambahkan bentuk **panah**: `case A, B -> nilai`. Tidak ada fall-through, dan `switch` bisa **menghasilkan nilai**. Ketika sebuah case butuh beberapa pernyataan, pakai blok yang diakhiri `yield nilai`. Untuk enum dan tipe sealed, compiler memeriksa bahwa setiap case tercakup.

```java run
public class Main {
    enum Day { MON, TUE, WED, THU, FRI, SAT, SUN }

    static String kind(Day d) {
        return switch (d) {
            case SAT, SUN -> "weekend";
            case FRI -> "almost weekend";
            default -> "weekday";
        };
    }

    static int shippingCost(String zone, double kg) {
        return switch (zone) {
            case "local" -> 10_000;
            case "island" -> {
                int base = 25_000;
                yield kg > 5 ? base + 15_000 : base;
            }
            default -> 50_000;
        };
    }

    public static void main(String[] args) {
        System.out.println(kind(Day.SUN) + ", " + kind(Day.FRI) + ", " + kind(Day.TUE));
        System.out.println(shippingCost("local", 2) + " " + shippingCost("island", 8) + " " + shippingCost("abroad", 1));
    }
}
```
```output
weekend, almost weekend, weekday
10000 40000 50000
```

## Pattern matching

`obj instanceof String s` menguji tipe **sekaligus** mengikat variabel bertipe itu dalam satu langkah. `switch` juga bisa mencocokkan tipe (Java 21): setiap `case Tipe nama ->` menangani satu jenis nilai, dan `when` menambahkan syarat tambahan.

```java run
public class Main {
    static String describe(Object value) {
        return switch (value) {
            case null -> "nothing";
            case Integer i when i < 0 -> "negative number " + i;
            case Integer i -> "number " + i;
            case String s -> "text \"" + s + "\" of length " + s.length();
            case int[] arr -> "array of " + arr.length;
            default -> "something else";
        };
    }

    public static void main(String[] args) {
        Object[] values = {42, -3, "hai", new int[] {1, 2}, 3.5, null};
        for (Object v : values) System.out.println(describe(v));

        Object o = "Java";
        if (o instanceof String s && s.length() > 3) {
            System.out.println(s.toUpperCase());
        }
    }
}
```
```output
number 42
negative number -3
text "hai" of length 3
array of 2
something else
nothing
JAVA
```

<!-- quiz -->
1. Apa yang terjadi di `switch` klasik tanpa `break`?
   - [ ] Error kompilasi
   - [x] Eksekusi jatuh ke case berikutnya
   - [ ] Switch-nya diulang
   > Case panah tidak pernah jatuh ke case berikutnya.
2. Bagaimana blok di dalam switch expression mengembalikan nilainya?
   - [ ] `return value`
   - [x] `yield value`
   - [ ] `break value`
   > `return` akan keluar dari seluruh method.
3. Apa yang kamu dapat dari `if (o instanceof String s)`?
   - [ ] Salinan o
   - [x] Variabel `s` bertipe String ketika ujiannya benar
   - [ ] String baru
   > Tidak perlu cast terpisah.
4. Apa yang dilakukan `case Integer i when i < 0 ->`?
   - [x] Hanya mencocokkan bilangan bulat negatif
   - [ ] Mencocokkan bilangan bulat apa pun
   - [ ] Bukan Java yang sah
   > `when` menambahkan syarat penjaga.
<!-- /quiz -->
