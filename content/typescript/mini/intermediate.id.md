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

```typescript starter
class GradeError extends Error {}

class Student {
  readonly scores: number[] = [];

  constructor(readonly name: string) {}

  /** Ten times the average, rounded half up: 85.5 is 855. */
  average10(): number {
    // tulis kodemu di sini
    return 0;
  }

  line(): string {
    // tulis kodemu di sini
    return this.name;
  }
}

class Gradebook {
  readonly students = new Map<string, Student>();

  add(name: string, text: string): void {
    // tulis kodemu di sini
  }

  remove(name: string): void {
    // tulis kodemu di sini
  }

  ranking(): Student[] {
    // tulis kodemu di sini
    return [];
  }
}

/** Carries out one command and returns the lines to print. */
function run(book: Gradebook, words: string[]): string[] {
  // tulis kodemu di sini
  return [];
}

function main(): void {
  const book = new Gradebook();
  let raw: string | null;
  while ((raw = prompt()) !== null) {
    const words = raw.trim().split(/\s+/).filter(Boolean);
    if (words.length === 0) continue;
    try {
      for (const out of run(book, words)) console.log(out);
    } catch (e) {
      if (!(e instanceof GradeError)) throw e;
      console.log(`error: ${e.message}`);
    }
  }
  console.log(`students ${book.students.size}`);
}

main();
```

```typescript solution
class GradeError extends Error {}

class Student {
  readonly scores: number[] = [];

  constructor(readonly name: string) {}

  /** Ten times the average, rounded half up: 85.5 is 855. */
  average10(): number {
    const n = this.scores.length;
    const sum = this.scores.reduce((a, b) => a + b, 0);
    return Math.floor((sum * 10 + Math.floor(n / 2)) / n);
  }

  line(): string {
    const a = this.average10();
    return `${this.name} avg ${Math.floor(a / 10)}.${a % 10} best ${Math.max(...this.scores)} n ${this.scores.length}`;
  }
}

class Gradebook {
  readonly students = new Map<string, Student>();

  add(name: string, text: string): void {
    if (!/^\d+$/.test(text) || Number(text) > 100) throw new GradeError(`bad score ${text}`);
    let student = this.students.get(name);
    if (!student) {
      student = new Student(name);
      this.students.set(name, student);
    }
    student.scores.push(Number(text));
  }

  remove(name: string): void {
    if (!this.students.delete(name)) throw new GradeError(`no student ${name}`);
  }

  ranking(): Student[] {
    return [...this.students.values()].sort((a, b) => b.average10() - a.average10() || (a.name < b.name ? -1 : a.name > b.name ? 1 : 0));
  }
}

/** Carries out one command and returns the lines to print. */
function run(book: Gradebook, words: string[]): string[] {
  const [command, ...args] = words;
  switch (command) {
    case "add":
      if (args.length !== 2) throw new GradeError("usage: add <name> <score>");
      book.add(args[0], args[1]);
      return [];
    case "remove":
      if (args.length !== 1) throw new GradeError("usage: remove <name>");
      book.remove(args[0]);
      return [`removed ${args[0]}`];
    case "top": {
      if (args.length !== 1) throw new GradeError("usage: top <k>");
      if (!/^\d+$/.test(args[0]) || Number(args[0]) < 1) throw new GradeError(`bad number ${args[0]}`);
      const names = book.ranking().slice(0, Number(args[0])).map((s) => s.name);
      return names.length ? [`top: ${names.join(", ")}`] : ["(no students)"];
    }
    case "report": {
      const all = book.ranking();
      return all.length ? all.map((s) => s.line()) : ["(no students)"];
    }
    default:
      throw new GradeError(`unknown command ${command}`);
  }
}

function main(): void {
  const book = new Gradebook();
  let raw: string | null;
  while ((raw = prompt()) !== null) {
    const words = raw.trim().split(/\s+/).filter(Boolean);
    if (words.length === 0) continue;
    try {
      for (const out of run(book, words)) console.log(out);
    } catch (e) {
      if (!(e instanceof GradeError)) throw e;
      console.log(`error: ${e.message}`);
    }
  }
  console.log(`students ${book.students.size}`);
}

main();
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
