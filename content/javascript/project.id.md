---
title: Catatan Tugas dalam JavaScript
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

1. **`Task`**, sebuah class, menyimpan satu tugas dan tahu cara menampilkan dirinya sebagai satu baris.
2. **`TaskList`** memiliki semua tugas dalam map privat `#tasks`: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ia mengembalikan nilai atau melempar `TaskError`.
3. **`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak. `switch`-nya adalah satu-satunya tempat yang mengenal nama-nama perintah.
4. **`main()`** membaca baris dengan `prompt()` sampai mengembalikan `null`, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskError` menjadi baris `error:`. Error lain dilempar lagi, karena itu bug, bukan kesalahan pengguna.

Karena daftar tugas tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `console.log`, komentar JSDoc di bagian atas | [Pengenalan dan program pertama](#/javascript/intro) |
| `const PRIORITIES`, `let shown`, angka dan boolean | [Variabel, nilai, dan tipe](#/javascript/variables) |
| `a.done - b.done \|\| …` di pengurutan, `??`, `===` | [Operator dan ekspresi](#/javascript/operators) |
| template literal, `padStart(3)`, `trim`, `split(/\s+/)`, `join` | [String dan teks](#/javascript/strings) |
| membaca baris dengan `prompt()` sampai `null` | [Input dan output](#/javascript/input-output) |
| `switch` di `run()`, rangkaian `if`/`else if` di `add` | [Percabangan](#/javascript/conditionals) |
| `for…of` atas kata dan tugas, loop `while` di `main()` | [Perulangan](#/javascript/loops) |
| `run()` dan `main()`, parameter bawaan, `return` lebih awal | [Fungsi](#/javascript/functions) |
| array kata judul, `[...tasks].sort(…)`, `filter`, `map` | [List, array, dan tuple](#/javascript/collections) |
| `Map` `#tasks` dengan kunci id, hitungan tag | [Map, dictionary, dan set](#/javascript/maps-sets) |
| class `Task` dan `TaskList`, field privat `#` | [Class, struct, dan objek](#/javascript/oop) |
| `run()` hanya butuh objek yang punya `add`, `get`, `sorted`… (duck typing) | [Interface dan generic](#/javascript/interfaces) |
| `TaskError extends Error`, `throw`, `try`/`catch`, `instanceof` | [Error dan exception](#/javascript/errors) |
| di sini satu file; `TaskList` bisa dipindah ke modulnya sendiri dengan `export` | [Modul dan package](#/javascript/modules) |
| `JSON.stringify` di `export` | [File dan format data](#/javascript/files) |
| arrow function yang dioper ke `sort`, `filter`, dan `map` | [Alat fungsional](#/javascript/functional) |
| `[...tasks]` menyalin sebelum mengurutkan; setiap tugas punya array `tags` sendiri | [Memori, referensi, dan mutabilitas](#/javascript/memory) |
| semuanya sinkron: satu perintah selesai sebelum perintah berikutnya dimulai | [Konkurensi](#/javascript/concurrency) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji | [Pengujian](#/javascript/testing) |
| destructuring `const [command, ...args]`, `??`, guard clause | [Idiom JavaScript](#/javascript/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran; apa pun yang bukan tag atau prioritas yang dikenal menjadi bagian judul.

```javascript run
const PRIORITAS = { high: 0, normal: 1, low: 2 };

function pisahAdd(kataKata) {
  const judul = [], tag = [];
  let prioritas = "normal";
  for (const k of kataKata) {
    if (k.startsWith("#") && k.length > 1) tag.push(k.slice(1).toLowerCase());
    else if (k.startsWith("!") && k.slice(1) in PRIORITAS) prioritas = k.slice(1);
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

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul. `in` memeriksa apakah objek punya kunci itu.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Pembandingnya mengurangkan setiap kunci bergiliran dan lanjut dengan `||` hanya jika hasilnya `0` (seri). `true - false` adalah `1`, sehingga tugas yang selesai ditaruh di akhir.

```javascript run
const tugas = [
  { id: 1, selesai: true, prioritas: 0 },
  { id: 2, selesai: false, prioritas: 1 },
  { id: 4, selesai: false, prioritas: 2 },
  { id: 5, selesai: false, prioritas: 0 },
];
const urutan = tugas.toSorted((a, b) => a.selesai - b.selesai || a.prioritas - b.prioritas || a.id - b.id);
console.log(urutan.map((t) => t.id));
```
```output
[ 5, 2, 4, 1 ]
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Hanya `run()` dan satu method baru di `TaskList` yang perlu diubah.
2. Tambahkan kata `due:2026-08-17` yang mengatur tenggat, lalu tampilkan tugas yang lewat tenggat lebih dulu. `new Date("2026-08-17")` mengurai tanggalnya; `Temporal.PlainDate` adalah API yang lebih baru jika tersedia.
3. Di Node.js, simpan tugas ke `tasks.json` setelah setiap perubahan dengan `fs/promises` dan muat saat mulai (pelajaran 15). Tangani file yang belum ada.
4. Pindahkan `Task`, `TaskList`, dan `TaskError` ke `tasks.mjs` dengan `export`, lalu tulis tes `node:test` untuk menambah, menyelesaikan, dan menghapus id yang tidak ada (pelajaran 14 dan 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
