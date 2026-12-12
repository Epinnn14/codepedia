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

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa Java ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList.add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di Java:** `TaskException` adalah checked exception, jadi `add` wajib mendeklarasikan `throws TaskException` dan setiap pemanggil harus menanganinya. `List.copyOf(tags)` menyimpan salinan yang hanya-baca.

### 2. Mencari tugas lewat id-nya: `TaskList.get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di Java:** `Integer.parseInt` melempar `NumberFormatException` untuk angka yang salah dan `Map.get` mengembalikan `null` untuk id yang tidak ada; keduanya berakhir di `throw new TaskException("no task " + text)` yang sama.

### 3. Menampilkan tugas sebagai satu baris: `Task.line()`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di Java:** `String.format("%3d %s %s %s", ...)` menyusun barisnya dan stream dengan `Collectors.joining(" ")` membangun tag-nya.

### 4. Urutan tampilan: `TaskList.sorted()`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di Java:** `Comparator.comparing(t -> t.done).thenComparing(...).thenComparingInt(t -> t.id)` terbaca seperti aturannya sendiri; `Boolean` mengurutkan `false` lebih dulu.

### 5. Mencari: `TaskList.find(word)`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di Java:** Sebuah stream: `sorted().stream().filter(...).toList()`.

### 6. Statistik: `TaskList.stats()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di Java:** `Math.round(100.0 * done / total)` membulatkan persentasenya. `TreeMap` menjaga tag tetap berurutan abjad, `merge(tag, 1, Integer::sum)` menghitungnya, dan pengurutan stabil berdasarkan jumlah menjaga urutan abjad saat jumlahnya sama.

### 7. Ekspor sebagai JSON: `Task.json() and quote()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di Java:** JDK tidak punya penulis JSON, jadi `json()` menyusun teksnya secara manual dan `quote()` meng-escape `\` dan `"`.

### 8. Menjalankan satu perintah: `run(tasks, command, args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di Java:** `switch` dengan case panah (`case "done", "undo" -> { ... }`), yang tidak pernah berlanjut ke case berikutnya.

### 9. Loop utama: `main(String[] args)`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di Java:** `BufferedReader.readLine()` mengembalikan `null` di akhir input, `line.split("\\s+")` memecah berdasarkan spasi, dan `catch (TaskException e)` mencetak baris error-nya.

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
