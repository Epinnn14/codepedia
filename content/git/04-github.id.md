---
title: GitHub: kodemu online
minutes: 25
summary: Membuat repository di GitHub, menghubungkannya sebagai remote, push dan pull commit, clone sebuah proyek, dan login dari terminal.
---

## Lokal dan remote

Repository di komputermu adalah yang **lokal**. Salinannya di GitHub adalah **remote**, biasanya bernama `origin`. Kamu membuat commit di lokal, lalu **push** ke GitHub; ketika orang lain sudah push, kamu **pull** commit mereka.

<!-- diagram: git-remote -->

GitHub menambahkan hal yang tidak dimiliki Git sendiri: halaman web untuk setiap proyek, issue, pull request, tes otomatis (bab CI), dan hosting situs web gratis dengan GitHub Pages.

## Menaruh proyek yang sudah ada ke GitHub

Di github.com, pilih **New repository**, beri nama, dan biarkan "Add a README" tidak dicentang kalau kamu sudah punya commit. GitHub lalu menampilkan perintah untuk menghubungkannya:

```bash
git remote add origin https://github.com/sari/todo-app.git
git branch -M main
git push -u origin main
```

`-u` mengingat bahwa `main`-mu berpasangan dengan `origin/main`, jadi setelah itu cukup `git push` dan `git pull`.

## Login dari terminal

GitHub tidak menerima password akunmu di terminal. Cara termudah adalah GitHub CLI, yang membuatmu login lewat browser sekali saja:

```bash
gh auth login           # pilih GitHub.com, HTTPS, dan "Login with a web browser"
```

Di Windows, Git for Windows juga membuka jendela login saat pertama kali push. Kunci SSH adalah pilihan lain yang umum. Apa pun yang kamu pakai, jangan pernah menaruh token atau password di kode atau di commit.

## Push, pull, dan fetch

```bash
git push                # kirim commit barumu ke GitHub
git pull                # ambil commit baru dari GitHub dan gabungkan ke branch-mu
git fetch               # hanya unduh; lihat dulu, gabung nanti
git status              # "Your branch is behind 'origin/main' by 2 commits"
```

`git push` ditolak ketika GitHub punya commit yang belum kamu punya, misalnya setelah teman setim push atau setelah kamu merge pull request di situs. Solusinya `git pull` dulu, selesaikan konflik kalau ada, lalu push lagi. Jangan dipaksa: `git push --force` menimpa commit orang lain.

## Clone sebuah proyek

Untuk mendapat salinan proyek yang sudah ada di GitHub, **clone** proyeknya. Kamu mendapat file dan seluruh riwayatnya, dengan `origin` yang sudah diatur.

```bash
git clone https://github.com/sari/todo-app.git
cd todo-app
git log --oneline
```

Setiap repository sebaiknya punya `README.md` yang menjelaskan proyek apa itu, cara menjalankan, dan cara memakainya, serta `LICENSE` yang menyebut apa yang boleh dilakukan orang lain dengan kodenya. GitHub menampilkan README di halaman depan proyek.

<!-- quiz -->
1. Apa itu `origin`?
   - [x] Nama yang biasa dipakai untuk repository remote, misalnya salinan di GitHub
   - [ ] Commit pertama sebuah proyek
   - [ ] Branch utama
   > `git remote -v` menampilkan daftar remote dan alamatnya.
2. `git push` ditolak dengan pesan "Updates were rejected because the remote contains work that you do not have". Apa yang kamu lakukan?
   - [ ] `git push --force`
   - [x] `git pull`, selesaikan konflik kalau ada, lalu `git push` lagi
   - [ ] Hapus repository lokal
   > Pull membawa commit yang belum kamu punya; memaksa push akan membuangnya.
3. Apa bedanya `git fetch` dan `git pull`?
   - [x] Fetch hanya mengunduh commit baru; pull mengunduh lalu menggabungkannya ke branch-mu
   - [ ] Fetch mengunggah, pull mengunduh
   - [ ] Tidak ada bedanya
   > Fetch adalah versi hati-hati: "lihat dulu".
4. Apa yang kamu dapat dari `git clone`?
   - [ ] Hanya file terbaru
   - [x] File-filenya, seluruh riwayat, dan remote bernama origin
   - [ ] Repository baru yang kosong
   > Hasil clone adalah repository lengkap, siap untuk commit dan push.
<!-- /quiz -->
