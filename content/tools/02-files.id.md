---
title: Bekerja dengan file
minutes: 25
summary: Membuat folder dan file, menyalin, memindahkan, dan mengganti nama, menghapus permanen dengan rm, melihat isi file dengan cat, head, dan tail, serta memilih banyak file sekaligus dengan wildcard.
---

## Membuat

```bash
mkdir notes              # folder baru
mkdir -p a/b/c           # -p: buat juga folder-folder di atasnya
touch todo.txt           # file kosong (atau memperbarui waktu file yang sudah ada)
echo "buy rice" > todo.txt
```

`echo` mencetak teksnya, dan `>` mengirim output itu ke sebuah file alih-alih ke layar. Bab berikutnya menjelaskan `>` lebih lengkap.

## Menyalin, memindahkan, mengganti nama

`cp` menyalin dan `mv` memindahkan. Mengganti nama sebenarnya memindahkan ke nama baru di folder yang sama.

```bash
cp todo.txt todo-backup.txt   # salinan dengan nama baru
cp -r notes notes-old         # -r (rekursif): salin folder beserta seluruh isinya
mv todo.txt notes/            # pindahkan ke dalam folder
mv notes/todo.txt notes/list.txt   # ganti nama
```

Kalau targetnya folder, file tetap dengan namanya dan masuk ke dalamnya; kalau bukan, target adalah nama barunya. Hati-hati: `cp` dan `mv` menimpa file bernama sama tanpa bertanya. `mv -i` bertanya dulu.

## Menghapus itu permanen

`rm` menghapus file dan `rm -r` menghapus folder beserta seluruh isinya. **Tidak ada recycle bin**: yang dihapus `rm` hilang.

```bash
rm todo-backup.txt
rm -r notes-old
```

Sebelum `rm -r`, jalankan `ls` pada path yang sama untuk melihat persis apa yang akan dihapus. Jangan pernah menjalankan `rm -rf` pada path yang belum kamu baca dua kali, dan jangan sebagai administrator kecuali benar-benar yakin.

## Melihat isi file

```bash
cat README.md          # seluruh file
head -n 5 sales.csv    # 5 baris pertama
tail -n 20 server.log  # 20 baris terakhir
tail -f server.log     # terus tampilkan baris baru yang ditambahkan (Ctrl+C untuk berhenti)
less big.log           # gulir file yang panjang, q untuk keluar
```

`head` adalah cara tercepat melihat bentuk sebuah file data, dan `tail -f` adalah cara memantau log server secara langsung.

## Banyak file sekaligus: wildcard

Shell mengembangkan `*` menjadi setiap nama yang cocok sebelum perintahnya berjalan: `*` cocok dengan teks apa pun, `?` tepat satu karakter.

```bash
ls *.csv               # semua file CSV di sini
cp data/*.csv backup/  # salin semuanya
rm *.tmp               # hapus setiap file .tmp (cek dulu dengan ls *.tmp!)
```

Berlatih di sini: buat folder, tulis file ke dalamnya, salin dan ganti namanya, lihat isinya, lalu hapus lagi.

<!-- diagram: shell-sim -->

<!-- quiz -->
1. Bagaimana mengganti nama `draft.txt` menjadi `final.txt`?
   - [x] `mv draft.txt final.txt`
   - [ ] `cp draft.txt final.txt`
   - [ ] `rename draft.txt`
   > Memindahkan ke nama baru di folder yang sama adalah mengganti nama; cp akan menyisakan file lama juga.
2. Apa yang terjadi pada file yang dihapus dengan `rm`?
   - [ ] Masuk ke recycle bin
   - [x] Hilang; tidak bisa dibatalkan
   - [ ] Disembunyikan
   > Karena itu periksa path-nya dengan ls sebelum rm, dan karena itu riwayat Git sangat berharga.
3. Perintah mana yang menampilkan baris-baris pertama file besar?
   - [ ] `cat`
   - [x] `head`
   - [ ] `tail`
   > head menampilkan awalnya (10 baris secara bawaan, -n untuk memilih); tail menampilkan akhirnya.
4. Apa yang ditampilkan `ls *.py`?
   - [ ] File bernama *.py
   - [x] Setiap file di folder ini yang namanya diakhiri .py
   - [ ] Setiap file Python di komputer
   > Shell mengembangkan wildcard menjadi nama-nama yang cocok di folder saat ini.
<!-- /quiz -->
