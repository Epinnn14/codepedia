---
title: Environment, proses, dan paket
minutes: 25
summary: Environment variable dan PATH, menyimpan rahasia di file .env, proses dan cara menghentikannya, package manager, dan virtual environment yang memisahkan library setiap proyek.
---

## Environment variable

Setiap program dimulai dengan sekumpulan nilai teks bernama, yaitu **environment**-nya. Beberapa sudah standar: `HOME` adalah folder home-mu, `USER` namamu, `PATH` tempat program dicari. Kamu bisa mengisi sendiri untuk mengatur sebuah program tanpa mengubah kodenya.

```bash
echo $HOME
export APP_MODE=production     # isi untuk shell ini dan program yang dijalankannya
python3 app.py                 # app.py sekarang bisa membaca APP_MODE
APP_MODE=test python3 app.py   # atau isi untuk satu perintah saja
```

Di Python, `os.environ` menyimpan environment. Pakai `.get` dengan nilai bawaan, karena sebuah variabel bisa saja belum diisi:

```python run
import os

mode = os.environ.get("APP_MODE", "development")
port = int(os.environ.get("PORT", "8000"))
print(f"running in {mode} mode on port {port}")
```
```output
running in development mode on port 8000
```

## PATH: bagaimana shell menemukan program

Ketika kamu mengetik `python3`, shell mencari di folder-folder yang tercantum di `PATH`, berurutan, lalu menjalankan `python3` pertama yang ditemukan. "command not found" biasanya berarti programnya terpasang di folder yang tidak ada di `PATH`. `which python3` menunjukkan yang mana yang akan berjalan.

## Rahasia tempatnya di environment

Password dan API key tidak boleh ditulis di kode atau di-commit. Taruh di environment, sering dimuat dari file `.env` yang tercantum di `.gitignore`:

```bash
# .env (jangan pernah di-commit)
DATABASE_URL=postgres://localhost/shop
API_KEY=sk-test-123
```

Library seperti `python-dotenv` memuat file ini saat program mulai, dan di CI nama-nama yang sama datang dari secrets repository.

## Proses

Program yang sedang berjalan disebut **proses**. `Ctrl+C` menghentikan yang ada di depanmu; `Ctrl+D` mengakhiri input. Untuk mencari dan menghentikan yang lain:

```bash
ps aux | grep python     # proses yang sedang berjalan dan menyebut python
kill 4321                # minta proses 4321 berhenti
kill -9 4321             # paksa, hanya kalau ia tidak merespons
python3 server.py &      # & menjalankannya di latar belakang
```

"Address already in use" saat menyalakan server biasanya berarti salinan lamanya masih berjalan: cari lalu hentikan.

## Paket dan virtual environment

**Package manager** memasang library: `pip` untuk Python, `npm` untuk JavaScript, `apt` atau `brew` untuk alat sistem. Dua proyek bisa butuh versi berbeda dari library yang sama, jadi setiap proyek Python mendapat **virtual environment** sendiri, sebuah folder dengan Python dan paketnya sendiri:

```bash
python3 -m venv .venv            # buat (sekali per proyek)
source .venv/bin/activate        # pakai (Windows: .venv\Scripts\activate)
pip install requests             # terpasang hanya di .venv
pip freeze > requirements.txt    # catat versi persisnya
pip install -r requirements.txt  # di mesin lain: versi yang sama
```

Tambahkan `.venv/` ke `.gitignore` dan commit `requirements.txt`: environment-nya dibangun ulang dari daftar itu, bukan disalin.

<!-- quiz -->
1. Kenapa membaca pengaturan seperti `APP_MODE` dari environment?
   - [x] Kode yang sama bisa berjalan berbeda di laptop, di CI, dan di production tanpa diubah
   - [ ] Environment variable lebih cepat
   - [ ] Python tidak bisa membaca file
   > Konfigurasi berada di luar kode, jadi kodenya tetap sama di mana-mana.
2. Di mana seharusnya API key disimpan?
   - [ ] Di kode sumber, agar tidak pernah hilang
   - [x] Di environment, misalnya file .env yang tidak di-commit
   - [ ] Di README
   > Apa pun yang di-commit bisa dibaca setiap orang yang melihat repository, selamanya.
3. "command not found" untuk program yang baru kamu pasang kemungkinan besar berarti apa?
   - [ ] Programnya rusak
   - [x] Foldernya tidak ada di PATH
   - [ ] Kamu harus me-restart komputer
   > Shell hanya mencari di folder-folder yang tercantum di PATH.
4. Untuk apa virtual environment?
   - [ ] Menjalankan Python di browser
   - [x] Memberi setiap proyek paket dan versi terpasangnya sendiri
   - [ ] Menyembunyikan password
   > Proyek yang butuh versi berbeda dari sebuah library tidak lagi saling mengganggu.
<!-- /quiz -->
