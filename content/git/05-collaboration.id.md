---
title: Bekerja bersama di GitHub
minutes: 30
summary: Issue untuk merencanakan pekerjaan, branch dan pull request untuk me-review-nya, fork untuk proyek yang tidak bisa kamu push, melindungi branch utama, dan tag untuk rilis.
---

## Issue: daftar tugas yang bisa dilihat semua orang

Sebuah **issue** menjelaskan satu hal yang perlu dikerjakan: bug, ide, atau pertanyaan. Issue yang baik menyebut apa yang terjadi, apa yang seharusnya terjadi, dan cara mengulanginya. Setiap issue mendapat nomor, misalnya #12, dan pesan commit seperti `Fix the empty cart total (closes #12)` akan menutup issue itu otomatis ketika sampai di `main`.

## Pull request: mengusulkan perubahan

Tim jarang commit langsung ke `main`. Setiap pekerjaan dibuat di branch sendiri, lalu sebuah **pull request** (PR) meminta agar branch itu digabung ke `main`. Di halaman PR orang lain bisa membaca perubahannya baris demi baris, berkomentar, mengusulkan editan, dan menyetujuinya. Tes otomatis juga berjalan di sana, seperti yang ditunjukkan bab berikutnya.

<!-- diagram: pull-request -->

```bash
git switch -c fix-empty-cart
# ...edit, add, commit...
git push -u origin fix-empty-cart
gh pr create --fill          # atau buka tautan yang dicetak Git lalu klik "Create pull request"
```

Ketika PR disetujui dan pemeriksaannya lulus, seseorang mengklik **Merge pull request** di GitHub. Setelah itu semua orang memperbarui `main` lokalnya:

```bash
git switch main
git pull
git branch -d fix-empty-cart
```

## Me-review dengan baik

Review adalah percakapan tentang kode, bukan tentang orangnya. Review yang berguna mengajukan pertanyaan ("Apa yang terjadi kalau list-nya kosong?"), menunjuk baris tertentu, dan memisahkan masalah yang wajib diperbaiki dari saran kecil. Sebagai pembuat, buat PR yang kecil dan jelaskan apa yang kamu ubah dan bagaimana mengetesnya: PR 50 baris di-review dengan teliti, PR 2 000 baris cuma dapat "looks good".

## Fork: berkontribusi ke proyek orang lain

Kamu tidak bisa push ke proyek yang bukan milikmu. **Fork** adalah salinan proyek itu milikmu sendiri di GitHub. Kamu clone fork-mu, push sebuah branch ke sana, lalu membuka pull request dari fork-mu ke proyek aslinya.

```bash
gh repo fork owner/project --clone
cd project
git switch -c improve-readme
# ...commit...
git push -u origin improve-readme
gh pr create
```

## Melindungi branch utama

Di **Settings → Rules → Rulesets**, pemilik repository bisa melindungi `main`: memblokir force push dan penghapusan, mewajibkan pull request sebelum merge, atau mewajibkan tes lulus. Bahkan untuk proyek yang kamu kerjakan sendiri, memblokir force push melindungi riwayat dari salah ketik perintah.

## Tag dan rilis

**Tag** adalah nama permanen untuk satu commit, biasanya nomor versi. Di GitHub sebuah tag bisa dijadikan **release** dengan catatan dan file yang bisa diunduh.

```bash
git tag -a v1.0.0 -m "First public version"
git push origin v1.0.0
```

Nomor versi sering mengikuti **semantic versioning**: `MAJOR.MINOR.PATCH`, dengan perbaikan bug menaikkan PATCH (1.0.1), fitur baru menaikkan MINOR (1.1.0), dan perubahan yang merusak cara pakai lama menaikkan MAJOR (2.0.0).

<!-- quiz -->
1. Apa itu pull request?
   - [ ] Perintah yang mengunduh commit
   - [x] Permintaan untuk menggabungkan satu branch ke branch lain, tempat perubahannya bisa di-review dan dites dulu
   - [ ] Pesan untuk pemilik repository
   > Di sinilah review dan pemeriksaan otomatis terjadi sebelum kode masuk ke main.
2. Kamu ingin memperbaiki salah ketik di proyek open source yang kamu bukan anggotanya. Apa yang kamu lakukan?
   - [x] Fork proyeknya, push sebuah branch ke fork-mu, lalu buka pull request ke proyek asli
   - [ ] Push langsung ke branch main-nya
   - [ ] Kirim seluruh file lewat email ke pemiliknya
   > Fork memberimu salinan yang boleh kamu push.
3. Pesan commit mana yang menutup issue #12 ketika digabung ke main?
   - [ ] `issue 12`
   - [x] `Fix the empty cart total (closes #12)`
   - [ ] `#12 done?`
   > Kata kunci seperti closes, fixes, dan resolves diikuti nomornya akan menautkan dan menutup issue.
4. Sebuah rilis naik dari 1.4.2 ke versi berikutnya setelah hanya ada perbaikan bug. Nomor berapa?
   - [x] 1.4.3
   - [ ] 1.5.0
   - [ ] 2.0.0
   > Perbaikan yang tidak mengubah perilaku yang diandalkan orang menaikkan angka PATCH.
<!-- /quiz -->
