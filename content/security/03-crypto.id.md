---
title: Enkripsi, tanda tangan, dan HTTPS
minutes: 25
summary: Enkripsi dengan satu kunci bersama dan dengan pasangan kunci, tanda tangan digital dan message authentication code, apa yang diberikan HTTPS, token acak, dan aturan emas untuk tidak menciptakan kriptografi sendiri.
---

## Hashing bukan enkripsi

Hash tidak bisa dibalik; **enkripsi** bisa, dengan **kunci** yang tepat. Enkripsi mengubah **plaintext** yang bisa dibaca menjadi **ciphertext** yang tidak bisa dibaca; hanya pemegang kunci yang bisa mendekripsinya. Alat mana yang cocok?

| Tujuan | Alat |
| --- | --- |
| memeriksa kata sandi tanpa menyimpannya | hash lambat dengan salt |
| menjaga data tetap rahasia tapi bisa dibaca nanti | enkripsi |
| membuktikan data tidak diubah dan siapa pengirimnya | MAC atau tanda tangan |

## Satu kunci bersama: enkripsi simetris

Pada enkripsi **simetris**, kunci yang sama mengunci dan membuka, seperti kunci rumah. Cepat, dan dipakai untuk hampir semua data, dengan algoritma seperti AES. Contoh mainan di bawah memakai XOR dengan kunci sepanjang pesannya, hanya untuk menunjukkan ide "kunci yang sama membukanya kembali"; sistem nyata memakai AES lewat library.

```python run
import secrets

message = b"meet at 7"
key = bytes([7, 201, 33, 90, 14, 150, 66, 3, 120])    # secrets.token_bytes(len(message)) di kode nyata
cipher = bytes(m ^ k for m, k in zip(message, key))
plain = bytes(c ^ k for c, k in zip(cipher, key))
print(cipher.hex())
print(plain)
```
```output
6aac442e2ef736234f
b'meet at 7'
```

Bagian tersulit enkripsi simetris adalah berbagi kunci dengan aman: kalau kamu bisa mengirim kunci secara rahasia, kamu juga bisa mengirim pesannya.

## Pasangan kunci: enkripsi asimetris

Kriptografi **asimetris** (public-key) memberi setiap orang sepasang kunci: **public key** yang boleh dimiliki siapa saja dan **private key** yang tidak pernah meninggalkan pemiliknya. Yang dikunci public key hanya bisa dibuka private key. Itu menyelesaikan masalah berbagi kunci: siapa pun bisa mengirim rahasia kepadamu memakai public key-mu. Cara ini lambat, jadi dalam praktiknya dipakai untuk menyepakati kunci simetris baru, yang lalu mengenkripsi datanya.

## Tanda tangan dan MAC: membuktikan siapa dan apa

Dibalik arahnya, pasangan kunci membuktikan **siapa** yang menulis sesuatu: private key membuat **tanda tangan digital**, dan siapa pun bisa memeriksanya dengan public key. Begitulah update software, tag Git, dan sertifikat HTTPS dipercaya.

Di antara pihak yang berbagi rahasia, **message authentication code** (MAC) melakukan tugas yang sama. Server yang membagikan link harus bisa tahu apakah seseorang mengubahnya:

```python run
import hmac, hashlib

SECRET = b"server-side secret, never sent"

def sign(data):
    return hmac.new(SECRET, data.encode(), hashlib.sha256).hexdigest()[:16]

link = "download?file=report.pdf&user=ana"
tag = sign(link)
print(tag)
print(hmac.compare_digest(tag, sign(link)))                                   # tidak diubah
print(hmac.compare_digest(tag, sign("download?file=salaries.pdf&user=ana")))  # diubah
```
```output
63c004b7df4d0928
True
False
```

## Apa yang diberikan HTTPS

Ikon gembok di browser berarti **HTTPS**: koneksinya memakai TLS, yang menggabungkan semua hal di atas. Server membuktikan identitasnya dengan sertifikat bertanda tangan, kedua pihak menyepakati kunci simetris baru dengan kriptografi public-key, lalu semua lalu lintas dienkripsi dan dilindungi dari perubahan. HTTPS melindungi data **di perjalanan**; ia tidak mengatakan apa pun tentang apakah situsnya jujur atau aman.

## Token acak dan aturan emas

Session id, link reset kata sandi, dan API key harus mustahil ditebak. Pakai modul `secrets`, jangan `random`, yang bisa diprediksi:

```python run
import secrets

token = secrets.token_urlsafe(32)
print(len(token), "karakter,", "sekitar 256 bit keacakan")
```
```output
43 karakter, sekitar 256 bit keacakan
```

Aturan emasnya: **jangan pernah menciptakan kriptografi sendiri**. Pakai library dan protokol yang terkenal (TLS, AES-GCM, Ed25519, bcrypt atau Argon2) dengan pengaturan bawaannya. Desain baru buatan ahli pun sering bisa dibobol; jalan yang aman adalah yang membosankan dan sudah ditinjau banyak orang.

<!-- quiz -->
1. Kamu perlu membaca alamat pelanggan lagi nanti tetapi tetap merahasiakannya di database. Apa yang cocok?
   - [ ] Hash lambat
   - [x] Enkripsi dengan kunci yang disimpan di luar database
   - [ ] Base64
   > Hash tidak bisa dibalik; enkripsi bisa, dengan kuncinya.
2. Dalam kriptografi public-key, siapa yang bisa mendekripsi data yang dienkripsi dengan public key-mu?
   - [ ] Siapa pun yang punya public key-mu
   - [x] Hanya kamu, dengan private key-mu
   - [ ] Tidak ada
   > Public key mengunci; hanya private key pasangannya yang membuka.
3. Dari apa MAC atau tanda tangan pada sebuah link melindungi?
   - [x] Seseorang mengubah link tanpa ketahuan
   - [ ] Seseorang membaca link
   - [ ] Link kedaluwarsa
   > Perubahan apa pun membuat pemeriksaannya gagal.
4. Modul mana yang sebaiknya membuat token reset kata sandi?
   - [ ] `random`
   - [x] `secrets`
   - [ ] `hashlib`
   > random memang dirancang bisa diprediksi; secrets memakai keacakan aman dari sistem operasi.
<!-- /quiz -->
