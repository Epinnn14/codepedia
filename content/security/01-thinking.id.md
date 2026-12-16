---
title: Berpikir seperti penyerang
minutes: 20
summary: Apa yang dilindungi keamanan (kerahasiaan, integritas, ketersediaan), threat modelling dengan empat pertanyaan, attack surface, serta prinsip least privilege dan defence in depth.
---

## Apa yang kita lindungi

Keamanan adalah soal menepati tiga janji, sering disebut **triad CIA**:

- **Kerahasiaan** (confidentiality): hanya orang yang tepat yang bisa membaca data (pesanmu, nilaimu, alamat pelanggan).
- **Integritas** (integrity): tidak ada yang bisa mengubah data tanpa izin (saldo bank, nilai ujian, kode yang kamu deploy).
- **Ketersediaan** (availability): sistem berjalan saat orang membutuhkannya (situs tidak dibuat mati).

Kebanyakan serangan merusak salah satunya, dan kebanyakan pertahanan melindungi salah satunya.

## Empat pertanyaan: threat modelling

Sebelum menulis pertahanan, tanyakan:

1. **Apa yang kita bangun?** Gambar bagian-bagiannya dan alur datanya: browser, server, database, layanan pihak ketiga.
2. **Apa yang bisa salah?** Untuk setiap alur: bisakah seseorang membacanya, mengubahnya, memalsukan identitasnya, atau membanjirinya?
3. **Apa yang akan kita lakukan?** Mencegah, mendeteksi, atau sengaja menerima sebuah risiko.
4. **Apakah sudah cukup baik?** Periksa, uji, dan tinjau lagi saat sistemnya berubah.

Contohnya situs nilai sekolah: siswa tidak boleh membaca nilai siswa lain (kerahasiaan), tidak boleh mengubah nilainya sendiri (integritas), dan situs harus tetap hidup selama minggu ujian (ketersediaan).

## Attack surface

**Attack surface** adalah setiap tempat input masuk ke sistemmu: form, URL, file yang diunggah, cookie, panggilan API, bahkan nama file dan environment variable. **Semua input tidak dipercaya** sampai diperiksa, termasuk input dari front end milikmu sendiri, karena penyerang bisa mengirim request apa pun tanpa memakai halamanmu sama sekali.

```python run
def parse_quantity(text):
    """Terima hanya yang kita harapkan; tolak sisanya dengan pesan yang jelas."""
    if not text.isdigit():
        raise ValueError(f"jumlah harus bilangan bulat, didapat {text!r}")
    qty = int(text)
    if not 1 <= qty <= 99:
        raise ValueError(f"jumlah harus antara 1 dan 99, didapat {qty}")
    return qty

for raw in ["3", "0", "-5", "2; DROP TABLE orders", "1000000"]:
    try:
        print(raw, "->", parse_quantity(raw))
    except ValueError as e:
        print(raw, "-> ditolak:", e)
```
```output
3 -> 3
0 -> ditolak: jumlah harus antara 1 dan 99, didapat 0
-5 -> ditolak: jumlah harus bilangan bulat, didapat '-5'
2; DROP TABLE orders -> ditolak: jumlah harus bilangan bulat, didapat '2; DROP TABLE orders'
1000000 -> ditolak: jumlah harus antara 1 dan 99, didapat 1000000
```

Memeriksa terhadap apa yang **diizinkan** (allow-list: digit, dalam rentang tertentu) jauh lebih aman daripada mencoba mendaftar semua yang dilarang.

## Dua prinsip

- **Least privilege**: beri setiap pengguna, program, dan kunci hanya akses yang dibutuhkan. Script laporan mendapat akun database yang hanya bisa membaca; token CI bisa men-deploy satu situs, bukan seluruh akunmu.
- **Defence in depth**: anggap setiap perlindungan bisa gagal, lalu tambahkan lapisan. Validasi input **dan** pakai query yang aman **dan** batasi akun database **dan** simpan backup.

Keamanan bukan fitur yang ditambahkan di akhir: ia adalah kebiasaan di setiap bab yang sudah kamu baca, dari `.gitignore` untuk rahasia sampai transaksi yang menjaga data tetap konsisten.

<!-- quiz -->
1. Seorang siswa mengubah nilai ujiannya sendiri di database. Janji mana yang dilanggar?
   - [ ] Kerahasiaan
   - [x] Integritas
   - [ ] Ketersediaan
   > Integritas berarti data tidak bisa diubah tanpa izin.
2. Kenapa input dari form situsmu sendiri tetap tidak dipercaya di server?
   - [x] Siapa pun bisa mengirim request langsung ke server, tanpa form
   - [ ] Browser mengubah inputnya
   - [ ] Form selalu lambat
   > Server harus memeriksa semua yang diterimanya, dari mana pun kelihatannya berasal.
3. Script laporan malam hari hanya membaca data. Apa kata least privilege?
   - [ ] Beri akun administrator agar tidak error
   - [x] Beri akun yang hanya bisa membaca
   - [ ] Beri akun yang sama dengan web server
   > Jika script itu disalahgunakan, ia tidak bisa mengubah atau menghapus apa pun.
4. Cara mana yang lebih aman untuk memvalidasi jumlah?
   - [x] Terima hanya bilangan bulat dalam rentang yang diizinkan
   - [ ] Tolak input yang mengandung kata DROP
   - [ ] Terima semuanya dan perbaiki nanti
   > Allow-list menjelaskan apa yang valid; block-list selalu melewatkan sesuatu.
<!-- /quiz -->
