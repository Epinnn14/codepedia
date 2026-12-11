---
title: Operator dan ekspresi
level: beginner
minutes: 15
summary: Aritmetika dan pembagian bilangan bulat, % dan Math, perbandingan dengan == versus equals, operator logika, operator ternary, dan penugasan gabungan.
---

## Aritmetika

`+ - * / %` bekerja seperti biasa. Ketika kedua sisi bilangan bulat, `/` membagi sebagai bilangan bulat (pecahannya dibuang) dan `%` menghasilkan sisa bagi, yang mengikuti tanda sisi kiri; `Math.floorMod` selalu menghasilkan sisa tidak negatif untuk pembagi positif. Jadikan salah satu sisi `double` untuk mendapat pecahan. `Math` punya `pow`, `sqrt`, `abs`, `max`, `round`, dan lainnya.

```java run
public class Main {
    public static void main(String[] args) {
        int a = 17, b = 5;
        System.out.println((a + b) + " " + (a - b) + " " + (a * b) + " " + (a / b) + " " + (a % b));
        System.out.println((double) a / b + " " + (-17 / 5) + " " + (-17 % 5) + " " + Math.floorMod(-17, 5));
        System.out.println(Math.pow(2, 10) + " " + Math.sqrt(2) + " " + Math.abs(-4) + " " + Math.max(3, 9));
        System.out.println(0.1 + 0.2);
    }
}
```
```output
22 12 85 3 2
3.4 -3 -2 3
1024.0 1.4142135623730951 4 9
0.30000000000000004
```

Bilangan floating-point adalah pendekatan biner, sehingga `0.1 + 0.2` tidak persis `0.3`. Untuk uang, pakai satuan utuh (rupiah, sen) dalam `long`, atau `BigDecimal`.

## Perbandingan: == dan equals

`== != < <= > >=` membandingkan primitif berdasarkan nilainya. Untuk objek, `==` bertanya "apakah ini **objek yang sama**?", bukan "isinya sama". Bandingkan string dan objek lain dengan `.equals(…)`. Ini salah satu bug Java yang paling umum.

```java run
public class Main {
    public static void main(String[] args) {
        String a = "java";
        String b = new String("java");
        System.out.println(a == b);
        System.out.println(a.equals(b));
        System.out.println("Java".equalsIgnoreCase(a));
        System.out.println("apple".compareTo("banana") < 0);
        int score = 72;
        System.out.println(score >= 70 && score <= 100);
    }
}
```
```output
false
true
true
true
true
```

`compareTo` mengembalikan angka negatif, nol, atau positif, konvensi yang sama dengan yang dipakai untuk mengurutkan.

## Logika dan operator ternary

`&&` dan `||` hanya menghitung sisi kanan jika perlu (**short-circuit**), sehingga `s != null && s.isEmpty()` aman. `!` adalah negasi. `kondisi ? a : b` memilih satu dari dua nilai dalam sebuah ekspresi.

```java run
public class Main {
    public static void main(String[] args) {
        String nickname = null;
        boolean hasNick = nickname != null && !nickname.isEmpty();
        System.out.println(hasNick);

        int items = 1;
        String label = items == 1 ? "item" : "items";
        System.out.println(items + " " + label);

        int age = 20;
        System.out.println(age >= 18 ? "adult" : "minor");
    }
}
```
```output
false
1 item
adult
```

## Penugasan gabungan dan increment

`+=`, `-=`, `*=`, `/=`, dan `%=` memperbarui variabel di tempat. `x++` menaikkan `x` setelah nilainya dipakai, `++x` sebelumnya. Tulis di barisnya sendiri agar tidak membingungkan.

```java run
public class Main {
    public static void main(String[] args) {
        int total = 10;
        total += 5;
        total *= 2;
        total -= 1;
        System.out.println(total);

        int i = 5;
        int a = i++; // a gets 5, then i becomes 6
        int b = ++i; // i becomes 7, then b gets 7
        System.out.println(a + " " + b + " " + i);
    }
}
```
```output
29
5 7 7
```

<!-- quiz -->
1. Berapa `7 / 2` jika keduanya `int`?
   - [ ] `3.5`
   - [x] `3`
   - [ ] `4`
   > Pembagian bilangan bulat membuang pecahannya.
2. Bagaimana membandingkan isi dua string?
   - [ ] `a == b`
   - [x] `a.equals(b)`
   - [ ] `a = b`
   > `==` membandingkan identitas objek.
3. Mengapa `s != null && s.isEmpty()` aman ketika `s` bernilai null?
   - [x] `&&` berhenti setelah sisi kiri bernilai false
   - [ ] isEmpty menangani null
   - [ ] Tidak aman
   > Evaluasi short-circuit melewati sisi kanan.
4. Berapa `Math.floorMod(-7, 3)`?
   - [ ] `-1`
   - [x] `2`
   - [ ] `1`
   > `-7 % 3` akan menghasilkan -1.
<!-- /quiz -->
