---
title: Proyek mini: buku nilai
---

Program lengkap yang memakai isi bab-bab Menengah: list, map, class atau struct, dan error. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku nilai

Simpan nilai-nilai sebuah kelas dan jawab perintah, satu per baris (baris kosong diabaikan).

**Perintah.**

- `add <nama> <nilai>` menambahkan nilai dari 0 sampai 100 untuk seorang siswa, dan membuat siswa itu jika baru pertama kali muncul. Tidak mencetak apa pun.
- `remove <nama>` menghapus siswa dan mencetak `removed <nama>`.
- `top <k>` mencetak `top: ` lalu nama k siswa teratas dalam peringkat, digabung dengan `, `.
- `report` mencetak satu baris per siswa, sesuai urutan peringkat: `<nama> avg <rata-rata> best <nilai tertinggi> n <banyak nilai>`.

Setelah perintah terakhir, cetak `students <banyak siswa>`.

**Peringkat.** Rata-rata tertinggi lebih dulu; rata-rata yang sama diurutkan menurut abjad nama.

**Rata-rata.** Satu angka desimal, setengah dibulatkan ke atas, hanya dengan bilangan bulat: hitung `a10 = (jumlah * 10 + n / 2) / n` dengan pembagian bilangan bulat, lalu cetak `a10 / 10`, titik, dan `a10 % 10`. Nilai 1, 2, dan 2 menghasilkan `1.7`.

**Error** mencetak satu baris, lalu program lanjut ke perintah berikutnya:

- `error: bad score <x>` jika nilainya bukan bilangan bulat dari 0 sampai 100,
- `error: no student <nama>` jika `remove` menyebut siswa yang tidak ada,
- `error: bad number <k>` jika k bukan bilangan bulat minimal 1,
- `error: usage: add <name> <score>` (atau `usage: remove <name>`, `usage: top <k>`) jika banyaknya kata dalam perintah salah,
- `error: unknown command <kata>` untuk perintah lainnya.

`top` dan `report` mencetak `(no students)` jika buku nilainya kosong.

Bangun dari tiga bagian: tipe siswa (nama, nilai, rata-rata, baris laporan), tipe buku nilai yang menyimpan siswa di dalam map, dan fungsi `run` yang menjalankan satu perintah lalu mengembalikan baris-baris untuk dicetak. Laporkan masalah sebagai error (exception, atau nilai error di Go, Rust, C, dan C++) dan cetak semuanya di satu tempat, yaitu loop utama.

```java starter
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static final class GradeException extends Exception {
        GradeException(String message) { super(message); }
    }

    static final class Student {
        final String name;
        final List<Integer> scores = new ArrayList<>();

        Student(String name) { this.name = name; }

        /** Ten times the average, rounded half up: 85.5 is 855. */
        int average10() {
            // tulis kodemu di sini
            return 0;
        }

        String line() {
            // tulis kodemu di sini
            return name;
        }
    }

    static final class Gradebook {
        final Map<String, Student> students = new HashMap<>();

        void add(String name, String text) throws GradeException {
            // tulis kodemu di sini
        }

        void remove(String name) throws GradeException {
            // tulis kodemu di sini
        }

        List<Student> ranking() {
            // tulis kodemu di sini
            return new ArrayList<>();
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Gradebook book, String[] words) throws GradeException {
        // tulis kodemu di sini
        return List.of();
    }

    public static void main(String[] args) throws IOException {
        Gradebook book = new Gradebook();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(book, line.split("\\s+"))) System.out.println(out);
            } catch (GradeException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("students " + book.students.size());
    }
}
```

```java solution
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static final class GradeException extends Exception {
        GradeException(String message) { super(message); }
    }

    static final class Student {
        final String name;
        final List<Integer> scores = new ArrayList<>();

        Student(String name) { this.name = name; }

        /** Ten times the average, rounded half up: 85.5 is 855. */
        int average10() {
            int sum = 0;
            for (int s : scores) sum += s;
            int n = scores.size();
            return (sum * 10 + n / 2) / n;
        }

        String line() {
            int a = average10();
            return name + " avg " + a / 10 + "." + a % 10 + " best " + Collections.max(scores) + " n " + scores.size();
        }
    }

    static final class Gradebook {
        final Map<String, Student> students = new HashMap<>();

        void add(String name, String text) throws GradeException {
            if (!text.matches("\\d+") || text.length() > 3 || Integer.parseInt(text) > 100) {
                throw new GradeException("bad score " + text);
            }
            students.computeIfAbsent(name, Student::new).scores.add(Integer.parseInt(text));
        }

        void remove(String name) throws GradeException {
            if (students.remove(name) == null) throw new GradeException("no student " + name);
        }

        List<Student> ranking() {
            List<Student> all = new ArrayList<>(students.values());
            all.sort(Comparator.comparingInt((Student s) -> -s.average10()).thenComparing(s -> s.name));
            return all;
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Gradebook book, String[] words) throws GradeException {
        String command = words[0];
        int args = words.length - 1;
        switch (command) {
            case "add" -> {
                if (args != 2) throw new GradeException("usage: add <name> <score>");
                book.add(words[1], words[2]);
                return List.of();
            }
            case "remove" -> {
                if (args != 1) throw new GradeException("usage: remove <name>");
                book.remove(words[1]);
                return List.of("removed " + words[1]);
            }
            case "top" -> {
                if (args != 1) throw new GradeException("usage: top <k>");
                if (!words[1].matches("\\d+") || words[1].length() > 9 || Integer.parseInt(words[1]) < 1) {
                    throw new GradeException("bad number " + words[1]);
                }
                List<Student> ranked = book.ranking();
                if (ranked.isEmpty()) return List.of("(no students)");
                List<String> names = new ArrayList<>();
                for (Student s : ranked.subList(0, Math.min(Integer.parseInt(words[1]), ranked.size()))) names.add(s.name);
                return List.of("top: " + String.join(", ", names));
            }
            case "report" -> {
                List<Student> ranked = book.ranking();
                if (ranked.isEmpty()) return List.of("(no students)");
                List<String> lines = new ArrayList<>();
                for (Student s : ranked) lines.add(s.line());
                return lines;
            }
            default -> throw new GradeException("unknown command " + command);
        }
    }

    public static void main(String[] args) throws IOException {
        Gradebook book = new Gradebook();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(book, line.split("\\s+"))) System.out.println(out);
            } catch (GradeException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("students " + book.students.size());
    }
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Teori.** Setiap bagian punya satu tugas. Siswa tahu nilai-nilainya sendiri dan cara mendeskripsikan dirinya, jadi aturan pembulatan rata-rata hanya ada di satu method. Buku nilai memiliki map dari nama ke siswa: menambah berarti mencari atau membuat siswanya, menghapus berarti memeriksa namanya ada, dan peringkat adalah pengurutan dengan dua kunci (rata-rata menurun, lalu nama menaik). `run` adalah satu-satunya bagian yang tahu kata-kata perintah, dan ia tidak pernah mencetak error sendiri: ia melaporkannya, lalu loop utama mengubah setiap error menjadi baris `error:`. Karena itu satu perintah yang salah tidak pernah menghentikan program.

**Praktik.** Periksa banyaknya kata sebelum memakainya, dan pastikan nilai hanya berisi angka sebelum diubah menjadi bilangan, supaya `abc` atau `-5` menjadi error yang rapi, bukan crash. Simpan rata-rata sebagai bilangan bulat `a10` sampai saat dicetak; membagi dengan desimal lalu memformatnya membulatkan secara berbeda di tiap bahasa. Untuk peringkat, urutkan berdasarkan rata-rata yang dinegatifkan (atau bandingkan rata-ratanya dengan urutan terbalik), lalu berdasarkan nama.
<!-- /task -->
