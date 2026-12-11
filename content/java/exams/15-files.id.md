---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Pemanggilan mana yang membaca semua baris file ke dalam list?
   - [x] `Files.readAllLines(path)`
   - [ ] `new File(path).lines()`
   - [ ] `System.in.read()`
   > Ia melempar IOException.
2. Mengapa menulis kode pengolahan terhadap `BufferedReader` alih-alih nama file?
   - [ ] Kecepatan
   - [x] Kode yang sama lalu bekerja untuk file, stdin, dan StringReader di tes
   - [ ] File sudah usang
   > Sumbernya menjadi bisa ditukar.
3. Pustaka mana yang biasa dipakai untuk JSON di Java?
   - [x] Jackson atau Gson
   - [ ] java.json
   - [ ] JUnit
   > JDK tidak punya parser JSON.
<!-- /quiz -->

<!-- task -->
## Laporan CSV

Input berupa CSV dengan header `item,qty,price`. Urai baris menjadi record, lewati baris dengan jumlah field yang salah atau nilai yang bukan angka sambil mencetak `skip line <n>` (nomor baris input mulai 1). Lalu cetak baris `item,total` diurutkan menurut total menurun (urutan input jika seri).

```java starter
import java.io.*;
import java.util.*;

public class Main {
    record Row(String item, int total) {}

    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        in.readLine(); // header
        List<Row> rows = new ArrayList<>();
        String line;
        int n = 1;
        while ((line = in.readLine()) != null) {
            n++;
            // tulis kodemu di sini
        }
    }
}
```

```java solution
import java.io.*;
import java.util.*;

public class Main {
    record Row(String item, int total) {}

    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        in.readLine(); // header
        List<Row> rows = new ArrayList<>();
        String line;
        int n = 1;
        while ((line = in.readLine()) != null) {
            n++;
            String[] f = line.split(",");
            try {
                if (f.length != 3) throw new NumberFormatException();
                rows.add(new Row(f[0], Integer.parseInt(f[1]) * Integer.parseInt(f[2])));
            } catch (NumberFormatException e) {
                System.out.println("skip line " + n);
            }
        }
        rows.sort(Comparator.comparingInt(Row::total).reversed());
        for (Row r : rows) System.out.println(r.item() + "," + r.total());
    }
}
```

```tests
in:
item,qty,price
tea,2,5000
cake,1,18000
out:
cake,18000
tea,10000
---
in:
item,qty,price
rice,x,12000
milk,1
salt,3,1000
out:
skip line 2
skip line 3
salt,3000
---
in:
item,qty,price
out:

```

<!-- explain -->
**Teori.** `BufferedReader.readLine` mengembalikan `null` di akhir, yang mengakhiri loop. Record memberi setiap baris sebuah tipe, sehingga kode pengurutan membaca `Row::total` alih-alih indeks array. `List.sort` bersifat stabil: total yang sama tetap sesuai urutan input.

**Praktik.** Hitung baris termasuk header agar nomor yang dilaporkan sesuai file. Perlakukan jumlah field yang salah seperti angka yang salah dengan melempar exception yang sama, sehingga satu `catch` menangani keduanya.
<!-- /task -->

<!-- task -->
## Menulis JSON dengan tangan

Setiap baris berisi `nama|umur|tag` dengan tag dipisah koma (boleh kosong). Cetak satu objek JSON per baris: `{"name":"…","age":…,"tags":["…",…]}`. Escape `"` dan `\` di nama dan tag dengan backslash.

```java starter
import java.util.*;

public class Main {
    static String quote(String s) {
        // tulis kodemu di sini
        return s;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String[] p = in.nextLine().split("\\|", -1);
            System.out.println(quote(p[0]) + p[1] + p[2]);
        }
    }
}
```

```java solution
import java.util.*;

public class Main {
    static String quote(String s) {
        return "\"" + s.replace("\\", "\\\\").replace("\"", "\\\"") + "\"";
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String[] p = in.nextLine().split("\\|", -1);
            List<String> tags = new ArrayList<>();
            if (!p[2].isEmpty()) for (String t : p[2].split(",")) tags.add(quote(t));
            System.out.println("{\"name\":" + quote(p[0]) + ",\"age\":" + Integer.parseInt(p[1]) + ",\"tags\":[" + String.join(",", tags) + "]}");
        }
    }
}
```

```tests
in:
Sari|24|admin,editor
out:
{"name":"Sari","age":24,"tags":["admin","editor"]}
---
in:
Budi|31|
out:
{"name":"Budi","age":31,"tags":[]}
---
in:
Ana "A"|5|x\y
out:
{"name":"Ana \"A\"","age":5,"tags":["x\\y"]}
```

<!-- explain -->
**Teori.** String JSON diberi tanda kutip, dan tanda kutip atau backslash di dalamnya harus di-escape dengan backslash. Escape backslash lebih dulu, kalau tidak escape yang ditambahkan untuk tanda kutip akan tergandakan.

**Praktik.** `split("\\|", -1)` memecah di `|` literal (karakter itu khusus di regular expression) dan mempertahankan field kosong di akhir. Angka ditulis tanpa tanda kutip. Untuk program sungguhan, biarkan Jackson atau Gson yang mengerjakannya.
<!-- /task -->
