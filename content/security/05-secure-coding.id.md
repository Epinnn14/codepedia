---
title: Menulis kode yang gagal dengan aman
minutes: 25
summary: Pesan error yang membantu pengguna tetapi tidak membantu penyerang, logging tanpa rahasia, batas terhadap banjir request dan tebakan, menjaga dependency tetap terbaru, dan checklist singkat dari OWASP Top Ten.
---

## Gagal dengan aman

Ketika sesuatu salah, program harus berakhir dalam keadaan **aman**: menolak akses alih-alih mengizinkan, berhenti alih-alih melanjutkan dengan data yang baru setengah diperiksa.

```python run
def can_edit(user, document):
    try:
        return document["owner"] == user["id"] or "editor" in user["roles"]
    except (KeyError, TypeError):
        return False   # data yang hilang berarti tidak, bukan ya

print(can_edit({"id": 7, "roles": []}, {"owner": 7}))
print(can_edit({"id": 7, "roles": []}, {"owner": 8}))
print(can_edit({"id": 7}, {"owner": 8}))           # roles tidak ada
print(can_edit(None, {"owner": 8}))               # belum login
```
```output
True
False
False
False
```

## Error: membantu pengguna, tidak berguna bagi penyerang

Traceback lengkap di browser memberi tahu penyerang nama file, versi library, dan query-mu. Tampilkan pesan singkat dan sebuah id kepada pengguna; simpan detailnya di log server, tempat kamu bisa mencarinya dengan id itu.

```python run
import traceback

def handle_request(request_id):
    try:
        1 / 0
    except Exception:
        details = traceback.format_exc().splitlines()[-1]
        print("LOG", request_id, details)            # detail lengkap, hanya di server
        return f"Terjadi kesalahan. Coba lagi, atau sebutkan {request_id} ke tim support."

print(handle_request("E-7F3A"))
```
```output
LOG E-7F3A ZeroDivisionError: division by zero
Terjadi kesalahan. Coba lagi, atau sebutkan E-7F3A ke tim support.
```

## Log tanpa rahasia

Log dibaca banyak orang dan disimpan lama, jadi jangan pernah mencatat kata sandi, token, nomor kartu lengkap, atau data pribadi yang tidak kamu perlukan. Catat **apa yang terjadi** (siapa, apa, kapan, hasilnya), dan samarkan yang harus tetap rahasia:

```python run
def mask(value, keep=4):
    return "*" * max(0, len(value) - keep) + value[-keep:]

print("pembayaran ok, kartu", mask("4111111111111111"), "untuk user 42")
print("panggilan API dengan key", mask("sk-live-9f8e7d6c5b4a", keep=4))
```
```output
pembayaran ok, kartu ************1111 untuk user 42
panggilan API dengan key ****************5b4a
```

## Batas

Apa pun yang bisa diulang penyerang dengan murah, akan mereka ulang: percobaan login, email reset kata sandi, pencarian yang berat, unggahan. Beri **batas**: ukuran maksimum untuk input dan unggahan, timeout untuk pekerjaan lambat, dan rate limit per pengguna atau alamat, dengan jeda yang makin lama setelah login gagal.

## Dependency

Sebagian besar kodemu adalah kode orang lain: library dan library milik library itu. Celah yang sudah dikenal di versi lama adalah jalan masuk paling mudah. Simpan lock file, biarkan Dependabot (dari jalur Git) mengusulkan update, baca security advisory untuk yang kamu pakai, dan hapus library yang tidak lagi dibutuhkan.

## Checklist dari OWASP Top Ten

OWASP Top Ten mendaftar celah web serius yang paling umum. Versi singkat yang bisa kamu cocokkan dengan proyekmu sendiri:

- **Kontrol akses** diperiksa di server, untuk setiap objek (bab sebelumnya).
- **Kriptografi** memakai library standar, HTTPS di mana-mana, kata sandi di-hash lambat dengan salt.
- **Injeksi** dicegah dengan parameter dan escaping.
- **Desain yang aman**: threat model sebelum membangun, least privilege, defence in depth.
- **Konfigurasi**: tidak ada kata sandi bawaan, mode debug mati di production, rahasia di environment.
- **Komponen** selalu diperbarui.
- **Login**: rate limit, login dua langkah, reset kata sandi yang aman.
- **Integritas** update dan pipeline: rilis bertanda tangan, branch yang dilindungi, CI yang ditinjau.
- **Logging dan monitoring** yang akan menyadari serangan, tanpa mencatat rahasia.
- **Request dari server** ke alamat yang diambil dari input pengguna dianggap berbahaya.

<!-- quiz -->
1. Sebuah pemeriksaan izin gagal karena satu field tidak ada. Apa yang harus dikembalikan?
   - [x] False: kalau ragu, tolak
   - [ ] True, supaya pengguna tidak terblokir
   - [ ] Apa pun yang dikembalikan pemeriksaan terakhir
   > Gagal dengan aman berarti jawaban yang hilang adalah tidak.
2. Kenapa pengguna tidak boleh melihat traceback lengkap?
   - [ ] Terlalu panjang
   - [x] Isinya membocorkan detail internal yang membantu penyerang; tempatnya di log server
   - [ ] Browser tidak bisa menampilkannya
   > Beri pengguna pesan singkat dan id yang terhubung ke detail di log.
3. Mana yang boleh ditulis ke log?
   - [ ] Kata sandi yang diketik pengguna
   - [x] Bahwa user 42 berhasil login pukul 10:02
   - [ ] API key lengkap
   > Catat kejadian, bukan rahasia.
4. Menurut kebanyakan laporan, apa jalan masuk paling mudah bagi penyerang?
   - [ ] Membobol enkripsi modern
   - [x] Celah yang sudah dikenal di dependency usang dan pemeriksaan akses yang hilang
   - [ ] Menebak token 256 bit
   > Kesalahan membosankan, bukan matematika canggih, yang menyebabkan kebanyakan kebocoran.
<!-- /quiz -->
