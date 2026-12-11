---
title: Error dan exception
level: intermediate
minutes: 25
summary: try, catch, dan finally, checked dan unchecked exception, throws, class exception buatan sendiri, penyebab, try-with-resources, dan kapan memakai Optional.
---

## try, catch, finally

Ketika ada yang salah, Java **melempar** sebuah objek exception. Ia naik melalui call stack sampai sebuah blok `catch` untuk tipenya menanganinya; jika tidak ada, program berhenti dengan stack trace. `finally` berjalan ada exception atau tidak. Satu `catch` bisa mendaftar beberapa tipe dengan `|`.

<!-- diagram: exception-flow -->

```java run
public class Main {
    static int parseAge(String text) {
        int age = Integer.parseInt(text.strip());
        if (age < 0 || age > 150) throw new IllegalArgumentException("age out of range: " + age);
        return age;
    }

    public static void main(String[] args) {
        for (String text : new String[] {"42", "abc", "200"}) {
            try {
                System.out.println("age " + parseAge(text));
            } catch (NumberFormatException e) {
                System.out.println("not a number: " + text);
            } catch (IllegalArgumentException e) {
                System.out.println("error: " + e.getMessage());
            } finally {
                System.out.println("checked " + text);
            }
        }
    }
}
```
```output
age 42
checked 42
not a number: abc
checked abc
error: age out of range: 200
checked 200
```

Urutan blok `catch` itu penting: `NumberFormatException` adalah subclass dari `IllegalArgumentException`, jadi ia harus lebih dulu, kalau tidak compiler melaporkannya sebagai tidak terjangkau.

## Checked dan unchecked

Java punya dua keluarga:

- Exception **checked** (subclass dari `Exception`, seperti `IOException`) menggambarkan masalah di luar kendalimu. Method yang bisa melemparnya wajib menyatakannya dengan `throws`, dan pemanggil wajib menangkapnya atau ikut menyatakannya.
- Exception **unchecked** (subclass dari `RuntimeException`, seperti `NullPointerException`, `IllegalArgumentException`) biasanya berarti kesalahan pemrograman; menyatakannya tidak wajib.

```java run
public class Main {
    static class InsufficientFundsException extends Exception {
        private final long missing;

        InsufficientFundsException(long missing) {
            super("missing " + missing);
            this.missing = missing;
        }

        long getMissing() { return missing; }
    }

    static long withdraw(long balance, long amount) throws InsufficientFundsException {
        if (amount > balance) throw new InsufficientFundsException(amount - balance);
        return balance - amount;
    }

    public static void main(String[] args) {
        try {
            System.out.println(withdraw(100, 30));
            System.out.println(withdraw(100, 250));
        } catch (InsufficientFundsException e) {
            System.out.println("refused, " + e.getMessage() + " (" + e.getMissing() + ")");
        }
    }
}
```
```output
70
refused, missing 150 (150)
```

Hapus `try`-nya dan compiler menolak: `unreported exception InsufficientFundsException; must be caught or declared to be thrown`. Exception checked menjadikan kegagalan bagian dari signature method.

## Penyebab

Ketika kamu menangkap exception tingkat rendah lalu melempar exception milikmu, oper yang asli sebagai **cause** agar detailnya tidak hilang: `new ConfigException("bad config", e)`. `getCause()` mengambilnya kembali.

```java run
public class Main {
    static class ConfigException extends RuntimeException {
        ConfigException(String message, Throwable cause) { super(message, cause); }
    }

    static int port(String text) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {
            throw new ConfigException("port must be a number, got '" + text + "'", e);
        }
    }

    public static void main(String[] args) {
        try {
            port("http");
        } catch (ConfigException e) {
            System.out.println(e.getMessage());
            System.out.println("caused by a NumberFormatException: " + (e.getCause() instanceof NumberFormatException));
        }
    }
}
```
```output
port must be a number, got 'http'
caused by a NumberFormatException: true
```

## try-with-resources

Objek yang memegang sumber daya (file, koneksi jaringan, scanner) mengimplementasikan `AutoCloseable`. Jika dideklarasikan di `try (…)`, objek itu ditutup otomatis di akhir, bahkan ketika exception dilempar, dalam urutan terbalik dari pembuatannya.

```java run
public class Main {
    static class Resource implements AutoCloseable {
        private final String name;
        Resource(String name) { this.name = name; System.out.println("open " + name); }
        void use(boolean fail) {
            if (fail) throw new IllegalStateException(name + " failed");
            System.out.println("using " + name);
        }
        @Override public void close() { System.out.println("close " + name); }
    }

    public static void main(String[] args) {
        try (Resource a = new Resource("db"); Resource b = new Resource("file")) {
            a.use(false);
            b.use(true);
        } catch (IllegalStateException e) {
            System.out.println("handled: " + e.getMessage());
        }
    }
}
```
```output
open db
open file
using db
close file
close db
handled: file failed
```

## Exception atau Optional?

Lempar exception untuk masalah sungguhan. Ketika "tidak ditemukan" adalah jawaban yang wajar (mencari pengguna yang mungkin tidak ada), kembalikan `Optional<T>`, sehingga pemanggil melihat kemungkinan itu di tipenya dan menanganinya dengan `orElse`, `map`, atau `ifPresent`.

<!-- quiz -->
1. Exception mana yang wajib dinyatakan dengan `throws` atau ditangkap?
   - [ ] Unchecked (RuntimeException)
   - [x] Checked (Exception tetapi bukan RuntimeException)
   - [ ] Semuanya
   > IOException adalah exception checked yang klasik.
2. Kapan `finally` berjalan?
   - [ ] Hanya setelah exception
   - [x] Selalu
   - [ ] Hanya tanpa exception
   > Pakai untuk beres-beres, atau lebih baik, try-with-resources.
3. Mengapa mengoper `e` sebagai cause saat membungkus exception?
   - [x] Untuk menyimpan detail aslinya
   - [ ] Diwajibkan
   - [ ] Agar cepat
   > Stack trace lalu menampilkan "Caused by".
4. Apa yang dijamin try-with-resources?
   - [ ] Tidak ada exception
   - [x] Sumber dayanya ditutup, bahkan saat exception
   - [ ] Kode lebih cepat
   > Ditutup dalam urutan terbalik.
<!-- /quiz -->
