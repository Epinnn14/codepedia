---
title: Menyimpan kata sandi
minutes: 30
summary: Kenapa kata sandi tidak pernah disimpan apa adanya, apa yang dilakukan fungsi hash, kenapa hash cepat biasa tidak cukup, salt, key derivation yang lambat, membandingkan dengan aman, dan apa yang bisa dilakukan pengguna (password manager dan login dua langkah).
---

## Jangan pernah simpan kata sandinya

Database bisa bocor: lewat bug, backup yang dicuri, atau ekspor yang ceroboh. Jika kata sandi disimpan seperti yang diketik, semua akun langsung hilang, dan karena orang memakai ulang kata sandi, akun email dan bank mereka juga. Jadi server tidak pernah menyimpan kata sandi, hanya sesuatu yang memungkinkannya **memeriksa** kata sandi.

## Fungsi hash

**Fungsi hash kriptografis** mengubah input apa pun menjadi sidik jari berukuran tetap. Mudah dihitung, tetapi praktis tidak mungkin dibalik, dan perubahan kecil pada input mengubah seluruh output.

```python run
import hashlib

for text in ["sari123", "sari124", "kata sandi yang jauh lebih panjang, tapi panjang hash-nya sama"]:
    print(hashlib.sha256(text.encode()).hexdigest()[:32], len(hashlib.sha256(text.encode()).hexdigest()))
```
```output
ec0dbbe4afd86f8e1c3e9810f5ebd7a1 64
5a59cd3df8ea3cd061bbbadff8a9ca20 64
aa73931a703302bcfc30f1b55db7ad8f 64
```

Saat mendaftar, server menyimpan hash-nya; saat login, server meng-hash yang diketik lalu membandingkan. Kata sandinya sendiri tidak pernah disimpan.

## Kenapa hash biasa tidak cukup

Masih ada dua masalah. Pertama, kata sandi yang sama selalu menghasilkan hash yang sama, jadi penyerang menghitung lebih dulu hash jutaan kata sandi umum lalu tinggal mencari punyamu. Kedua, SHA-256 itu **cepat**: kartu grafis bisa mencoba miliaran tebakan per detik.

<!-- diagram: hash-salt -->

Solusinya:

- **salt**: nilai acak per pengguna, disimpan di samping hash dan dicampurkan ke dalamnya, sehingga kata sandi yang sama menghasilkan hash berbeda dan tabel yang dihitung lebih dulu tidak berguna;
- hash yang **lambat**: ulangi pekerjaannya ribuan kali (atau pakai fungsi yang memang dirancang lambat, seperti bcrypt, scrypt, atau Argon2), sehingga setiap tebakan memakan waktu nyata bagi penyerang.

```python run
import hashlib, hmac, secrets

ROUNDS = 20_000   # sistem nyata memakai jauh lebih banyak, diatur agar butuh sekitar 0,1 detik

def slow_hash(password, salt):
    """PBKDF2 dengan satu blok, ditulis lengkap untuk menunjukkan idenya; pakai library di kode nyata."""
    key = block = hmac.new(password.encode(), salt + b"\x00\x00\x00\x01", hashlib.sha256).digest()
    for _ in range(ROUNDS - 1):
        block = hmac.new(password.encode(), block, hashlib.sha256).digest()
        key = bytes(a ^ b for a, b in zip(key, block))
    return key

salt_ana, salt_budi = b"salt-for-ana-01", b"salt-for-budi-02"   # secrets.token_bytes(16) di kode nyata
print(slow_hash("sunflower", salt_ana).hex()[:24])
print(slow_hash("sunflower", salt_budi).hex()[:24])   # kata sandi sama, hash berbeda
```
```output
1ff3bb181c50ff12204e8d51
e516d184ea069ecce3587d9b
```

Di kode nyata, jangan pernah menulis ini sendiri: pakai `hashlib.pbkdf2_hmac`, atau library seperti `bcrypt` atau `argon2-cffi`, yang sudah memilih pengaturan yang aman.

## Memeriksa kata sandi

Untuk memeriksa login, hitung hash lambat dari kata sandi yang diketik dengan salt milik pengguna itu, lalu bandingkan. Pakai `hmac.compare_digest`, yang memakan waktu sama apa pun inputnya, sehingga penyerang tidak bisa mengetahui dari waktu berapa karakter yang cocok.

```python run
import hashlib, hmac

def check(typed, salt, stored):
    candidate = hashlib.sha256(salt + typed.encode()).digest()   # pengganti hash lambat
    return hmac.compare_digest(candidate, stored)

salt = b"salt-for-ana-01"
stored = hashlib.sha256(salt + b"sunflower").digest()
print(check("sunflower", salt, stored), check("Sunflower", salt, stored))
```
```output
True False
```

Saat login gagal, tulis "email atau kata sandi salah", bukan mana yang salah, dan perlambat atau kunci setelah banyak kegagalan.

## Yang bisa dilakukan pengguna

Kata sandi panjang mengalahkan kata sandi yang rumit, **password manager** membuat kata sandi kuat yang berbeda untuk setiap situs, dan **login dua langkah** (kode dari aplikasi atau security key) menghentikan penyerang yang sudah punya kata sandinya. Sebagai developer, sediakan keduanya, dan jangan pernah membatasi panjang kata sandi menjadi pendek.

<!-- quiz -->
1. Kenapa server menyimpan hash, bukan kata sandinya?
   - [x] Jika database bocor, kata sandinya sendiri tidak terungkap
   - [ ] Hash lebih pendek untuk disimpan
   - [ ] Agar login lebih cepat
   > Server hanya perlu memeriksa kata sandi, bukan mengetahuinya.
2. Apa yang dicegah oleh salt?
   - [ ] Login yang lambat
   - [x] Kata sandi sama yang punya hash sama, dan pencarian di tabel yang dihitung lebih dulu
   - [ ] Pengguna lupa kata sandi
   > Salt acak setiap pengguna membuat setiap hash unik.
3. Kenapa hashing kata sandi sengaja dibuat lambat?
   - [x] Setiap tebakan jadi memakan waktu nyata bagi penyerang, sehingga miliaran tebakan jadi mustahil
   - [ ] Untuk menghemat listrik
   - [ ] Hash cepat kurang akurat
   > Pengguna menunggu sepersekian detik sekali; penyerang menunggu untuk setiap tebakan.
4. Kenapa memakai `hmac.compare_digest` dan bukan `==` untuk membandingkan?
   - [ ] Lebih pendek
   - [x] Waktunya sama apa pun inputnya, jadi waktu tidak membocorkan apa pun
   - [ ] == tidak bisa dipakai untuk bytes
   > == berhenti di byte pertama yang berbeda, dan itu bisa membocorkan informasi.
<!-- /quiz -->
