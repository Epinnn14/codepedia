---
title: Fungsi
level: beginner
minutes: 25
summary: Method static, parameter dan tipe kembali, overloading, varargs, pass-by-value untuk primitif dan referensi, rekursi, dan lambda sebagai nilai.
---

## Method

Java tidak punya fungsi yang berdiri sendiri: setiap fungsi adalah **method** di dalam sebuah class. Method `static` milik class dan dipanggil langsung (`area(2, 3)` di dalam `Main`, `Math.max(…)` dari tempat lain). Setiap parameter punya tipe, dan tipe kembali ditulis sebelum nama; `void` tidak mengembalikan apa pun.

<!-- diagram: call-stack -->

```java run
public class Main {
    static double bmi(double weightKg, double heightM) {
        return weightKg / (heightM * heightM);
    }

    static void printLine(String label, double value) {
        System.out.printf("%-6s %.1f%n", label, value);
    }

    public static void main(String[] args) {
        printLine("BMI", bmi(60, 1.65));
        printLine("BMI", bmi(80, 1.80));
    }
}
```
```output
BMI    22.0
BMI    24.7
```

## Overloading dan varargs

Beberapa method boleh berbagi nama jika daftar parameternya berbeda (**overloading**); Java memilih yang cocok dengan argumennya. Java tidak punya nilai bawaan untuk parameter, jadi overloading adalah cara menyediakan pemanggilan yang lebih pendek. Parameter **varargs** `int... nums` menerima argumen berapa pun sebagai array.

```java run
public class Main {
    static String greet(String name) {
        return greet(name, "Hello");
    }

    static String greet(String name, String greeting) {
        return greeting + ", " + name + "!";
    }

    static int sum(int... nums) {
        int total = 0;
        for (int n : nums) total += n;
        return total;
    }

    public static void main(String[] args) {
        System.out.println(greet("Sari") + " " + greet("Budi", "Hi"));
        System.out.println(sum() + " " + sum(1, 2) + " " + sum(new int[] {5000, 12500, 2500}));
    }
}
```
```output
Hello, Sari! Hi, Budi!
0 3 20000
```

## Java mengoper salinan

Argumen selalu dioper **berdasarkan nilai**. Untuk primitif, artinya method menerima salinan angkanya. Untuk objek, ia menerima salinan **referensi**-nya: ia bisa mengubah objek yang ditunjuk referensi itu, tetapi memberi nilai baru ke parameter tidak memengaruhi pemanggil.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    static void doubleIt(int n) {
        n *= 2;
    }

    static void addItem(List<String> list) {
        list.add("rice");          // changes the shared list
        list = new ArrayList<>();   // only changes the local copy of the reference
        list.add("ignored");
    }

    public static void main(String[] args) {
        int x = 5;
        doubleIt(x);
        List<String> cart = new ArrayList<>(List.of("tea"));
        addItem(cart);
        System.out.println(x + " " + cart);
    }
}
```
```output
5 [tea, rice]
```

## Rekursi

Sebuah method boleh memanggil dirinya sendiri. Setiap pemanggilan punya parameternya sendiri di call stack; **base case** menghentikan rekursinya. Rekursi yang sangat dalam membuat stack meluap (`StackOverflowError`), jadi loop lebih disukai untuk barisan yang panjang.

```java run
public class Main {
    static long factorial(int n) {
        return n <= 1 ? 1 : n * factorial(n - 1);
    }

    static int digitSum(int n) {
        if (n < 10) return n;
        return n % 10 + digitSum(n / 10);
    }

    public static void main(String[] args) {
        System.out.println(factorial(5) + " " + factorial(20) + " " + digitSum(98765));
    }
}
```
```output
120 2432902008176640000 35
```

## Lambda: fungsi sebagai nilai

**Lambda** `(a, b) -> a + b` adalah fungsi pendek yang bisa disimpan dan dioper ke mana-mana. Tipenya adalah **functional interface**, interface dengan satu method, seperti `Function<T, R>`, `BiFunction`, `Predicate<T>`, `Supplier<T>`, atau `Runnable`. **Method reference** seperti `String::toUpperCase` adalah lambda yang ditulis sebagai nama.

```java run
import java.util.function.*;

public class Main {
    static int applyTwice(IntUnaryOperator f, int x) {
        return f.applyAsInt(f.applyAsInt(x));
    }

    public static void main(String[] args) {
        Function<String, String> shout = s -> s.toUpperCase() + "!";
        BiFunction<Integer, Integer, Integer> add = Integer::sum;
        Predicate<String> isLong = s -> s.length() > 5;
        System.out.println(shout.apply("hai") + " " + add.apply(2, 3) + " " + isLong.test("banana"));
        System.out.println(applyTwice(n -> n * 3, 2));

        int[] counter = {0};
        Runnable tick = () -> counter[0]++;
        tick.run();
        tick.run();
        System.out.println(counter[0]);
    }
}
```
```output
HAI! 5 true
18
2
```

Lambda hanya bisa membaca variabel lokal yang **effectively final** (tidak pernah diberi nilai baru). Array satu elemen adalah trik umum untuk menyimpan penghitung yang bisa diubah lambda; field kecil di sebuah class adalah alternatif yang lebih rapi.

<!-- quiz -->
1. Bagaimana memberi method Java parameter "opsional"?
   - [ ] `int x = 5` di daftar parameter
   - [x] Overload method-nya dengan parameter yang lebih sedikit
   - [ ] Pakai `?`
   > Java tidak punya nilai bawaan untuk parameter.
2. Sebuah method memberi parameter `List`-nya list baru. Apakah pemanggil melihatnya?
   - [ ] Ya
   - [x] Tidak, hanya salinan lokal referensinya yang berubah
   - [ ] Hanya untuk ArrayList
   > Mengubah isi list-nya akan terlihat.
3. Apa yang menghentikan method rekursif?
   - [x] Base case
   - [ ] Garbage collector
   - [ ] Timeout
   > Tanpanya stack akan meluap.
4. Apa itu `Predicate<String>`?
   - [x] Fungsi dari String ke boolean
   - [ ] List berisi string
   - [ ] Pola string
   > Panggil dengan `test(nilai)`.
<!-- /quiz -->
