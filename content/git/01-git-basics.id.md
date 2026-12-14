---
title: Git: menyimpan versi kodemu
minutes: 25
summary: Untuk apa version control, mengatur Git sekali saja, dan alur sehari-hari: mengubah file, menaruhnya di staging, lalu commit sebuah snapshot dengan pesan yang jelas.
---

## Kenapa perlu version control

Tanpa version control, proyek berakhir sebagai `final.py`, `final2.py`, dan `final-beneran.py`, dan tidak ada yang tahu mana yang jalan. **Git** menyimpan seluruh riwayat sebuah folder: setiap versi yang disimpan, siapa yang membuatnya, kapan, dan kenapa. Kamu bisa kembali ke versi mana pun, melihat persis apa yang berubah, dan mencoba ide baru tanpa merusak yang sudah jalan.

Git berjalan di komputermu sendiri dan bisa dipakai tanpa internet. **GitHub**, yang dibahas di bab berikutnya, adalah situs web yang menyimpan salinan riwayat Git-mu secara online agar orang lain bisa melihat dan ikut bekerja.

## Mengatur Git sekali saja

Pasang Git dari git-scm.com (di Windows, "Git for Windows" sekaligus memberi Git Bash, terminal tempat semua perintah di jalur ini bisa dijalankan). Lalu beri tahu Git siapa kamu; nama dan email ini ditulis ke setiap commit yang kamu buat:

```bash
git --version
git config --global user.name "Sari Wulandari"
git config --global user.email "sari@example.com"
git config --global init.defaultBranch main
```

Pakai email akun GitHub-mu, agar GitHub bisa menautkan commit-mu ke profilmu. `--global` berarti pengaturan ini berlaku untuk semua proyek di komputer ini.

## Mengubah folder menjadi repository

**Repository** (repo) adalah folder yang riwayatnya disimpan Git. `git init` membuatnya: perintah ini menambahkan folder tersembunyi `.git` tempat riwayat disimpan. File-filemu sendiri tetap di tempatnya.

```bash
mkdir todo-app
cd todo-app
git init
git status
```

`git status` adalah perintah yang paling sering akan kamu ketik. Perintah ini memberi tahu kamu sedang di branch mana dan file mana yang berubah. Jalankan setiap kali kamu ragu apa yang dilihat Git.

## Tiga tempat: folder kerja, staging area, riwayat

Git memandang pekerjaanmu dalam tiga tempat. Kamu mengedit file di **folder kerja**. Ketika sebuah perubahan sudah siap, kamu menaruhnya di **staging area** dengan `git add`. Lalu `git commit` mengambil semua yang ada di staging area dan menyimpannya sebagai satu snapshot di **riwayat**.

<!-- diagram: git-areas -->

Staging area memungkinkanmu memilih apa yang masuk ke sebuah commit. Kalau kamu memperbaiki bug sekaligus mulai membuat fitur baru, kamu bisa men-stage dan commit perbaikannya saja, sehingga setiap commit hanya mengerjakan satu hal.

```bash
echo "print('hello')" > main.py
git status                 # main.py berstatus "untracked"
git add main.py            # stage
git status                 # "Changes to be committed"
git commit -m "Add a first main.py that greets the user"
git log --oneline          # 3f2a9c1 Add a first main.py that greets the user
```

`git add .` men-stage semua file yang berubah di folder sekaligus, praktis, tetapi cek `git status` dulu agar tidak ada yang ikut masuk tanpa sengaja.

## Coba: alur sehari-hari

Ketik perintahnya di terminal latihan ini. Ini simulasi kecil Git yang berjalan di halaman, jadi tidak ada yang berubah di komputermu. Mulai dengan `edit main.py`, lalu `git status`, `git add main.py`, dan `git commit -m "..."`, dan lihat file berpindah di antara tiga tempat itu.

<!-- diagram: git-sim -->

## Menulis pesan commit yang baik

Pesan commit adalah catatan untuk dirimu di masa depan dan timmu. Pesan yang baik menyebut **apa** yang dilakukan commit itu, dalam bentuk perintah, seolah melengkapi kalimat "Commit ini akan ...". Pesan commit biasanya ditulis dalam bahasa Inggris:

- `Add a search box to the task list`, bukan `update`
- `Fix the total when the cart is empty`, bukan `fixed stuff`
- `Rename calc() to total_price()`, bukan `changes`

Commit kecil dengan pesan yang jelas memudahkan mencari kapan sebuah bug muncul dan membatalkan satu perubahan tanpa kehilangan yang lain.

<!-- quiz -->
1. Apa yang dilakukan `git add main.py`?
   - [ ] Menyimpan main.py ke GitHub
   - [x] Menaruh perubahan main.py saat ini di staging area, siap untuk commit berikutnya
   - [ ] Membuat file baru bernama main.py
   > Add men-stage perubahan; hanya `git commit` yang menyimpannya di riwayat.
2. Perintah mana yang menampilkan file yang berubah dan apa yang sudah di-stage?
   - [x] `git status`
   - [ ] `git commit`
   - [ ] `git init`
   > `git status` adalah pertanyaan aman yang tidak mengubah apa pun: "apa yang dilihat Git sekarang?".
3. Kenapa `user.email` diisi email akun GitHub-mu?
   - [ ] Git tidak mau jalan kalau tidak
   - [x] Agar GitHub bisa menautkan commit-mu ke profilmu
   - [ ] Agar commit lebih cepat
   > Nama dan email ditulis ke setiap commit; GitHub mencocokkan email itu dengan sebuah akun.
4. Pesan commit mana yang paling berguna?
   - [ ] `update`
   - [ ] `fixed it`
   - [x] `Fix the total when the cart is empty`
   > Pesan ini menyebut apa yang berubah dan kenapa itu penting, jadi mudah dicari dan dipahami nanti.
<!-- /quiz -->
