---
title: Catatan Tugas dalam TypeScript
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

1. **`Task`**, class dengan parameter property, menyimpan satu tugas dan tahu cara menampilkan dirinya sebagai satu baris. `id` bersifat `readonly`.
2. **`TaskList`** memiliki semua tugas dalam map privat `#tasks`: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ia mengembalikan nilai atau melempar `TaskError`.
3. **`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak. `switch`-nya adalah satu-satunya tempat yang mengenal nama-nama perintah.
4. **`main()`** membaca baris dengan `prompt()` sampai mengembalikan `null`, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskError` menjadi baris `error:`. Error lain dilempar lagi, karena itu bug, bukan kesalahan pengguna.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa TypeScript ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList.add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di TypeScript:** `isPriority(rest)` adalah type guard (`word is Priority`), jadi setelah pemeriksaan TypeScript tahu `rest` bernilai `"high"`, `"normal"`, atau `"low"`. Constructor `Task` mendeklarasikan field-nya sebagai parameter property (`public title: string`).

### 2. Mencari tugas lewat id-nya: `TaskList.get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di TypeScript:** `Map<number, Task>.get` mengembalikan `Task | undefined`, dan compiler tidak mengizinkan tugas itu dipakai sampai `if (!task) throw` menyingkirkan `undefined`.

### 3. Menampilkan tugas sebagai satu baris: `Task.line()`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di TypeScript:** Template literal yang sama dengan JavaScript; `MARKS` bertipe `Record<Priority, string>`, jadi tanda yang terlupa akan menjadi error kompilasi.

### 4. Urutan tampilan: `TaskList.sorted()`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di TypeScript:** Rangkaian `||` yang sama dengan JavaScript; parameternya punya nilai bawaan (`tasks: Iterable<Task> = this.#tasks.values()`).

### 5. Mencari: `TaskList.find(word)`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di TypeScript:** `filter` dengan `includes` pada judul dan pada tag, mengembalikan `Task[]`.

### 6. Statistik: `TaskList.stats()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di TypeScript:** `Math.round` untuk persentase, `Map<string, number>` untuk jumlah tag, dan `??` untuk memulai jumlah yang belum ada dari 0.

### 7. Ekspor sebagai JSON: `export in run()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di TypeScript:** `JSON.stringify(t)`; tipe TypeScript hilang saat dikompilasi, jadi JSON-nya persis sama dengan yang ditulis JavaScript.

### 8. Menjalankan satu perintah: `run(tasks, command, args): string[]`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di TypeScript:** `switch`; `first` bertipe `string | undefined`, jadi setiap perintah yang membutuhkannya harus memeriksa `undefined` sebelum memakainya.

### 9. Loop utama: `main(): void`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di TypeScript:** `let raw: string | null` dengan `while ((raw = prompt()) !== null)`; `TaskError` mengisi `override name` agar error itu tahu nama class-nya.

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `console.log`, komentar JSDoc | [Pengenalan dan program pertama](#/typescript/intro) |
| `PRIORITIES` `as const`, tipe `let` dan `const` hasil inferensi | [Variabel, nilai, dan tipe](#/typescript/variables) |
| `Number(a.done) - Number(b.done) \|\| …` di pengurutan, `??` | [Operator dan ekspresi](#/typescript/operators) |
| template literal, `padStart(3)`, `trim`, `split(/\s+/)`, `join` | [String dan teks](#/typescript/strings) |
| membaca baris `string \| null` dengan `prompt()` sampai `null` | [Input dan output](#/typescript/input-output) |
| `switch` di `run()`, penyempitan `first !== undefined` | [Percabangan](#/typescript/conditionals) |
| `for…of` atas kata dan tugas, loop `while` di `main()` | [Perulangan](#/typescript/loops) |
| parameter dan tipe kembali bertipe, parameter bawaan | [Fungsi](#/typescript/functions) |
| `string[]` untuk kata judul, parameter `readonly string[]` | [List, array, dan tuple](#/typescript/collections) |
| `Map<number, Task>` dengan kunci id, `Record<Priority, string>` | [Map, dictionary, dan set](#/typescript/maps-sets) |
| class `Task` dan `TaskList`, `readonly`, field privat `#` | [Class, struct, dan objek](#/typescript/oop) |
| parameter `Iterable<Task>`, tipe `Priority` dari `keyof typeof` | [Interface dan generic](#/typescript/interfaces) |
| `TaskError extends Error`, `override`, penyempitan dengan `instanceof` | [Error dan exception](#/typescript/errors) |
| di sini satu file; `TaskList` bisa dipindah ke modulnya sendiri dengan `export` | [Modul dan pustaka standar](#/typescript/modules) |
| `JSON.stringify` di `export` | [File dan format data](#/typescript/files) |
| arrow function yang dioper ke `sort`, `filter`, dan `map` | [Gaya fungsional dan iterator](#/typescript/functional) |
| `[...tasks]` menyalin sebelum mengurutkan; setiap tugas punya array `tags` sendiri | [Memori, referensi, dan mutabilitas](#/typescript/memory) |
| semuanya sinkron: satu perintah selesai sebelum perintah berikutnya dimulai | [Konkurensi](#/typescript/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji | [Testing dan debugging](#/typescript/testing) |
| type guard `isPriority`, `as const` alih-alih enum | [Idiom dan gaya penulisan yang baik](#/typescript/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Type guard `isPriority` memeriksa sebuah kata saat berjalan **dan** memberi tahu pemeriksa bahwa di dalam `if` kata itu bertipe `Priority`, sehingga bisa diberikan tanpa cast.

```typescript run
const PRIORITAS = { high: 0, normal: 1, low: 2 } as const;
type Prioritas = keyof typeof PRIORITAS;
const isPrioritas = (kata: string): kata is Prioritas => kata in PRIORITAS;

function pisahAdd(kataKata: string[]): [judul: string, tag: string[], prioritas: Prioritas] {
  const judul: string[] = [], tag: string[] = [];
  let prioritas: Prioritas = "normal";
  for (const k of kataKata) {
    const sisa = k.slice(1);
    if (k.startsWith("#") && sisa) tag.push(sisa.toLowerCase());
    else if (k.startsWith("!") && isPrioritas(sisa)) prioritas = sisa;
    else judul.push(k);
  }
  return [judul.join(" "), tag, prioritas];
}

console.log(pisahAdd("Beli beras #Rumah !high".split(" ")));
console.log(pisahAdd("Bayar 100! tagihan #".split(" ")));
```
```output
[ 'Beli beras', [ 'rumah' ], 'high' ]
[ 'Bayar 100! tagihan #', [], 'normal' ]
```

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. Tipe kembali berupa tuple berlabel mendokumentasikan arti setiap posisi.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Pembandingnya mengurangkan setiap kunci bergiliran dan lanjut dengan `||` hanya jika seri. TypeScript tidak mengizinkan aritmetika pada boolean, jadi `Number(done)` mengubah `false`/`true` menjadi `0`/`1` secara eksplisit.

```typescript run
type T = { id: number; selesai: boolean; prioritas: number };
const tugas: T[] = [
  { id: 1, selesai: true, prioritas: 0 },
  { id: 2, selesai: false, prioritas: 1 },
  { id: 4, selesai: false, prioritas: 2 },
  { id: 5, selesai: false, prioritas: 0 },
];
const urutan = tugas.toSorted((a, b) => Number(a.selesai) - Number(b.selesai) || a.prioritas - b.prioritas || a.id - b.id);
console.log(urutan.map((t) => t.id));
```
```output
[ 5, 2, 4, 1 ]
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Hanya `run()` dan satu method baru di `TaskList` yang perlu diubah; pemeriksa akan menunjuk apa pun yang terlupa.
2. Tambahkan kata `due:2026-08-17` yang mengatur `due?: string` opsional pada `Task`, lalu tampilkan tugas yang lewat tenggat lebih dulu.
3. Ubah nama-nama perintah menjadi union type `Command` dan buat `run` lengkap dengan pemeriksaan `never` (pelajaran 6).
4. Pindahkan `Task`, `TaskList`, dan `TaskError` ke `tasks.ts` dengan `export`, lalu tulis tes Vitest untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
