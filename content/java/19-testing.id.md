---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Unit test dengan JUnit 5, assertion dan parameterized test, struktur tes, merancang kode agar mudah diuji, pernyataan assert, serta debugging dengan stack trace dan breakpoint.
---

## JUnit

**JUnit 5** adalah framework tes standar. Tes adalah method yang diberi anotasi `@Test` di class di bawah `src/test/java`; assertion seperti `assertEquals(diharapkan, sebenarnya)` dan `assertThrows` memeriksa hasilnya. `./gradlew test` atau `mvn test` menjalankan semuanya dan melaporkan kegagalan beserta nilai yang diharapkan dan yang sebenarnya.

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

class SlugTest {
    @Test
    void joinsWordsWithDashes() {
        assertEquals("hello-world", Slug.make("Hello World"));
    }

    @ParameterizedTest
    @CsvSource({
        "'Java 21: what''s new?', java-21-what-s-new",
        "'  a  b  ', a-b",
        "'!!!', ''",
    })
    void cleansText(String input, String expected) {
        assertEquals(expected, Slug.make(input));
    }

    @Test
    void rejectsNull() {
        assertThrows(NullPointerException.class, () -> Slug.make(null));
    }
}
```

**Parameterized test** menjalankan satu method untuk setiap baris data, bentuk Java dari tabel kasus. Tes dinamai sesuai perilaku yang diperiksanya, sehingga laporan kegagalan terbaca seperti persyaratan yang dilanggar.

JUnit tidak bisa berjalan di halaman ini, jadi berikut ide yang sama sebagai program biasa: pemeriksa kecil yang menjalankan kasus bernama dan melaporkan setiap kegagalan.

```java run
public class Main {
    static String slug(String title) {
        return title.toLowerCase().replaceAll("[^a-z0-9]+", "-");
    }

    static int failures = 0;

    static void check(String name, String expected, String actual) {
        if (!expected.equals(actual)) {
            failures++;
            System.out.printf("FAIL %s: expected \"%s\" but was \"%s\"%n", name, expected, actual);
        }
    }

    public static void main(String[] args) {
        check("simple", "hello-world", slug("Hello World"));
        check("punctuation", "java-21-what-s-new", slug("Java 21: what's new?"));
        check("only symbols", "", slug("!!!"));
        System.out.println(failures == 0 ? "all tests pass" : failures + " failed");
    }
}
```
```output
FAIL punctuation: expected "java-21-what-s-new" but was "java-21-what-s-new-"
FAIL only symbols: expected "" but was "-"
2 failed
```

Dua kasus gagal: versi ini meninggalkan tanda strip di ujung. Menambahkan `.replaceAll("^-+|-+$", "")` memperbaiki keduanya, dan tesnya membuktikan hal itu.

## Merancang agar mudah diuji

Kode mudah diuji ketika inputnya eksplisit. Oper apa yang berubah-ubah (`Clock` atau `LocalTime` alih-alih memanggil `LocalTime.now()`, `Reader` alih-alih nama file, interface alih-alih database konkret) sehingga tes bisa memberikan nilai tetap atau tiruan sederhana. Pustaka seperti **Mockito** membuat tiruan untuk interface ketika menulisnya dengan tangan menjadi panjang.

```java run
import java.time.LocalTime;

public class Main {
    static String greeting(LocalTime now) {
        int h = now.getHour();
        if (h >= 5 && h < 12) return "Good morning";
        if (h >= 12 && h < 18) return "Good afternoon";
        return "Good evening";
    }

    public static void main(String[] args) {
        for (String t : new String[] {"07:30", "12:00", "23:15"}) {
            System.out.println(t + " " + greeting(LocalTime.parse(t)));
        }
    }
}
```
```output
07:30 Good morning
12:00 Good afternoon
23:15 Good evening
```

## assert dan debugging

Pernyataan `assert kondisi : pesan;` memeriksa sebuah asumsi, tetapi hanya ketika JVM berjalan dengan `-ea`; ia untuk menangkap kesalahan pemrograman selama pengembangan, bukan untuk memvalidasi input. Untuk debugging:

- baca **stack trace** dari atas: baris `at` pertama di kodemu sendiri biasanya tempat yang perlu dilihat;
- pakai **debugger** di IDE-mu: breakpoint, melangkah baris demi baris, memantau variabel;
- catat log dengan `System.err.println` atau pustaka logging (`java.util.logging`, SLF4J) daripada membiarkan pemanggilan `println` berserakan.

<!-- quiz -->
1. Anotasi mana yang menandai method tes JUnit 5?
   - [ ] `@Check`
   - [x] `@Test`
   - [ ] `@Run`
   > `@ParameterizedTest` menjalankan satu tes per baris data.
2. Apa yang diperiksa `assertThrows(X.class, () -> code)`?
   - [x] Bahwa kodenya melempar X
   - [ ] Bahwa ia tidak melempar
   - [ ] Bahwa X adalah class
   > Tes kegagalan sama pentingnya dengan tes keberhasilan.
3. Kapan pernyataan `assert` diperiksa?
   - [ ] Selalu
   - [x] Hanya ketika JVM berjalan dengan -ea
   - [ ] Hanya di tes
   > Jangan dipakai untuk memvalidasi input.
4. Mengapa mengoper `LocalTime` ke `greeting` alih-alih memanggil `now()` di dalamnya?
   - [ ] Lebih cepat
   - [x] Tes bisa memakai waktu tetap
   - [ ] now() sudah usang
   > Input yang eksplisit membuat kode mudah diuji.
<!-- /quiz -->
