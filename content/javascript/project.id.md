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

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa JavaScript ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList#add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di JavaScript:** `w.slice(1) in PRIORITIES` memeriksa prioritas yang dikenal, `this.#nextId++` memberikan id sekaligus menaikkan penghitungnya, dan `#tasks` adalah `Map` privat.

### 2. Mencari tugas lewat id-nya: `TaskList#get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di JavaScript:** `Number(text.replace(/^#/, ""))` mengubah input yang salah menjadi `NaN`, yang tidak pernah menjadi key di map, jadi satu `if (!task)` menangani bilangan yang salah dan id yang tidak ada.

### 3. Menampilkan tugas sebagai satu baris: `Task#line()`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di JavaScript:** Template literal menyusun barisnya dan `String(this.id).padStart(3)` memberi lebar pada id; `MARKS[this.priority]` mencari tandanya.

### 4. Urutan tampilan: `TaskList#sorted()`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di JavaScript:** Fungsi pembandingnya merangkai ketiga bagian dengan `||`: `Number(a.done) - Number(b.done) || ...`, karena selisih 0 bernilai falsy sehingga berlanjut ke bagian berikutnya.

### 5. Mencari: `TaskList#find(word)`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di JavaScript:** `filter` dengan `includes` dua kali: pada string judul dalam huruf kecil dan pada array tag.

### 6. Statistik: `TaskList#stats()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di JavaScript:** `Math.round` membulatkan persentasenya. Jumlah tag disimpan di `Map`, disebar menjadi array, lalu diurutkan dengan `m - n || a.localeCompare(b)`.

### 7. Ekspor sebagai JSON: `export in run()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di JavaScript:** `JSON.stringify(t)` menulis field tugas sesuai urutan saat constructor mengisinya dan mengurus escape teksnya sendiri.

### 8. Menjalankan satu perintah: `run(tasks, command, args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di JavaScript:** `switch` dengan blok untuk setiap case; `const [first] = args` mengambil argumen pertama atau `undefined`.

### 9. Loop utama: `main()`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di JavaScript:** `prompt()` mengembalikan satu baris, atau `null` di akhir input. `const [command, ...args] = line.split(/\s+/)` memisahkan perintahnya, dan `catch` memeriksa `instanceof TaskError` agar bug sungguhan tetap dilempar.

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
