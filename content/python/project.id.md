---
title: Catatan Tugas dalam Python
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

1. **`Task`**, sebuah dataclass, menyimpan satu tugas dan tahu cara menampilkan dirinya sebagai satu baris.
2. **`TaskList`** memiliki semua tugas: menambah, mencari, menghapus, mengurutkan, dan menghitung. Ia tidak pernah mencetak; ia mengembalikan nilai atau memunculkan `TaskError`.
3. **`run()`** mengubah satu perintah menjadi baris-baris yang akan dicetak. Hanya di sinilah nama-nama perintah dikenal.
4. **`main()`** membaca input standar, mencetak setiap perintah setelah `>` beserta hasilnya, dan mengubah `TaskError` menjadi baris `error:`.

Karena `TaskList` tidak mencetak apa pun, kamu bisa memasang halaman web atau antarmuka lain di atasnya tanpa mengubahnya, dan kamu bisa mengujinya secara langsung (lihat latihan di bawah).

## Cara kerja setiap bagian

Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa Python ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.

### 1. Menambah tugas: `TaskList.add(words)`

Membaca kata-kata setelah `add` satu per satu dan memasukkan setiap kata ke salah satu dari tiga kelompok: kata yang diawali `#` dan masih ada isinya adalah tag (disimpan dalam huruf kecil), kata berupa `!` diikuti prioritas yang dikenal mengatur prioritas, dan kata lainnya menjadi bagian judul. Jika tidak ada kata judul, ia menolak dengan error alih-alih membuat tugas kosong. Jika ada, tugas mendapat id berikutnya, penghitungnya naik, dan tugas disimpan dengan id itu. Id tidak pernah dipakai ulang, bahkan setelah `remove`, jadi satu nomor selalu berarti tugas yang sama.

**Di Python:** Ketiga kelompok dibuat dalam satu baris (`title, tags, priority = [], [], "normal"`), `w[1:]` memotong karakter pertama, dan `raise TaskError(...)` berhenti dengan pesannya.

### 2. Mencari tugas lewat id-nya: `TaskList.get(text)`

Mengubah apa yang diketik pengguna setelah `done`, `undo`, atau `remove` menjadi sebuah tugas. Awalan `#` diperbolehkan (`done #3`), sisanya harus angka, dan id-nya harus ada. Semua kasus lain menjadi error yang sama, `no task …`, sehingga perintah yang memakainya tidak perlu mengulang pemeriksaan ini masing-masing.

**Di Python:** `int(text.lstrip("#"))` mengubah teksnya. Bilangan yang salah (`ValueError`) dan id yang tidak ada (`KeyError`) ditangkap oleh satu `except`, dan `raise ... from None` membuat error aslinya tidak ikut tampil.

### 3. Menampilkan tugas sebagai satu baris: `Task.line()`

Mengubah satu tugas menjadi baris yang dicetak `list` dan `find`, misalnya `  1 [ ] ! Buy rice and eggs  #home`. Id diberi lebar tiga karakter agar kolomnya sejajar, kotaknya `[x]` untuk tugas selesai dan `[ ]` jika belum, tandanya `!` untuk prioritas high, spasi untuk normal, dan `.` untuk low, lalu tag menyusul setelah dua spasi, masing-masing dengan `#` dipasang kembali.

**Di Python:** f-string mengatur tata letaknya: `{self.id:>3}` meratakan id ke kanan dalam tiga karakter, dan sebuah dict kecil memetakan setiap prioritas ke tandanya.

### 4. Urutan tampilan: `TaskList.sorted()`

Mengembalikan tugas dengan kunci tiga bagian: yang belum selesai sebelum yang selesai, lalu high, normal, low, lalu berdasarkan id, yang juga urutan saat tugas ditambahkan. Setiap bagian baru menentukan jika semua bagian sebelumnya sama. `list`, `find`, dan `export` memakai urutan yang sama ini, jadi program tidak pernah menampilkan tugas yang sama dalam dua urutan berbeda.

**Di Python:** `sorted(..., key=lambda t: (t.done, PRIORITIES[t.priority], t.id))`: tuple dibandingkan item demi item, dan `False` diurutkan sebelum `True`.

### 5. Mencari: `TaskList.find(word)`

Mengubah kata pencarian menjadi huruf kecil sekali saja, lalu menyimpan setiap tugas, sesuai urutan tampilan, yang judulnya (dalam huruf kecil) mengandung kata itu atau yang tag-nya sama persis dengan kata itu. Jadi `find rice` cocok dengan "Buy rice and eggs" dan `find home` cocok dengan tag `#home`, tetapi `find hom` tidak cocok dengan tag itu.

**Di Python:** Satu list comprehension, dengan `in` melakukan kedua pemeriksaan: teks di dalam judul dan keanggotaan di list tag.

### 6. Statistik: `TaskList.stats()`

Menghitung semua tugas dan yang sudah selesai, lalu membulatkan persentasenya menjadi bilangan bulat (setengah dibulatkan ke atas, jadi 1 dari 8 menjadi 13%). Setelah itu ia menghitung berapa kali setiap tag muncul dan menampilkan tag dari yang paling sering ke yang paling jarang, dengan urutan abjad jika jumlahnya sama, sehingga hasilnya selalu sama.

**Di Python:** `sum(t.done for t in ...)` menghitung tugas yang selesai karena `True` bernilai 1, dan `round()` membulatkan persentasenya. Jumlah tag disimpan di dict (`tags.get(tag, 0) + 1`) yang diurutkan dengan kunci `(-jumlah, nama)`.

### 7. Ekspor sebagai JSON: `export in run()`

Menulis setiap tugas, sesuai urutan tampilan, sebagai satu baris JSON: objek dengan `id`, `title`, `priority`, `tags`, dan `done`. Tanda kutip dan backslash di dalam teks harus di-escape (`\"` dan `\\`), jika tidak, judul seperti `Say "hi"` akan mengakhiri string terlalu cepat dan merusak JSON-nya.

**Di Python:** `json.dumps(asdict(t))` mengubah dataclass menjadi dict lalu menjadi JSON; modul `json` yang mengurus escape-nya.

### 8. Menjalankan satu perintah: `run(tasks, command, args)`

Bagian pengarah. Ia melihat kata perintahnya, memeriksa apakah perintah yang butuh argumen sudah mendapatkannya (`usage: done <id>`), memanggil method yang sesuai, lalu mengubah hasilnya menjadi baris-baris untuk dicetak, termasuk pesan untuk hasil kosong seperti `(no tasks)`. Hanya bagian ini yang tahu nama-nama perintah, jadi menambah perintah cukup dengan mengubah bagian ini.

**Di Python:** Rangkaian `if` berdasarkan nama perintah. `[...] or ["(no tasks)"]` memanfaatkan list kosong yang dianggap false untuk memberi pesan kosong.

### 9. Loop utama: `main()`

Membaca satu baris, merapikannya, dan melewatinya jika kosong atau diawali `//`. Jika tidak, baris itu dicetak setelah `> ` agar output terbaca seperti transkrip, dipecah berdasarkan spasi menjadi perintah (dalam huruf kecil) dan argumennya, lalu dijalankan. Error tugas menjadi baris `error:` dan loop berlanjut ke baris berikutnya. Saat input habis, ia mencetak `bye`.

**Di Python:** `for raw in sys.stdin` membaca baris demi baris, `command, *args = line.split()` membongkar kata pertama dan sisanya, dan `if __name__ == "__main__"` menjalankan `main()` hanya saat file dijalankan langsung.

## Tempat setiap pelajaran muncul

| Di dalam kode | Pelajaran |
| --- | --- |
| `print`, docstring modul, komentar | [Pengenalan dan program pertama](#/python/intro) |
| `next_id`, `PRIORITIES` ditulis sebagai konstanta | [Variabel, nilai, dan tipe](#/python/variables) |
| `round(100 * done / total)`, `and`, `or`, perbandingan di kunci urutan | [Operator dan ekspresi](#/python/operators) |
| f-string dengan `{self.id:>3}`, `strip`, `split`, `join`, `lstrip("#")` | [String dan teks](#/python/strings) |
| membaca `sys.stdin` baris demi baris | [Input dan output](#/python/input-output) |
| rangkaian `if command == …` di `run()` | [Percabangan](#/python/conditionals) |
| `for w in words`, list comprehension di `find` dan `list` | [Perulangan](#/python/loops) |
| `run()` dan `main()`, argumen bawaan, `return` lebih awal | [Fungsi](#/python/functions) |
| list kata-kata judul, `sorted(…, key=…)` | [List, array, dan tuple](#/python/collections) |
| `self.tasks` sebagai dict dengan kunci id, hitungan tag | [Map, dictionary, dan set](#/python/maps-sets) |
| class `Task` dan `TaskList` | [Class, struct, dan objek](#/python/oop) |
| type hint seperti `list[Task]` dan `dict[int, Task]` | [Interface dan generic](#/python/interfaces) |
| `TaskError`, `try`/`except`, `raise … from None` | [Error dan exception](#/python/errors) |
| `import json`, `import sys`, `if __name__ == "__main__"` | [Modul dan package](#/python/modules) |
| `json.dumps` di `export` | [File dan format data](#/python/files) |
| kunci urutan `lambda`, `sum(t.done for t in …)` | [Alat fungsional](#/python/functional) |
| `field(default_factory=list)` alih-alih `[]` yang dipakai bersama | [Memori, referensi, dan mutabilitas](#/python/memory) |
| `TaskList` tidak pernah mencetak, sehingga mudah diuji | [Pengujian](#/python/testing) |
| dataclass, unpacking `command, *args = line.split()`, guard clause | [Idiom Pythonic](#/python/idioms) |

## Lebih dekat: mengurai perintah

`add` harus memisahkan judul dari tag dan prioritas. Setiap kata diperiksa bergiliran; apa pun yang bukan tag atau prioritas yang dikenal menjadi bagian judul.

```python run
PRIORITAS = {"high": 0, "normal": 1, "low": 2}

def pisah_add(kata_kata):
    judul, tag, prioritas = [], [], "normal"
    for k in kata_kata:
        if k.startswith("#") and len(k) > 1:
            tag.append(k[1:].lower())
        elif k.startswith("!") and k[1:] in PRIORITAS:
            prioritas = k[1:]
        else:
            judul.append(k)
    return " ".join(judul), tag, prioritas

print(pisah_add("Beli beras #Rumah !high".split()))
print(pisah_add("Bayar 100! tagihan #".split()))
```
```output
('Beli beras', ['rumah'], 'high')
('Bayar 100! tagihan #', [], 'normal')
```

Baris kedua menunjukkan kasus tepian: `100!` bukan prioritas dan `#` sendirian bukan tag, jadi keduanya tetap di judul.

## Lebih dekat: urutan tampilan

`list` menampilkan tugas yang belum selesai lebih dulu, lalu high sebelum normal sebelum low, lalu yang paling lama lebih dulu. Tuple sebagai kunci urutan melakukannya dalam satu langkah, karena tuple dibandingkan item demi item dan `False` diurutkan sebelum `True`.

```python run
tugas = [
    {"id": 1, "selesai": True, "prioritas": 0},
    {"id": 2, "selesai": False, "prioritas": 1},
    {"id": 4, "selesai": False, "prioritas": 2},
    {"id": 5, "selesai": False, "prioritas": 0},
]
urutan = sorted(tugas, key=lambda t: (t["selesai"], t["prioritas"], t["id"]))
print([t["id"] for t in urutan])
```
```output
[5, 2, 4, 1]
```

## Latihan

1. Tambahkan perintah `rename <id> <judul baru>`. Hanya `run()` dan satu method baru di `TaskList` yang perlu diubah.
2. Tambahkan kata `due:2026-08-17` yang mengatur tenggat, lalu tampilkan tugas yang lewat tenggat lebih dulu. Modul `datetime` bisa mengurai tanggalnya.
3. Simpan tugas ke `tasks.json` setelah setiap perubahan dan muat saat mulai (pelajaran 15). Tangani file yang belum ada.
4. Tulis tes `unittest` khusus untuk `TaskList`: menambah, menyelesaikan, menghapus id yang tidak ada (pelajaran 19).

Program lengkapnya ada di bawah. Inputnya sudah terisi; ubah perintahnya lalu jalankan lagi.
