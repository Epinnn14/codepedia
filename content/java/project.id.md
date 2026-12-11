---
title: Catatan Tugas dalam Java
level: intermediate
minutes: 20
summary: Program daftar tugas lengkap yang memakai sebagian besar isi dua puluh pelajaran, dengan peta dari setiap bagian kode kembali ke pelajarannya.
---

## Apa yang dilakukan program ini

Catatan Tugas adalah daftar tugas yang kamu kendalikan dengan perintah yang diketik. Program membaca satu perintah per baris, mencetak hasilnya, dan menyimpan tugas di memori. Program yang sama ada di setiap bahasa di situs ini, dengan perintah yang sama, sehingga kamu bisa membandingkan cara tiap bahasa memecahkan masalah yang sama.

Perintahnya berbahasa Inggris, seperti kebanyakan program sungguhan:

| Perintah | Fungsinya |
| --- | --- |
| `add Beli beras #rumah !high` | menambah tugas; kata yang diawali `#` adalah tag, `!high` atau `!low` mengatur prioritas |
| `list` atau `list #rumah` | menampilkan tugas, yang belum selesai lebih dulu, lalu menurut prioritas |
| `done 1`, `undo 1` | menandai tugas selesai atau belum selesai |
| `remove 1` | menghapus tugas |
| `find beras` | mencari di judul dan tag |
| `stats` | menghitung tugas menurut status dan tag |
| `export` | mencetak setiap tugas sebagai satu baris JSON |
| `help` | menampilkan daftar perintah |

Baris yang diawali `//` diabaikan, jadi kamu bisa menaruh catatan di input. Kesalahan seperti `done 9` atau perintah yang tidak dikenal mencetak baris `error:` dan program tetap berjalan.

## Cara program disusun

Program dipecah sehingga setiap bagian punya satu tugas:

1. **`Task`** menyimpan satu tugas: field final untuk yang tidak pernah berubah, flag `done` yang bisa diubah, serta method `line()` dan `json()` yang menampilkannya.
2. **`TaskList`** memiliki tugas-tugas dalam `LinkedHashMap` dengan kunci id: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ia mengembalikan nilai atau melempar `TaskException` yang checked.
3. **`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak dengan sebuah `switch`. Hanya di sinilah nama-nama perintah dikenal.
4. **`main()`** membaca standard input dengan `BufferedReader`, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskException` menjadi baris `error:`.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `System.out.println`, komentar Javadoc | [Pengenalan dan program pertama](#/java/intro) |
| map `static final` `PRIORITIES` dan `MARKS`, field `final` | [Variabel, nilai, dan tipe](#/java/variables) |
| `Math.round(100.0 * done / total)`, `&&`, `\|\|`, ternary di `line()` | [Operator dan ekspresi](#/java/operators) |
| `String.format("%3d …")`, `strip`, `split("\\s+")`, `String.join` | [String dan teks](#/java/strings) |
| `BufferedReader.readLine()` sampai `null` | [Input dan output](#/java/input-output) |
| `switch` panah di `run()`, `if`/`else if` di `add` | [Percabangan](#/java/conditionals) |
| enhanced `for` atas kata dan tugas, loop `while` di `main()` | [Perulangan](#/java/loops) |
| method static `run`, `lines`, `quote` | [Fungsi](#/java/functions) |
| `List<String>` untuk kata judul, `List.copyOf`, `subList` | [List, array, dan tuple](#/java/collections) |
| `LinkedHashMap` dengan kunci id, `TreeMap` hitungan tag dengan `merge` | [Map, dictionary, dan set](#/java/maps-sets) |
| class bersarang `Task` dan `TaskList` dengan field privat | [Class, struct, dan objek](#/java/oop) |
| `Comparator.comparing(...).thenComparing(...)` yang dibangun dari lambda | [Interface dan generic](#/java/interfaces) |
| `TaskException` yang checked, `throws`, `try`/`catch` | [Error dan exception](#/java/errors) |
| import dari `java.io`, `java.util`, dan `java.util.stream` | [Modul dan pustaka standar](#/java/modules) |
| JSON yang ditulis tangan dengan escaping di `json()` dan `quote()` | [File dan format data](#/java/files) |
| stream dengan `filter`, `map`, dan `Collectors.joining` | [Gaya fungsional dan iterator](#/java/functional) |
| `List.copyOf(tags)` menjaga tag setiap tugas tetap miliknya sendiri | [Memori, referensi, dan mutabilitas](#/java/memory) |
| satu thread: setiap perintah selesai sebelum berikutnya | [Konkurensi](#/java/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji | [Testing dan debugging](#/java/testing) |
| text block untuk `HELP`, switch expression, tipe yang jelas | [Idiom dan gaya penulisan yang baik](#/java/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran; apa pun yang bukan tag atau prioritas yang dikenal menjadi bagian judul. Sebuah record kecil membawa ketiga hasilnya.

```java run
import java.util.*;

public class Main {
    static final Map<String, Integer> PRIORITAS = Map.of("high", 0, "normal", 1, "low", 2);

    record Hasil(String judul, List<String> tag, String prioritas) {}

    static Hasil pisahAdd(List<String> kataKata) {
        List<String> judul = new ArrayList<>(), tag = new ArrayList<>();
        String prioritas = "normal";
        for (String k : kataKata) {
            String sisa = k.substring(1);
            if (k.startsWith("#") && !sisa.isEmpty()) tag.add(sisa.toLowerCase());
            else if (k.startsWith("!") && PRIORITAS.containsKey(sisa)) prioritas = sisa;
            else judul.add(k);
        }
        return new Hasil(String.join(" ", judul), tag, prioritas);
    }

    public static void main(String[] args) {
        System.out.println(pisahAdd(List.of("Beli beras #Rumah !high".split(" "))));
        System.out.println(pisahAdd(List.of("Bayar 100! tagihan #".split(" "))));
    }
}
```
```output
Hasil[judul=Beli beras, tag=[rumah], prioritas=high]
Hasil[judul=Bayar 100! tagihan #, tag=[], prioritas=normal]
```

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Record mencetak dirinya dengan rapi tanpa kode tambahan.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. `Comparator.comparing` membangun kunci pertama, dan setiap `thenComparing` hanya memutuskan ketika kunci sebelumnya seri. `Boolean` mengurutkan `false` sebelum `true`.

```java run
import java.util.*;

public class Main {
    record T(int id, boolean selesai, int prioritas) {}

    public static void main(String[] args) {
        List<T> tugas = new ArrayList<>(List.of(new T(1, true, 0), new T(2, false, 1), new T(4, false, 2), new T(5, false, 0)));
        tugas.sort(Comparator.comparing(T::selesai).thenComparingInt(T::prioritas).thenComparingInt(T::id));
        System.out.println(tugas.stream().map(T::id).toList());
    }
}
```
```output
[5, 2, 4, 1]
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. `title` bersifat final, jadi jadikan bisa diubah atau ganti tugas itu dengan yang baru; putuskan mana yang kamu sukai dan mengapa.
2. Tambahkan kata `due:2026-08-17` yang diurai dengan `LocalDate.parse`, lalu tampilkan tugas yang lewat tenggat lebih dulu.
3. Dengan JDK, simpan tugas ke `tasks.json` memakai Jackson setelah setiap perubahan dan muat saat mulai; anggap file yang tidak ada sebagai daftar kosong (pelajaran 15).
4. Pindahkan `Task` dan `TaskList` ke file masing-masing di sebuah package lalu tulis tes JUnit 5 untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
