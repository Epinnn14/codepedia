---
title: Pengujian
level: advanced
minutes: 35
summary: Memeriksa kode secara otomatis dengan assert, unittest, dan pytest, memilih kasus uji yang baik, menguji error, dan mengganti bagian yang lambat atau tak terduga dengan mock.
---

## Mengapa menulis tes

Tes adalah program kecil yang menjalankan kodemu dengan input yang diketahui lalu memeriksa hasilnya. Tes menangkap kesalahan begitu kamu membuatnya, membuatmu berani mengubah kode (jika tes masih lolos, kamu tidak merusak apa pun yang dicakupnya), dan mendokumentasikan bagaimana sebuah fungsi seharusnya berperilaku.

## assert

`assert kondisi, pesan` tidak melakukan apa pun saat kondisinya benar dan memunculkan `AssertionError` saat salah. Ini adalah balok penyusun setiap tes.

```python run
def baca_harga(teks):
    """'Rp 12.500' -> 12500"""
    angka = teks.removeprefix("Rp").strip().replace(".", "")
    return int(angka)

assert baca_harga("Rp 12.500") == 12500
assert baca_harga("Rp 900") == 900
print("pemeriksaan awal lolos")
assert baca_harga("Rp 1.250.000") == 125000, "jutaan terbaca salah"
```
```output
pemeriksaan awal lolos
Traceback (most recent call last):
  File "main.py", line 9, in <module>
    assert baca_harga("Rp 1.250.000") == 125000, "jutaan terbaca salah"
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: jutaan terbaca salah
```

Di sini yang salah adalah **tesnya**, bukan kodenya: 1.250.000 adalah 1250000. Tes yang gagal berarti "keduanya tidak sepakat"; kamu tetap harus memutuskan mana yang benar.

Jangan memakai `assert` untuk memvalidasi input pengguna di program sungguhan: Python melewati assert saat dijalankan dengan `-O`. Munculkan `ValueError` saja, seperti di [Error dan exception](#/python/errors).

## Memilih kasus uji

Uji kasus yang umum, lalu **tepiannya**: input kosong, nol, satu item, nilai terbesar dan terkecil, nilai yang perlu dibulatkan, dan input tidak valid yang seharusnya memunculkan error. Bug tinggal di tepian.

```python run
def diskon(harga, persen):
    if not 0 <= persen <= 100:
        raise ValueError("persen harus antara 0 dan 100")
    return int(harga * (100 - persen) / 100)

def test_umum():
    assert diskon(200_000, 25) == 150_000

def test_tepian():
    assert diskon(200_000, 0) == 200_000
    assert diskon(200_000, 100) == 0
    assert diskon(0, 50) == 0

def test_bulatkan_setengah_ke_atas():
    assert diskon(999, 50) == 500

def test_persen_tidak_valid():
    try:
        diskon(100, 120)
    except ValueError:
        return
    raise AssertionError("seharusnya ValueError")

daftar_tes = [test_umum, test_tepian, test_bulatkan_setengah_ke_atas, test_persen_tidak_valid]
gagal = 0
for tes in daftar_tes:
    try:
        tes()
        print("LOLOS", tes.__name__)
    except AssertionError:
        gagal += 1
        print("GAGAL", tes.__name__)
print(f"{len(daftar_tes) - gagal} lolos, {gagal} gagal")
```
```output
LOLOS test_umum
LOLOS test_tepian
GAGAL test_bulatkan_setengah_ke_atas
LOLOS test_persen_tidak_valid
3 lolos, 1 gagal
```

Kasus umum lolos, tetapi sebuah tepian menemukan bug sungguhan. Yang tidak bisa diberitahukan oleh runner buatan sendiri ini adalah **apa** yang dikembalikan fungsinya. Framework tes menjalankan tes untukmu dan menampilkan kedua nilai saat berbeda.

## unittest

`unittest` sudah tersedia di Python. Tes adalah method yang namanya diawali `test` di dalam class yang mewarisi `unittest.TestCase`. Method `assert…` miliknya melaporkan nilai-nilai yang berbeda.

```python run
import unittest

def diskon(harga, persen):
    if not 0 <= persen <= 100:
        raise ValueError("persen harus antara 0 dan 100")
    return int(harga * (100 - persen) / 100)

class TesDiskon(unittest.TestCase):
    def test_umum(self):
        self.assertEqual(diskon(200_000, 25), 150_000)

    def test_diskon_penuh(self):
        self.assertEqual(diskon(200_000, 100), 0)

    def test_bulatkan_setengah_ke_atas(self):
        self.assertEqual(diskon(999, 50), 500)

    def test_persen_tidak_valid(self):
        with self.assertRaises(ValueError):
            diskon(100, 120)

# Di komputermu kamu akan menjalankan: python -m unittest
# Di sini kita menjalankan class-nya sendiri lalu mencetak hasilnya.
hasil = unittest.TestResult()
unittest.TestLoader().loadTestsFromTestCase(TesDiskon).run(hasil)
print("menjalankan", hasil.testsRun, "tes")
for tes, jejak in hasil.failures:
    print("GAGAL", tes.id().split(".")[-1])
    print("    " + jejak.strip().splitlines()[-1])
```
```output
menjalankan 4 tes
GAGAL test_bulatkan_setengah_ke_atas
    AssertionError: 499 != 500
```

Sekarang penyebabnya jelas: `999 * 50 / 100` adalah `499.5`, dan `int()` **memotong** pecahannya alih-alih membulatkan. Perbaikannya adalah aritmetika bilangan bulat yang membulatkan setengah ke atas:

```python run
def diskon(harga, persen):
    if not 0 <= persen <= 100:
        raise ValueError("persen harus antara 0 dan 100")
    return (harga * (100 - persen) + 50) // 100

print(diskon(999, 50), diskon(200_000, 25), diskon(1, 50), diskon(1, 51))
```
```output
500 150000 1 0
```

Mengapa bukan `round()`? `round` di Python mengirim nilai tepat setengah ke bilangan **genap** terdekat, sehingga `round(498.5)` adalah 498. Itu benar untuk statistik, tetapi toko biasanya mengharapkan setengah ke atas. Menuliskan harapan itu sebagai tes memaksamu untuk memutuskan.

Di komputermu, `python -m unittest` menemukan file bernama `test*.py`, menjalankan setiap tes, dan mencetak ringkasan:

```text
$ python -m unittest
..F.
======================================================================
FAIL: test_bulatkan_setengah_ke_atas (test_toko.TesDiskon.test_bulatkan_setengah_ke_atas)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "/home/sari/toko/test_toko.py", line 12, in test_bulatkan_setengah_ke_atas
    self.assertEqual(diskon(999, 50), 500)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 499 != 500

----------------------------------------------------------------------
Ran 4 tests in 0.002s

FAILED (failures=1)
```

## pytest

Sebagian besar proyek Python memakai **pytest** (pasang dengan `python -m pip install pytest`). Tes berupa fungsi biasa dengan `assert` biasa; pytest menulis ulang assert itu sehingga kegagalan tetap menampilkan kedua nilai. `parametrize` menjalankan satu tes dengan banyak input, dan `pytest.raises` memeriksa adanya exception.

```python
# test_toko.py
import pytest
from toko import diskon

@pytest.mark.parametrize("harga, persen, harapan", [
    (200_000, 25, 150_000),
    (200_000, 0, 200_000),
    (200_000, 100, 0),
    (999, 50, 500),
])
def test_diskon(harga, persen, harapan):
    assert diskon(harga, persen) == harapan

def test_persen_tidak_valid():
    with pytest.raises(ValueError, match="antara 0 dan 100"):
        diskon(100, 120)
```

```text
$ pytest -q
.....                                                       [100%]
5 passed in 0.01s
```

## Mock: mengganti yang tidak bisa kamu kendalikan

Kode yang memanggil layanan web, membaca jam, atau memilih angka acak sulit diuji: hasilnya berubah dari satu jalan ke jalan berikutnya. Rancang fungsi agar hal-hal itu dioper masuk, atau ganti selama tes dengan `unittest.mock`.

```python run
from unittest import mock
import random

def lempar_dadu():
    return random.randint(1, 6) + random.randint(1, 6)

def tukar(ambil_kurs):
    kurs = ambil_kurs("USD", "IDR")        # di kode sungguhan: permintaan web yang lambat
    return f"$10 = Rp {10 * kurs:,.0f}"

# 1. oper tiruan ke dalam: jenis pengganti uji yang paling sederhana
print(tukar(lambda dasar, tujuan: 16_250))

# 2. tambal fungsi modul selama sebuah blok
with mock.patch("random.randint", side_effect=[6, 5]):
    print("hasil lemparan", lempar_dadu())

# 3. Mock mencatat bagaimana ia dipanggil
tiruan = mock.Mock(return_value=15_900)
print(tukar(tiruan))
tiruan.assert_called_once_with("USD", "IDR")
print("dipanggil dengan", tiruan.call_args.args)
```
```output
$10 = Rp 162,500
hasil lemparan 11
$10 = Rp 159,000
dipanggil dengan ('USD', 'IDR')
```

Mock hanya di batas-batasnya (jaringan, jam, keacakan, file); jika sebuah tes me-mock semuanya, tes itu tidak lagi menguji kodemu.

## Kebiasaan menguji

1. Sebelum memperbaiki bug, tulis tes yang gagal karena bug itu.
2. Perbaiki kode sampai tes itu lolos.
3. Jalankan seluruh rangkaian tes untuk memastikan tidak ada yang rusak.

Tes itu lalu tetap ada dan mencegah bug yang sama kembali. Inilah inti **test-driven development**, yaitu menulis tes sebelum kodenya.

<!-- quiz -->
1. Sebuah tes gagal. Apa yang pasti kamu ketahui?
   - [ ] Fungsinya punya bug
   - [ ] Tesnya punya bug
   - [x] Fungsi dan tesnya tidak sepakat, dan kamu harus mencari tahu mana yang benar
   > Tes yang gagal hanya melaporkan ketidaksepakatan; kadang harapannya yang salah.
2. Mengapa menguji kasus tepian seperti 0, input kosong, atau nilai tepat setengah?
   - [x] Bug paling mungkin berada di batas, yang tidak pernah dicapai input umum
   - [ ] Framework mewajibkan minimal satu kasus tepian
   - [ ] Kasus tepian berjalan lebih cepat
   > Di pelajaran ini kasus umum lolos dan tepian pembulatan menemukan bug-nya.
3. Apa kelebihan `self.assertEqual(a, b)` dibanding `assert a == b` di unittest?
   - [ ] Satu-satunya cara membandingkan angka
   - [x] Saat gagal ia melaporkan kedua nilai, seperti `499 != 500`
   - [ ] Ia mengulang tesnya
   > Melihat nilai sebenarnya biasanya cukup untuk menemukan bug.
4. Kapan mock tepat dipakai?
   - [ ] Untuk setiap fungsi yang dipanggil kode
   - [x] Untuk hal di luar kendalimu, seperti panggilan jaringan, jam, atau angka acak
   - [ ] Hanya untuk kode yang bukan buatanmu
   > Me-mock semuanya berarti tes tidak lagi memeriksa kodemu yang sebenarnya.
<!-- /quiz -->
