---
title: Melihat ke belakang dan membatalkan
minutes: 25
summary: Membaca riwayat dengan log dan diff, membuang perubahan yang tidak diinginkan, membatalkan commit dengan aman memakai revert, dan menjauhkan file dari Git dengan .gitignore.
---

## Membaca riwayat

Setiap commit punya **id**, hash heksadesimal panjang seperti `3f2a9c1e...`; tujuh karakter pertamanya sudah cukup untuk menyebutnya. `git log` menampilkan commit dari yang terbaru ke yang terlama.

```bash
git log --oneline
# 9b81d0e Fix the total when the cart is empty
# 4c7e2aa Add a cart with a total price
# 3f2a9c1 Add a first main.py that greets the user

git log --oneline --graph --all     # sama, dengan gambar branch
git show 4c7e2aa                     # satu commit: pesan dan perubahannya
```

## Melihat persis apa yang berubah

`git diff` menampilkan perubahan baris demi baris: baris yang diawali `-` dihapus, baris yang diawali `+` ditambahkan.

```bash
git diff                 # perubahan di folder kerja, belum di-stage
git diff --staged        # perubahan yang sudah di-stage, siap di-commit
git diff 3f2a9c1 9b81d0e # semua perubahan di antara dua commit
```

Membaca `git diff --staged` sebelum setiap commit adalah kebiasaan yang baik: kamu bisa menangkap `print` yang terlupa atau password yang tidak boleh ikut ter-commit.

## Membuang perubahan yang tidak diinginkan

Kalau kamu mengedit file dan ingin mengembalikannya seperti di commit terakhir, `git restore` melakukannya. Kalau kamu men-stage sesuatu karena salah, `git restore --staged` mengeluarkannya dari staging area tanpa menghapus editanmu.

```bash
git restore main.py            # buang editan di main.py (hilang selamanya)
git restore --staged notes.txt # batalkan stage, editan tetap ada di folder
```

Hati-hati dengan yang pertama: perubahan yang belum pernah di-commit tidak bisa dikembalikan.

## Membatalkan commit dengan aman

Untuk membatalkan commit yang sudah ada di riwayat, pakai `git revert`. Perintah ini tidak menghapus apa pun: ia membuat commit **baru** yang melakukan kebalikan dari commit lama. Riwayatnya tetap jujur, dan aman dipakai bahkan setelah commit itu dibagikan ke orang lain.

```bash
git revert 9b81d0e
# [main 1d4f6b3] Revert "Fix the total when the cart is empty"
```

Kamu juga akan menemui `git reset --hard`, yang memundurkan branch dan membuang commit. Perintah ini menulis ulang riwayat, jadi jangan pernah dipakai untuk commit yang sudah di-push ke GitHub; di situ `revert` adalah pilihan yang aman.

## Menjauhkan file dari Git

Beberapa file tidak boleh di-commit: password dan API key, virtual environment, cache, dan hasil build. Daftarkan di file bernama `.gitignore` di folder teratas repository, dan `git status` tidak akan menampilkannya lagi.

```bash
# .gitignore
.env
.venv/
__pycache__/
node_modules/
dist/
*.log
```

Rahasia yang pernah ter-commit tetap ada di riwayat walaupun filenya sudah dihapus. Kalau itu terjadi, segera ganti password atau key-nya, baru hapus filenya.

<!-- quiz -->
1. Di `git diff`, apa arti baris yang diawali `+`?
   - [x] Baris itu ditambahkan
   - [ ] Baris itu dihapus
   - [ ] Baris itu error
   > Plus berarti ditambahkan, minus berarti dihapus.
2. Kamu commit perubahan yang merusak aplikasi dan sudah push. Bagaimana cara aman membatalkannya?
   - [ ] `git reset --hard` lalu push lagi
   - [x] `git revert` commit itu, yang menambahkan commit baru untuk membatalkannya
   - [ ] Hapus repository-nya
   > Revert menjaga riwayat dan aman untuk commit yang mungkin sudah dimiliki orang lain.
3. Apa yang seharusnya ada di `.gitignore`?
   - [ ] Kode sumber utama
   - [x] Rahasia seperti `.env`, dan folder hasil generate seperti `.venv/` dan `node_modules/`
   - [ ] README
   > Abaikan yang rahasia atau bisa dibuat ulang; commit yang dibutuhkan orang untuk membangun proyeknya.
4. Apa yang dilakukan `git restore --staged notes.txt`?
   - [x] Mengeluarkan notes.txt dari staging area dan mempertahankan editanmu
   - [ ] Menghapus notes.txt
   - [ ] Commit notes.txt
   > Perintah ini membatalkan `git add`, bukan pekerjaanmu.
<!-- /quiz -->
