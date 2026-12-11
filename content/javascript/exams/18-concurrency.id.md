---
title: Ujian: Konkurensi
---

<!-- quiz -->
1. Mana yang berjalan lebih dulu: `.then` dari promise yang sudah resolved atau `setTimeout` 0 ms?
   - [ ] Timer-nya
   - [x] Callback promise-nya
   - [ ] Acak
   > Microtask (callback promise) berjalan sebelum task berikutnya (timer).
2. Apa yang dilakukan `Promise.all` ketika satu promise ditolak?
   - [ ] Menunggu yang lain dan mengabaikannya
   - [x] Langsung ditolak dengan error itu
   - [ ] Mencobanya lagi
   > Pakai `Promise.allSettled` untuk menunggu semuanya apa pun hasilnya.
3. Apakah `async` membuat fungsi berjalan di thread lain?
   - [ ] Ya
   - [x] Tidak; ia mengembalikan promise dan bisa `await`, di thread yang sama
   - [ ] Hanya di Node.js
   > Pekerjaan paralel butuh Web Worker atau worker thread.
4. Apa akibat loop sinkron yang panjang pada timer?
   - [ ] Tidak ada
   - [x] Menundanya sampai loop selesai
   - [ ] Membatalkannya
   > Event loop tidak bisa menjalankan callback selama kodemu sedang berjalan.
<!-- /quiz -->

<!-- task -->
## Urutan selesai

Setiap baris berisi nama task dan jeda dalam milidetik (semua jeda berbeda minimal 30 ms). Mulai semua task **bersamaan**: masing-masing menunggu jedanya dengan promise di sekitar `setTimeout` lalu mencetak `done <nama>`. Setelah semua selesai, cetak nama-namanya sesuai urutan input dalam satu baris, seperti yang dikembalikan `Promise.all`.

```javascript starter
const jobs = [];
let line;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push({ name, ms: Number(ms) });
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function task(name, ms) {
  // tulis kodemu di sini
  return name;
}
const results = await Promise.all(jobs.map((j) => task(j.name, j.ms)));
console.log(results.join(" "));
```

```javascript solution
const jobs = [];
let line;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push({ name, ms: Number(ms) });
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function task(name, ms) {
  await sleep(ms);
  console.log("done", name);
  return name;
}
const results = await Promise.all(jobs.map((j) => task(j.name, j.ms)));
console.log(results.join(" "));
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
**Teori.** `jobs.map((j) => task(...))` langsung memulai setiap task; masing-masing menunggu timer-nya sendiri, sehingga baris "done" muncul sesuai urutan jeda. `Promise.all` menyimpan hasilnya sesuai urutan array input.

**Praktik.** Melakukan await di dalam loop `for` (`for (const j of jobs) await task(...)`) akan menjalankannya satu per satu, sesuai urutan input, dan butuh waktu sebanyak jumlah semua jeda.
<!-- /task -->

<!-- task -->
## Konkurensi terbatas

Baris pertama berisi batas `k`, baris-baris berikutnya pekerjaan `nama ms`. Jalankan pekerjaannya sehingga **paling banyak `k` berjalan bersamaan**: mulai `k` yang pertama; setiap kali satu selesai, mulai yang berikutnya sesuai urutan input. Setiap pekerjaan mencetak `start <nama>` saat dimulai dan `done <nama>` saat selesai. Terakhir cetak `max <m>`, jumlah pekerjaan terbanyak yang pernah berjalan sekaligus.

```javascript starter
const k = Number(prompt());
const jobs = [];
let line;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push({ name, ms: Number(ms) });
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
let running = 0;
let max = 0;
// tulis kodemu di sini
console.log("max", max);
```

```javascript solution
const k = Number(prompt());
const jobs = [];
let line;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push({ name, ms: Number(ms) });
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
let running = 0;
let max = 0;
let next = 0;
async function worker() {
  while (next < jobs.length) {
    const job = jobs[next++];
    running++;
    max = Math.max(max, running);
    console.log("start", job.name);
    await sleep(job.ms);
    console.log("done", job.name);
    running--;
  }
}
await Promise.all(Array.from({ length: k }, worker));
console.log("max", max);
```

```tests
in:
2
a 100
b 40
c 40
out:
start a
start b
done b
start c
done c
done a
max 2
---
in:
1
x 20
y 20
out:
start x
done x
start y
done y
max 1
---
in:
3
p 30
out:
start p
done p
max 1
```

<!-- explain -->
**Teori.** Memulai `k` loop "pekerja" yang masing-masing mengambil pekerjaan berikutnya dari indeks bersama adalah cara sederhana membatasi konkurensi (sebuah pool). Hanya satu potong kode yang berjalan pada satu waktu, jadi `next++` dan `running` tidak butuh lock.

**Praktik.** Jika pekerjaannya lebih sedikit dari `k`, pekerja tambahan tidak menemukan pekerjaan dan langsung selesai, sehingga `max` tetap benar. Pustaka seperti `p-limit` mengemas ide yang sama.
<!-- /task -->
