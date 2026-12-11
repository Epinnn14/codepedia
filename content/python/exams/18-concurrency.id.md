---
title: Ujian: Konkurensi
---

<!-- quiz -->
1. Jenis pekerjaan apa yang dipercepat `asyncio`?
   - [ ] Pengolahan angka yang CPU-bound
   - [x] Penantian I/O-bound, seperti permintaan jaringan
   - [ ] Keduanya sama
   > Task bergiliran dalam satu thread; menumpuk waktu tunggu menghemat waktu, tetapi komputasi berat tetap berjalan satu per satu.
2. Dalam urutan apa `asyncio.gather(a(), b())` mengembalikan hasil?
   - [ ] Urutan selesainya
   - [x] Urutan saat dioper
   - [ ] Acak
   > Hasilnya sesuai urutan argumen, apa pun urutan selesainya task.
3. Mengapa `time.sleep(1)` di dalam `async def` bermasalah?
   - [x] Ia memblokir seluruh event loop
   - [ ] Ia memunculkan error
   - [ ] Ia hanya tidur 0.5 detik
   > Task hanya berganti di `await`. Pakai `await asyncio.sleep(1)`.
4. Untuk pekerjaan Python murni yang berat di CPU pada build CPython standar, apa yang paling membantu?
   - [ ] Thread
   - [x] Proses (`ProcessPoolExecutor`)
   - [ ] Lebih banyak `await`
   > GIL hanya mengizinkan satu thread menjalankan Python pada satu waktu; proses terpisah masing-masing punya interpreternya sendiri.
<!-- /quiz -->

<!-- task -->
## Urutan selesai

Setiap baris input berisi nama task dan jeda dalam milidetik (semua jeda berbeda minimal 30 ms). Jalankan semua task **bersamaan** dengan `asyncio`: masing-masing menunggu jedanya dengan `asyncio.sleep` lalu mencetak `done <nama>`. Setelah semua selesai, cetak nama-namanya sesuai urutan input dalam satu baris, seperti yang dikembalikan `asyncio.gather`.

```python starter
import asyncio
import sys

jobs = [(name, int(ms)) for name, ms in (line.split() for line in sys.stdin if line.strip())]


async def task(name: str, ms: int) -> str:
    # tulis kodemu di sini
    return name


async def main():
    results = await asyncio.gather(*(task(n, ms) for n, ms in jobs))
    print(" ".join(results))


asyncio.run(main())
```

```python solution
import asyncio
import sys

jobs = [(name, int(ms)) for name, ms in (line.split() for line in sys.stdin if line.strip())]


async def task(name: str, ms: int) -> str:
    await asyncio.sleep(ms / 1000)
    print("done", name)
    return name


async def main():
    results = await asyncio.gather(*(task(n, ms) for n, ms in jobs))
    print(" ".join(results))


asyncio.run(main())
```

```tests
in:
slow 120
fast 30
mid 70
out:
done fast
done mid
done slow
slow fast mid
---
in:
a 40
b 80
out:
done a
done b
a b
---
in:
only 10
out:
done only
only
```

<!-- explain -->
**Teori.** `asyncio.gather` memulai semua coroutine sekaligus; selagi satu menunggu di `asyncio.sleep`, event loop menjalankan yang lain, sehingga baris "done" muncul sesuai urutan jeda. `gather` tetap mengembalikan hasilnya sesuai urutan coroutine yang kamu oper.

**Praktik.** Sleep-nya harus di-await (`await asyncio.sleep(...)`); memanggil `time.sleep` akan memblokir loop dan membuat task selesai sesuai urutan input. Ubah milidetik ke detik dengan `/ 1000`.
<!-- /task -->

<!-- task -->
## Pekerja dan antrean

Inputnya berisi bilangan bulat, satu per baris. Masukkan semuanya ke `asyncio.Queue`, jalankan 3 task pekerja yang mengambil angka dari antrean dan menambahkan **kuadratnya** ke total bersama, tunggu dengan `queue.join()` sampai setiap angka diproses, lalu cetak totalnya dan berapa angka yang ditangani setiap pekerja, diurutkan dari terbanyak ke tersedikit (misalnya `4 3 3`).

Setiap pekerja harus `await asyncio.sleep(0)` setelah setiap angka agar pekerja lain mendapat giliran.

```python starter
import asyncio
import sys

numbers = [int(line) for line in sys.stdin if line.strip()]


async def main():
    queue: asyncio.Queue[int] = asyncio.Queue()
    total = 0
    handled = [0, 0, 0]
    # tulis kodemu di sini
    print(total)
    print(" ".join(map(str, sorted(handled, reverse=True))))


asyncio.run(main())
```

```python solution
import asyncio
import sys

numbers = [int(line) for line in sys.stdin if line.strip()]


async def main():
    queue: asyncio.Queue[int] = asyncio.Queue()
    total = 0
    handled = [0, 0, 0]

    async def worker(i: int):
        nonlocal total
        while True:
            n = await queue.get()
            total += n * n
            handled[i] += 1
            queue.task_done()
            await asyncio.sleep(0)

    for n in numbers:
        queue.put_nowait(n)
    workers = [asyncio.create_task(worker(i)) for i in range(3)]
    await queue.join()
    for w in workers:
        w.cancel()
    print(total)
    print(" ".join(map(str, sorted(handled, reverse=True))))


asyncio.run(main())
```

```tests
in:
1
2
3
4
5
6
7
8
9
10
out:
385
4 3 3
---
in:
3
4
out:
25
1 1 0
---
in:
-2
2
-2
out:
12
1 1 1
```

<!-- explain -->
**Teori.** Antrean memberikan pekerjaan ke pekerja mana pun yang sedang bebas. `task_done()` menandai satu item selesai, dan `queue.join()` menunggu sampai setiap item yang dimasukkan sudah ditandai. Pekerja berulang tanpa akhir, jadi batalkan setelahnya. Di asyncio hanya satu task yang berjalan pada satu waktu, jadi memperbarui `total` di antara await aman tanpa lock.

**Praktik.** `await asyncio.sleep(0)` menyerahkan giliran ke loop sehingga ketiga pekerja bergantian dan berbagi angka; tanpanya pekerja pertama akan mengambil semuanya. `nonlocal total` membuat fungsi di dalam bisa memperbarui variabel milik `main`.
<!-- /task -->
