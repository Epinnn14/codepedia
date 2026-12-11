---
title: Input dan output
level: beginner
minutes: 20
summary: printf dan String.format, membaca input dengan Scanner dan BufferedReader, membaca sampai input habis, dan menangani angka yang salah.
---

## Output

`System.out.println` mencetak satu baris; `System.out.printf` mencetak teks terformat dengan specifier yang sama seperti `String.format` (`%-10s`, `%8d`, `%.2f`, `%,d`). `System.err` adalah aliran error untuk pesan diagnostik.

```java run
public class Main {
    public static void main(String[] args) {
        String[] names = {"Coffee", "Croissant", "Water"};
        int[] prices = {18000, 22500, 5000};
        int total = 0;
        for (int i = 0; i < names.length; i++) {
            System.out.printf("%-10s%,10d%n", names[i], prices[i]);
            total += prices[i];
        }
        System.out.printf("%-10s%,10d%n", "Total", total);
    }
}
```
```output
Coffee        18,000
Croissant     22,500
Water          5,000
Total         45,500
```

## Membaca dengan Scanner

`Scanner` membungkus sebuah sumber input (di sini `System.in`, kotak di bawah editor) dan membacanya sepotong demi sepotong: `nextLine()` membaca satu baris utuh, `next()` satu kata, `nextInt()` dan `nextDouble()` sebuah angka. `hasNextLine()` dan `hasNextInt()` bertanya apakah masih ada input, begitulah cara membaca sampai input habis.

```java run stdin="Sari Dewi\n24\n4 8 15\n16 23\n"
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("Your name? ");
        String name = in.nextLine();
        System.out.print("Your age? ");
        int age = in.nextInt();
        System.out.println();
        System.out.println("Hi " + name + ", next year you will be " + (age + 1));

        int sum = 0, count = 0;
        while (in.hasNextInt()) {
            sum += in.nextInt();
            count++;
        }
        System.out.println(count + " more numbers, sum " + sum);
    }
}
```
```output
Your name? Your age? 
Hi Sari Dewi, next year you will be 25
5 more numbers, sum 66
```

Jebakan klasik: setelah `nextInt()`, sisa baris itu (karakter baris barunya) masih menunggu, sehingga `nextLine()` berikutnya mengembalikan string kosong. Baca semuanya dengan `nextLine()` lalu konversi, atau panggil `nextLine()` tambahan untuk melewati sisa barisnya.

## Membaca baris dengan BufferedReader

Untuk pemrosesan baris demi baris, `BufferedReader.readLine()` cepat dan sederhana: ia mengembalikan `null` di akhir input. Ia bisa melempar `IOException`, jadi `main` menyatakan `throws IOException` (pelajaran 13).

```java run stdin="hello world\n\nJava is  fun\n"
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class Main {
    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String line;
        int lineNo = 0;
        while ((line = in.readLine()) != null) {
            lineNo++;
            String[] words = line.isBlank() ? new String[0] : line.strip().split("\\s+");
            System.out.printf("%d: %s (%d words)%n", lineNo, line.toUpperCase(), words.length);
        }
    }
}
```
```output
1: HELLO WORLD (2 words)
2:  (0 words)
3: JAVA IS  FUN (3 words)
```

## Menangani angka yang salah

`Integer.parseInt` melempar `NumberFormatException` ketika teksnya bukan angka. Tangkap untuk melaporkan masalahnya lalu lanjut ke baris berikutnya.

```java run stdin="Sari 85 92 78\nBudi 70 x\nCici 100\n"
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String[] parts = in.nextLine().strip().split("\\s+");
            String name = parts[0];
            try {
                int total = 0;
                for (int i = 1; i < parts.length; i++) total += Integer.parseInt(parts[i]);
                System.out.printf("%s: %.1f%n", name, (double) total / (parts.length - 1));
            } catch (NumberFormatException e) {
                System.err.println("skipping " + name + ": not all scores are numbers");
            }
        }
    }
}
```
```output
Sari: 85.0
Cici: 100.0
skipping Budi: not all scores are numbers
```

<!-- quiz -->
1. Mana yang membaca satu baris utuh dari Scanner?
   - [ ] `next()`
   - [x] `nextLine()`
   - [ ] `nextInt()`
   > `next()` membaca satu kata.
2. Apa yang dikembalikan `readLine()` di akhir input?
   - [ ] `""`
   - [x] `null`
   - [ ] Melempar error
   > Ulang dengan `while ((line = in.readLine()) != null)`.
3. Mengapa `nextLine()` bisa mengembalikan "" tepat setelah `nextInt()`?
   - [ ] Bug di Java
   - [x] Sisa baris dari angka itu masih menunggu
   - [ ] Input kosong
   > Lewati dengan nextLine() tambahan.
4. Apa yang dilakukan `%,d`?
   - [ ] Mencetak koma
   - [x] Mengelompokkan ribuan
   - [ ] Membulatkan
   > `%,d` dari 1250000 mencetak 1,250,000.
<!-- /quiz -->
