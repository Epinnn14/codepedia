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
