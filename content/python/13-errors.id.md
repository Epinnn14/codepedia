---
title: Error dan exception
level: intermediate
minutes: 30
summary: Menangkap exception dengan try dan except, else dan finally, memunculkan error sendiri, class exception buatan sendiri, chaining, dan kapan memeriksa dulu atau langsung mencoba.
---

## Exception merambat ke atas call stack

Ketika ada yang salah saat program berjalan, Python **memunculkan exception**: objek yang menjelaskan masalahnya. Fungsi yang sedang berjalan berhenti, dan exception itu merambat naik melalui para pemanggilnya sampai ada kode yang **menangkapnya**. Jika tidak ada yang menangkap, program berakhir dan mencetak traceback yang sudah sering kamu lihat.

<!-- diagram: exception-flow -->

## try dan except

Taruh kode yang berisiko di blok `try` dan penanganannya di blok `except` untuk jenis exception yang kamu perkirakan.

```python run stdin="abc\n0\n8\n"
while True:
    teks = input("Bagi 100 dengan: ")
    try:
        n = int(teks)
        print("Hasil:", 100 / n)
        break
    except ValueError:
        print("  Itu bukan bilangan bulat.")
    except ZeroDivisionError:
        print("  Tidak bisa dibagi nol.")
```
```output
Bagi 100 dengan: abc
  Itu bukan bilangan bulat.
Bagi 100 dengan: 0
  Tidak bisa dibagi nol.
Bagi 100 dengan: 8
Hasil: 12.5
```

Tangkap exception **spesifik** yang bisa kamu tangani. `except:` polos atau `except Exception:` juga menelan bug yang tidak kamu duga, seperti nama variabel yang salah ketik, sehingga sangat sulit ditemukan.

## Objek exception

`except SuatuError as e` memberimu objek exception-nya, yang pesannya bisa kamu tampilkan atau catat. Satu `except` bisa menyebut beberapa tipe dalam sebuah tuple.

```python run
data = {"nama": "Rudi"}
for kunci in ["nama", "umur"]:
    try:
        print(kunci, "=", data[kunci])
    except (KeyError, IndexError) as e:
        print(f"tidak ada {e!r} ({type(e).__name__})")
```
```output
nama = Rudi
tidak ada KeyError('umur') (KeyError)
```

## else dan finally

`else` hanya berjalan jika blok `try` tidak memunculkan apa pun, sehingga blok `try` tetap kecil. `finally` berjalan **selalu**, ada error atau tidak, dan menjadi tempat untuk beres-beres seperti menutup koneksi.

```python run
def muat(sumber):
    print(f"membuka {sumber}")
    try:
        if sumber == "rusak":
            raise OSError("disk belum siap")
        isi = f"<data dari {sumber}>"
    except OSError as e:
        print("  gagal:", e)
    else:
        print("  dimuat", isi)
    finally:
        print("  menutup", sumber)

muat("catatan")
muat("rusak")
```
```output
membuka catatan
  dimuat <data dari catatan>
  menutup catatan
membuka rusak
  gagal: disk belum siap
  menutup rusak
```

Dalam praktik kamu jarang menulis `finally` untuk file, karena pernyataan `with` menutupnya untukmu (lihat [File dan format data](#/python/files)).

## Memunculkan exception

`raise` menandai error dari kodemu sendiri. Munculkan sesegera mungkin saat kamu mendeteksi input yang salah, dengan pesan yang menjelaskan apa yang salah; jauh lebih mudah di-debug daripada hasil aneh yang muncul belakangan.

```python run
def tarik(saldo, jumlah):
    if jumlah <= 0:
        raise ValueError(f"jumlah harus positif, didapat {jumlah}")
    if jumlah > saldo:
        raise ValueError(f"saldo tidak cukup: {saldo} < {jumlah}")
    return saldo - jumlah

print(tarik(100, 30))
try:
    tarik(100, 500)
except ValueError as e:
    print("ditolak:", e)
tarik(100, -5)
```
```output
70
ditolak: saldo tidak cukup: 100 < 500
Traceback (most recent call last):
  File "main.py", line 13, in <module>
    tarik(100, -5)
    ~~~~~^^^^^^^^^
  File "main.py", line 3, in tarik
    raise ValueError(f"jumlah harus positif, didapat {jumlah}")
ValueError: jumlah harus positif, didapat -5
```

Baca traceback dari bawah ke atas: baris terakhir adalah error-nya, frame di atasnya menunjukkan jalur yang menuju ke sana, yang paling dalam berada paling bawah.

## Jenis exception buatan sendiri

Untuk error yang menjadi bagian dari programmu, buat class yang mewarisi `Exception`. Pemanggil lalu bisa menangkap tepat error milikmu, dan hierarki kecil membuat mereka bisa menangkap satu keluarga error sekaligus.

```python run
class ErrorToko(Exception):
    """Class dasar untuk error di toko."""

class StokHabis(ErrorToko):
    def __init__(self, barang):
        super().__init__(f"{barang} sedang habis")
        self.barang = barang

class BarangTidakDikenal(ErrorToko):
    pass

stok = {"teh": 0, "kopi": 3}

def beli(barang):
    if barang not in stok:
        raise BarangTidakDikenal(barang)
    if stok[barang] == 0:
        raise StokHabis(barang)
    stok[barang] -= 1
    return f"membeli {barang}"

for barang in ["kopi", "teh", "jus"]:
    try:
        print(beli(barang))
    except StokHabis as e:
        print("maaf,", e, "- coba", [k for k, v in stok.items() if v])
    except ErrorToko as e:
        print("error:", type(e).__name__, e)
```
```output
membeli kopi
maaf, teh sedang habis - coba ['kopi']
error: BarangTidakDikenal jus
```

## Chaining: raise … from …

Ketika kamu menangkap error tingkat rendah lalu memunculkan error yang lebih jelas, pakai `raise ErrorBaru(...) from e`. Traceback lalu menampilkan keduanya, sehingga tidak ada informasi yang hilang.

```python run
def baca_umur(teks):
    try:
        return int(teks)
    except ValueError as e:
        raise ValueError(f"umur harus berupa angka, didapat {teks!r}") from e

baca_umur("dua belas")
```
```output
Traceback (most recent call last):
  File "main.py", line 3, in baca_umur
    return int(teks)
ValueError: invalid literal for int() with base 10: 'dua belas'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "main.py", line 7, in <module>
    baca_umur("dua belas")
    ~~~~~~~~~^^^^^^^^^^^^^
  File "main.py", line 5, in baca_umur
    raise ValueError(f"umur harus berupa angka, didapat {teks!r}") from e
ValueError: umur harus berupa angka, didapat 'dua belas'
```

## Minta maaf atau periksa dulu

Kode Python sering memakai **EAFP** ("lebih mudah minta maaf daripada minta izin"): coba operasinya lalu tangani exception-nya. Alternatifnya, **LBYL** ("periksa sebelum melompat"), memeriksa dulu dengan `if`. EAFP menghindari pemeriksaan ganda dan aman ketika keadaan bisa berubah di antara pemeriksaan dan tindakan (misalnya program lain menghapus sebuah file). Pakai `if` ketika kasusnya umum dan murah diperiksa, seperti `if kunci in d`.

<!-- quiz -->
1. Apa yang terjadi pada exception yang tidak ditangkap `except` mana pun?
   - [ ] Diabaikan dan program berlanjut
   - [x] Program berhenti dan mencetak traceback
   - [ ] Python mencoba baris itu sekali lagi
   > Exception yang tidak tertangkap merambat sampai puncak dan mengakhiri program dengan traceback.
2. Kapan blok `finally` dijalankan?
   - [ ] Hanya ketika terjadi exception
   - [ ] Hanya ketika tidak terjadi exception
   - [x] Selalu, terjadi exception ataupun tidak
   > `finally` untuk beres-beres yang harus terjadi dalam setiap keadaan.
3. Mengapa `except Exception:` di sekitar blok besar adalah kebiasaan buruk?
   - [x] Ia juga menyembunyikan bug tak terduga seperti salah ketik, sehingga sulit ditemukan
   - [ ] Ia lebih lambat daripada tidak menangkap apa pun
   - [ ] Ia tidak bisa menangkap `ValueError`
   > Tangkap exception spesifik yang kamu tahu cara menanganinya, dan biarkan sisanya terlihat.
4. Apa yang ditambahkan `raise B(...) from a`?
   - [ ] Mengubah `a` menjadi `B` diam-diam
   - [x] Mencatat `a` sebagai penyebabnya, sehingga traceback menampilkan kedua error
   - [ ] Mencoba ulang operasi yang memunculkan `a`
   > Chaining menjaga error aslinya tetap terlihat sambil memberi pemanggil error yang lebih jelas.
<!-- /quiz -->
