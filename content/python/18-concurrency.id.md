---
title: Konkurensi
level: advanced
minutes: 40
summary: Mengerjakan beberapa hal sekaligus dengan asyncio (coroutine, task, gather, batas waktu, antrean), dan kapan memakai thread atau proses.
---

## Menunggu dibanding bekerja

Sebagian besar program menghabiskan banyak waktunya untuk **menunggu**: server web menjawab, file dimuat, database membalas. Itu pekerjaan **I/O-bound**. Pekerjaan lain membuat prosesor terus sibuk, seperti mengubah ukuran gambar atau mengolah angka: pekerjaan **CPU-bound**.

- **Konkurensi** berarti beberapa tugas sedang berjalan pada waktu yang sama, bergiliran. Ini mempercepat pekerjaan I/O-bound, karena selagi satu tugas menunggu, tugas lain berjalan.
- **Paralelisme** berarti tugas benar-benar berjalan pada saat yang sama di inti prosesor yang berbeda. Hanya itu yang mempercepat pekerjaan CPU-bound.

Python menyediakan tiga alat: `asyncio` (banyak tugas dalam satu thread, untuk I/O), thread (juga terutama untuk I/O), dan proses (untuk pekerjaan CPU). Halaman ini mengajarkan `asyncio` dengan contoh yang bisa dijalankan; thread dan proses ditunjukkan di akhir sebagai kode untuk dijalankan di komputermu sendiri, karena Python di browser tidak bisa memulai thread.

## Coroutine dan await

`async def` mendefinisikan **fungsi coroutine**. Memanggilnya belum menjalankannya; ia membuat objek coroutine. `await` menjalankan coroutine lain dan, selama coroutine itu menunggu, menyerahkan kendali kembali ke **event loop**, yang menjalankan tugas mana pun yang sudah siap. `asyncio.run(main())` memulai loop dan menjalankan `main` sampai selesai.

<!-- diagram: event-loop -->

```python run
import asyncio
import time

async def ambil(nama, detik):
    print(f"mulai   {nama}")
    await asyncio.sleep(detik)        # pengganti permintaan jaringan
    print(f"selesai {nama}")
    return f"data {nama}"

async def satu_per_satu():
    for nama in ["pengguna", "pesanan", "stok"]:
        await ambil(nama, 0.3)

async def bersamaan():
    hasil = await asyncio.gather(
        ambil("pengguna", 0.3), ambil("pesanan", 0.3), ambil("stok", 0.3)
    )
    print(hasil)

def diukur(tugas):
    t = time.perf_counter()
    asyncio.run(tugas())
    print(f"{tugas.__name__}: {time.perf_counter() - t:.1f} detik")

diukur(satu_per_satu)
print()
diukur(bersamaan)
```
```output
mulai   pengguna
selesai pengguna
mulai   pesanan
selesai pesanan
mulai   stok
selesai stok
satu_per_satu: 0.9 detik

mulai   pengguna
mulai   pesanan
mulai   stok
selesai pengguna
selesai pesanan
selesai stok
['data pengguna', 'data pesanan', 'data stok']
bersamaan: 0.3 detik
```

`gather` menjalankan coroutine secara bersamaan dan mengembalikan hasilnya **sesuai urutan yang kamu berikan**, apa pun urutan selesainya. Tiga penantian 0.3 detik saling tumpang tindih, sehingga semuanya hanya butuh 0.3 detik, bukan 0.9 detik.

## Task

`asyncio.create_task(coro)` menjadwalkan coroutine agar mulai berjalan di latar belakang dan memberimu sebuah **Task** untuk di-await nanti. `TaskGroup` (Python 3.11+) memulai beberapa task dan menunggu semuanya ketika blok `async with` berakhir; jika satu gagal, yang lain dibatalkan.

```python run
import asyncio

async def masak(hidangan, menit):
    await asyncio.sleep(menit / 10)
    print(f"{hidangan} siap")
    return hidangan

async def main():
    async with asyncio.TaskGroup() as dapur:
        nasi = dapur.create_task(masak("nasi", 3))
        sup = dapur.create_task(masak("sup", 2))
        print("keduanya dimulai, menata meja")
    print("disajikan:", nasi.result(), "dan", sup.result())

asyncio.run(main())
```
```output
keduanya dimulai, menata meja
sup siap
nasi siap
disajikan: nasi dan sup
```

## Batas waktu

Jangan pernah menunggu selamanya untuk sesuatu di luar kendalimu. `asyncio.timeout` (atau `wait_for`) membatalkan operasinya dan memunculkan `TimeoutError` ketika waktunya habis.

```python run
import asyncio

async def server_lambat():
    await asyncio.sleep(2)
    return "akhirnya"

async def main():
    try:
        async with asyncio.timeout(0.5):
            print(await server_lambat())
    except TimeoutError:
        print("menyerah setelah 0.5 detik, memakai salinan cache")

asyncio.run(main())
```
```output
menyerah setelah 0.5 detik, memakai salinan cache
```

## Produsen dan konsumen dengan antrean

`asyncio.Queue` mengoper pekerjaan antar-task dengan aman. Produsen melakukan `put`; konsumen melakukan `get`. `join()` menunggu sampai setiap item ditandai selesai.

```python run
import asyncio

async def produsen(antrean):
    for n in range(1, 6):
        await antrean.put(f"pesanan {n}")
        await asyncio.sleep(0.05)

async def pekerja(nama, antrean):
    while True:
        pesanan = await antrean.get()
        await asyncio.sleep(0.12)          # mengemas butuh waktu
        print(f"{nama} mengemas {pesanan}")
        antrean.task_done()

async def main():
    antrean = asyncio.Queue()
    para_pekerja = [asyncio.create_task(pekerja(p, antrean)) for p in ("Ana", "Budi")]
    await produsen(antrean)
    await antrean.join()                   # tunggu sampai semua pesanan selesai
    for p in para_pekerja:
        p.cancel()                         # pekerja berulang selamanya; hentikan

asyncio.run(main())
```
```output
Ana mengemas pesanan 1
Budi mengemas pesanan 2
Ana mengemas pesanan 3
Budi mengemas pesanan 4
Ana mengemas pesanan 5
```

Untuk membatasi berapa banyak task yang melakukan sesuatu sekaligus (misalnya paling banyak 3 unduhan), bungkus bagian itu dengan `async with semafor:` memakai `asyncio.Semaphore(3)`.

## Jangan memblokir loop

Loop hanya bisa berganti task di sebuah `await`. Panggilan biasa yang memblokir seperti `time.sleep` atau perhitungan berat membekukan **semua** task sampai selesai.

```python run
import asyncio
import time

async def detak():
    for _ in range(3):
        print("tik", round(time.perf_counter() - mulai, 1))
        await asyncio.sleep(0.2)

async def tugas_buruk():
    time.sleep(0.6)                   # memblokir seluruh loop
    print("tugas buruk selesai")

async def tugas_baik():
    await asyncio.sleep(0.6)          # memberi kesempatan task lain berjalan
    print("tugas baik selesai")

async def main(tugas):
    await asyncio.gather(detak(), tugas())

for tugas in (tugas_buruk, tugas_baik):
    mulai = time.perf_counter()
    asyncio.run(main(tugas))
```
```output
tik 0.0
tugas buruk selesai
tik 0.6
tik 0.8
tik 0.0
tik 0.2
tik 0.4
tugas baik selesai
```

Dengan `tugas_buruk`, detaknya macet selama 0.6 detik. Untuk kode yang memblokir dan tidak bisa kamu tulis ulang, `await asyncio.to_thread(fungsi, ...)` menjalankannya di thread lain sehingga loop tetap bebas.

## Thread

Thread menjalankan fungsi secara bersamaan di dalam satu proses dan berbagi memorinya. Thread cocok untuk kode I/O-bound yang memakai pustaka biasa yang memblokir. Karena thread berbagi data, dua thread yang memperbarui nilai yang sama bisa saling menyela dan kehilangan pembaruan, jadi lindungi data bersama dengan `Lock`.

```python
import threading
from concurrent.futures import ThreadPoolExecutor
import urllib.request

penghitung = 0
kunci = threading.Lock()

def tambah_banyak():
    global penghitung
    for _ in range(100_000):
        with kunci:                # tanpa kunci, pembaruan bisa hilang
            penghitung += 1

thread_thread = [threading.Thread(target=tambah_banyak) for _ in range(4)]
for t in thread_thread:
    t.start()
for t in thread_thread:
    t.join()                       # tunggu setiap thread selesai
print(penghitung)                  # 400000

def ukuran(url):
    with urllib.request.urlopen(url, timeout=10) as r:
        return url, len(r.read())

daftar_url = ["https://example.com", "https://www.python.org"]
with ThreadPoolExecutor(max_workers=4) as kolam:
    for url, n in kolam.map(ukuran, daftar_url):
        print(url, n)
```

Pada build CPython standar, **Global Interpreter Lock** (GIL) hanya mengizinkan satu thread menjalankan kode Python pada satu waktu, sehingga thread tidak mempercepat kode Python yang CPU-bound. Python 3.13 memperkenalkan build free-threaded opsional tanpa GIL, dan 3.14 menjadikannya didukung resmi; build itu masih unduhan terpisah (`python3.14t`), bukan bawaan.

## Proses untuk pekerjaan CPU-bound

Untuk memakai beberapa inti prosesor bagi perhitungan berat, jalankan pekerjaan di **proses** terpisah. Masing-masing punya interpreter dan memorinya sendiri, sehingga argumen dan hasil disalin di antara mereka.

```python
from concurrent.futures import ProcessPoolExecutor

def hitung_prima(batas):
    return sum(all(n % d for d in range(2, int(n ** 0.5) + 1)) for n in range(2, batas))

if __name__ == "__main__":          # wajib: proses anak meng-import file ini
    with ProcessPoolExecutor() as kolam:
        print(list(kolam.map(hitung_prima, [50_000, 60_000, 70_000, 80_000])))
```

**Memilih:** banyak menunggu jaringan atau disk → `asyncio` (atau thread dengan pustaka yang memblokir); perhitungan berat → proses; campuran → `asyncio` dengan `to_thread` atau kolam proses untuk bagian yang berat.

<!-- quiz -->
1. Apa yang dikembalikan `asyncio.gather(a(), b(), c())`?
   - [ ] Hasil coroutine yang selesai paling dulu
   - [x] List hasil sesuai urutan coroutine diberikan
   - [ ] List hasil sesuai urutan selesainya
   > gather mempertahankan urutan argumen, meskipun coroutine-nya berjalan bersamaan.
2. Mengapa `time.sleep(1)` di dalam `async def` menimbulkan masalah?
   - [x] Ia memblokir event loop, sehingga tidak ada task lain yang bisa berjalan selama satu detik itu
   - [ ] Ia memunculkan error di dalam coroutine
   - [ ] Ia tidur dua kali lebih lama
   > Task hanya bisa berganti di sebuah `await`; pakai `await asyncio.sleep(1)`.
3. Alat mana yang mempercepat kode Python murni yang CPU-bound pada build CPython standar?
   - [ ] asyncio
   - [ ] Thread
   - [x] Proses, misalnya ProcessPoolExecutor
   > GIL hanya mengizinkan satu thread menjalankan Python pada satu waktu; setiap proses punya interpreternya sendiri.
4. Untuk apa sebuah Lock?
   - [ ] Membuat thread mulai lebih cepat
   - [x] Membiarkan hanya satu thread pada satu waktu yang mengubah data bersama
   - [ ] Mencegah program berhenti
   > Tanpanya, langkah baca-ubah-tulis yang bersamaan bisa saling menyela dan kehilangan pembaruan.
<!-- /quiz -->
