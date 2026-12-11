---
title: File dan format data
level: intermediate
minutes: 25
summary: Membaca dan menulis file dengan java.nio.file, menangani IOException, memproses teks lewat interface Reader, mengurai CSV, dan JSON dengan pustaka.
---

## File dengan java.nio.file

`Files` dan `Path` adalah API file yang modern. `Files.readString` dan `Files.writeString` menangani file teks kecil dalam satu pemanggilan; `Files.readAllLines` mengembalikan `List<String>`; `Files.lines` mengalirkan file besar secara malas. Semuanya melempar `IOException`. Build browser di halaman ini tidak punya sistem file, jadi kode ini untuk dibaca; sisa pelajaran berjalan di sini.

```java
import java.io.IOException;
import java.nio.file.*;
import java.util.List;
import java.util.stream.Stream;

public class Main {
    public static void main(String[] args) throws IOException {
        Path notes = Path.of("notes.txt");
        Files.writeString(notes, "first line\nsecond line\n");
        Files.writeString(notes, "third line\n", StandardOpenOption.APPEND);

        List<String> lines = Files.readAllLines(notes);
        System.out.println(lines.size() + " lines, first: " + lines.get(0));

        try (Stream<String> stream = Files.lines(notes)) {
            stream.filter(l -> l.contains("second")).forEach(System.out::println);
        }

        try {
            Files.readString(Path.of("missing.txt"));
        } catch (NoSuchFileException e) {
            System.out.println("no such file: " + e.getMessage());
        }
    }
}
```

`Files.lines` wajib ditutup (di sini lewat try-with-resources) karena ia menjaga file tetap terbuka selama stream dipakai.

## Reader: satu interface untuk setiap sumber

`BufferedReader` membaca baris dari `Reader` apa pun: file (`Files.newBufferedReader`), standard input, aliran jaringan, atau `StringReader` di tes. Tulis kode pengolahanmu terhadap `BufferedReader` atau `Reader` dan ia bekerja untuk semuanya.

```java run stdin="one two\nthree\n"
import java.io.*;

public class Main {
    static int[] count(BufferedReader in) throws IOException {
        int lines = 0, words = 0;
        String line;
        while ((line = in.readLine()) != null) {
            lines++;
            if (!line.isBlank()) words += line.strip().split("\\s+").length;
        }
        return new int[] {lines, words};
    }

    public static void main(String[] args) throws IOException {
        int[] fromText = count(new BufferedReader(new StringReader("Java is simple\nand Java is fast\n")));
        int[] fromInput = count(new BufferedReader(new InputStreamReader(System.in)));
        System.out.println(fromText[0] + " lines, " + fromText[1] + " words");
        System.out.println(fromInput[0] + " lines, " + fromInput[1] + " words");
    }
}
```
```output
2 lines, 7 words
2 lines, 3 words
```

## CSV

Untuk CSV sederhana (tanpa koma di dalam tanda kutip), pecah setiap baris lalu konversi field-nya, sambil melaporkan baris yang salah beserta nomor barisnya. Field berkutip yang berisi koma butuh parser sungguhan seperti Apache Commons CSV atau OpenCSV.

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    record Sale(String date, String item, int qty, int price) {
        int total() { return qty * price; }
    }

    public static void main(String[] args) {
        String csv = """
            date,item,qty,price
            2026-08-01,tea,3,5000
            2026-08-01,cake,1,18000
            2026-08-02,tea,two,5000
            2026-08-02,rice,2,12000
            """;
        List<Sale> sales = new ArrayList<>();
        String[] lines = csv.strip().split("\n");
        for (int i = 1; i < lines.length; i++) {
            String[] f = lines[i].split(",");
            try {
                sales.add(new Sale(f[0], f[1], Integer.parseInt(f[2]), Integer.parseInt(f[3])));
            } catch (NumberFormatException e) {
                System.out.println("line " + (i + 1) + ": bad number in " + lines[i]);
            }
        }
        int revenue = sales.stream().mapToInt(Sale::total).sum();
        System.out.printf("%d rows, revenue %,d%n", sales.size(), revenue);
    }
}
```
```output
line 4: bad number in 2026-08-02,tea,two,5000
3 rows, revenue 57,000
```

## JSON

JDK tidak punya parser JSON. Pustaka yang biasa dipakai adalah **Jackson** dan **Gson**: keduanya memetakan objek JSON ke class dan record milikmu secara otomatis. Begini tampilannya dengan Jackson (ia butuh dependensi `jackson-databind`, jadi tidak bisa berjalan di halaman ini):

```java
import com.fasterxml.jackson.databind.ObjectMapper;
import java.util.List;

public class Main {
    record Book(String title, int year, List<String> tags) {}

    public static void main(String[] args) throws Exception {
        ObjectMapper json = new ObjectMapper();
        String text = json.writeValueAsString(new Book("Laskar Pelangi", 2005, List.of("novel")));
        System.out.println(text); // {"title":"Laskar Pelangi","year":2005,"tags":["novel"]}

        Book back = json.readValue(text, Book.class);
        System.out.println(back.title());
    }
}
```

Menghasilkan JSON sederhana dengan tangan bisa dilakukan dengan `String.format` dan escaping, yang dilatih di ujian; mengurainya dengan tangan rawan kesalahan, jadi pakai pustaka untuk itu.

<!-- quiz -->
1. Apa yang dilempar `Files.readString` dan `Files.writeString`?
   - [ ] Tidak ada
   - [x] IOException (checked)
   - [ ] NullPointerException
   > Pemanggil wajib menangkap atau menyatakannya.
2. Mengapa menutup stream dari `Files.lines`?
   - [x] Ia menjaga file tetap terbuka selama dipakai
   - [ ] Ia menghapus file
   - [ ] Opsional
   > Pakai try-with-resources.
3. Bagaimana menguji kode yang membaca BufferedReader tanpa file?
   - [ ] Tidak mungkin
   - [x] Bungkus sebuah `StringReader`
   - [ ] Pakai System.out
   > Reader membuat sumbernya bisa ditukar.
4. Apakah JDK menyertakan parser JSON?
   - [ ] Ya, java.json
   - [x] Tidak; Jackson atau Gson yang biasa dipakai
   - [ ] Hanya di Java 21
   > Keduanya memetakan JSON ke record dan class.
<!-- /quiz -->
