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
