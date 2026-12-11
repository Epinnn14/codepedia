---
title: String dan teks
level: beginner
minutes: 20
summary: String yang tidak bisa diubah, method String yang paling berguna, StringBuilder untuk membangun teks, String.format dan formatted, text block, dan char.
---

## String tidak bisa diubah

`String` tidak pernah berubah: method seperti `toUpperCase` mengembalikan string **baru**. Karakter diindeks mulai 0 dengan `charAt`, dan `length()` menghitung unit UTF-16 (emoji memakai dua).

```java run
public class Main {
    public static void main(String[] args) {
        String name = "Sari";
        String loud = name.toUpperCase();
        System.out.println(name + " " + loud + " " + name.length());
        System.out.println(name.charAt(0) + " " + name.charAt(name.length() - 1));
        System.out.println(name.indexOf('r') + " " + name.contains("ar") + " " + name.isEmpty());
    }
}
```
```output
Sari SARI 4
S i
2 true false
```

## Method yang berguna

| Method | Fungsinya |
| --- | --- |
| `trim()`, `strip()` | membuang spasi di sekeliling (`strip` juga menangani spasi Unicode) |
| `toUpperCase()`, `toLowerCase()` | mengubah huruf besar kecil |
| `contains`, `startsWith`, `endsWith` | menguji keberadaan teks |
| `indexOf(s)` | posisi, atau -1 |
| `substring(start, end)` | sebagian string |
| `split(regex)`, `String.join(sep, bagian)` | teks menjadi array dan sebaliknya |
| `replace(a, b)` | mengganti teks |
| `repeat(n)`, `isBlank()` | mengulang teks; menguji apakah isinya hanya spasi |

```java run
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        String raw = "  Nasi Goreng, Mie Ayam, Sate  ";
        String[] menu = raw.strip().split(", ");
        System.out.println(Arrays.toString(menu) + " " + menu.length);
        System.out.println(String.join(" | ", menu));
        System.out.println(raw.strip().substring(0, 4) + " " + menu[2].startsWith("Sa"));
        System.out.println("a-b-c".replace("-", "/") + " " + "ab".repeat(3) + " " + "   ".isBlank());
        System.out.println(Arrays.toString("a  b   c".split("\\s+")));
    }
}
```
```output
[Nasi Goreng, Mie Ayam, Sate] 3
Nasi Goreng | Mie Ayam | Sate
Nasi true
a/b/c ababab true
[a, b, c]
```

`split` menerima **regular expression**: `"\\s+"` (ditulis dengan dua backslash di kode Java) berarti "satu spasi atau lebih", sehingga tidak ada potongan kosong di antara spasi berulang.

## Membangun string: StringBuilder

Menggabungkan dengan `+` di dalam loop membuat string baru setiap kali. `StringBuilder` mengumpulkan potongan dengan efisien lalu mengubahnya menjadi string di akhir dengan `toString()`.

```java run
public class Main {
    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= 3; i++) {
            sb.append("row ").append(i).append(';');
        }
        sb.append(" done");
        System.out.println(sb.toString());
        System.out.println(new StringBuilder("stressed").reverse());
    }
}
```
```output
row 1;row 2;row 3; done
desserts
```

## Memformat

`String.format(pola, nilai…)` (atau `pola.formatted(nilai…)`) membangun teks dari **format specifier**: `%s` nilai apa pun, `%d` bilangan bulat, `%.2f` dua desimal, `%,d` pemisah ribuan, `%-10s` rata kiri dalam 10 karakter. `System.out.printf` langsung mencetak teks terformat; akhiri dengan `\n`.

```java run
public class Main {
    public static void main(String[] args) {
        String line = String.format("%-8s|%10.2f|%,d", "tea", 4500.5, 1250000);
        System.out.println(line);
        System.out.println("%s scored %d%%".formatted("Ana", 92));
        System.out.printf("%05d %s%n", 42, true);

        String json = """
            {
              "name": "Sari",
              "age": 24
            }
            """;
        System.out.print(json);
    }
}
```
```output
tea     |   4500.50|1,250,000
Ana scored 92%
00042 true
{
  "name": "Sari",
  "age": 24
}
```

**Text block** bertanda kutip tiga mempertahankan baris baru dan membuang indentasi yang sama, berguna untuk JSON, SQL, dan HTML di dalam kode.

## Karakter

`char` adalah satu unit UTF-16 dalam tanda kutip tunggal. `Character` punya helper seperti `isDigit`, `isLetter`, dan `toUpperCase`. `toCharArray()` dan `chars()` memungkinkanmu menelusuri sebuah string.

```java run
public class Main {
    public static void main(String[] args) {
        String text = "Room 12B, floor 3";
        int digits = 0, letters = 0;
        for (char c : text.toCharArray()) {
            if (Character.isDigit(c)) digits++;
            else if (Character.isLetter(c)) letters++;
        }
        System.out.println(digits + " digits, " + letters + " letters");
        System.out.println(text.chars().filter(Character::isUpperCase).count() + " capitals");
        char next = (char) ('a' + 1);
        System.out.println(next + " " + (int) 'A');
    }
}
```
```output
3 digits, 10 letters
2 capitals
b 65
```

<!-- quiz -->
1. Apa yang dilakukan `"java".toUpperCase()` terhadap string aslinya?
   - [ ] Mengubahnya
   - [x] Tidak ada; ia mengembalikan string baru
   - [ ] Menghapusnya
   > String tidak bisa diubah.
2. Mengapa memakai StringBuilder di dalam loop?
   - [ ] `+` tidak bekerja di loop
   - [x] Ia menghindari pembuatan string baru di setiap penambahan
   - [ ] Ia mengurutkan teks
   > Panggil `toString()` di akhir.
3. Apa hasil `"%,d".formatted(1250000)`?
   - [ ] `1250000`
   - [x] `1,250,000`
   - [ ] `1.25M`
   > Flag koma mengelompokkan ribuan.
4. Apa yang diterima `split` sebagai argumen?
   - [ ] Hanya satu karakter
   - [x] Regular expression
   - [ ] Sebuah angka
   > `"\\s+"` memecah di rangkaian spasi.
<!-- /quiz -->
