---
title: Branch dan merge
minutes: 30
summary: Mengerjakan ide baru di branch sendiri, berpindah antar-branch, menggabungkan hasilnya kembali, dan menyelesaikan merge conflict dengan tenang.
---

## Branch adalah satu jalur kerja

**Branch** adalah nama yang menunjuk sebuah commit dan bergerak maju setiap kali kamu commit di atasnya. Branch awalnya bernama `main`. Ketika mulai mengerjakan sesuatu yang baru, misalnya fitur atau perbaikan bug, kamu membuat branch untuknya. `main` tetap berjalan normal selama kamu bereksperimen, dan kalau idenya gagal, branch itu tinggal dibuang.

```bash
git branch                  # daftar branch; * menandai branch yang sedang aktif
git switch -c add-search    # buat branch add-search dan pindah ke sana
# ...edit, add, commit seperti biasa...
git switch main             # kembali ke main: file berubah ke versi main
```

**HEAD** adalah istilah Git untuk "posisimu sekarang": branch yang commit-nya kamu lihat di folder.

## Menggabungkan hasilnya kembali

Ketika branch selesai, pindah ke `main` lalu **merge** branch itu ke dalamnya.

```bash
git switch main
git merge add-search
git branch -d add-search    # branch sudah digabung, namanya boleh dihapus
```

Kalau `main` tidak bergerak sejak branch dibuat, Git cukup memajukan `main` ke commit terakhir branch itu: **fast-forward**. Kalau keduanya punya commit baru, Git membuat **merge commit** dengan dua induk yang menyatukan kedua jalur.

## Coba: branch, commit, merge

Terminal latihan ini dimulai dengan dua commit di `main`. Buat branch dengan `git switch -c feature`, buat satu commit di sana, kembali ke `main`, buat satu commit di `main` juga, lalu `git merge feature` dan lihat merge commit menyatukan kedua jalur.

<!-- diagram: git-sim-branch -->

## Merge conflict

Kalau kedua branch mengubah **baris yang sama** di file yang sama, Git tidak tahu versi mana yang benar, jadi ia berhenti dan bertanya padamu. Ini disebut **merge conflict**; hal yang biasa dan tidak berbahaya. Git menandai tempatnya di file:

```bash
git merge add-search
# CONFLICT (content): Merge conflict in main.py
# Automatic merge failed; fix conflicts and then commit the result.
```

```python
<<<<<<< HEAD
TITLE = "My tasks"
=======
TITLE = "Task list"
>>>>>>> add-search
```

Semua yang ada di antara `<<<<<<<` dan `=======` adalah versi di branch-mu sekarang; di antara `=======` dan `>>>>>>>` adalah branch yang masuk. Edit file menjadi versi yang kamu mau, hapus ketiga baris penanda, lalu selesaikan merge-nya:

```bash
git add main.py
git commit                  # Git mengusulkan pesan "Merge branch 'add-search'"
```

Kalau bingung, `git merge --abort` mengembalikan semuanya ke keadaan sebelum merge. Konflik tetap kecil kalau branch berumur pendek dan sering digabung.

<!-- quiz -->
1. Apa itu branch di Git?
   - [x] Nama yang menunjuk sebuah commit dan bergerak maju saat kamu commit
   - [ ] Salinan lengkap folder proyek
   - [ ] Cadangan di GitHub
   > Branch itu murah: hanya sebuah penunjuk, karena itu Git menganjurkan satu branch per pekerjaan.
2. Kapan `git merge` melakukan fast-forward, bukan membuat merge commit?
   - [ ] Selalu
   - [x] Ketika branch saat ini tidak punya commit baru sejak branch lain dibuat
   - [ ] Ketika ada konflik
   > Git cukup memajukan nama branch-nya.
3. Apa penyebab merge conflict?
   - [ ] Dua branch dengan nama berbeda
   - [x] Kedua branch mengubah baris yang sama di file yang sama
   - [ ] Menggabungkan terlalu banyak commit sekaligus
   > Git menggabungkan perubahan di tempat berbeda sendiri; ia hanya bertanya ketika tidak bisa memutuskan.
4. Kamu sedang di tengah konflik yang membingungkan dan ingin mulai lagi. Perintah apa?
   - [ ] `git commit -m "fix"`
   - [x] `git merge --abort`
   - [ ] `git branch -d main`
   > Perintah ini mengembalikan keadaan sebelum merge dimulai.
<!-- /quiz -->
