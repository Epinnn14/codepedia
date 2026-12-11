---
title: Konkurensi
level: advanced
minutes: 40
summary: Event loop, callback dan timer, promise, async dan await, menjalankan pekerjaan bersamaan dengan Promise.all, batas waktu dan pembatalan, serta Web Worker untuk pekerjaan berat.
---

## Satu thread, sebuah event loop

JavaScript menjalankan kodemu di satu thread. Operasi yang lambat (timer, jaringan, file) dimulai lalu **diserahkan**; ketika selesai, callback-nya menunggu di antrean, dan **event loop** menjalankannya satu per satu setiap kali kode yang sedang berjalan selesai. Selagi satu tugas menunggu, yang lain berjalan.

<!-- diagram: event-loop -->

```javascript run
console.log("1: start");
setTimeout(() => console.log("4: timer after 0 ms"), 0);
Promise.resolve().then(() => console.log("3: promise callback"));
console.log("2: end of the script");
```
```output
1: start
2: end of the script
3: promise callback
4: timer after 0 ms
```

Bahkan timer 0 ms berjalan setelah kode yang sedang berjalan. Callback promise (**microtask**) berjalan sebelum timer (**task**), itulah sebabnya baris 3 mendahului baris 4.

## Promise dan async/await

**Promise** mewakili nilai yang akan datang nanti (atau error). Fungsi `async` selalu mengembalikan promise, dan di dalamnya `await` menjeda fungsi itu, bukan seluruh program, sampai promise-nya selesai.

```javascript run
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function fetchData(name, ms) {
  console.log("mulai  ", name);
  await sleep(ms);
  console.log("selesai", name);
  return `data ${name}`;
}
async function oneByOne() {
  const t = performance.now();
  for (const name of ["pengguna", "pesanan", "stok"]) await fetchData(name, 300);
  console.log(`satu per satu: ${((performance.now() - t) / 1000).toFixed(1)} detik\n`);
}
async function together() {
  const t = performance.now();
  const results = await Promise.all([fetchData("pengguna", 300), fetchData("pesanan", 300), fetchData("stok", 300)]);
  console.log(results, `bersamaan: ${((performance.now() - t) / 1000).toFixed(1)} detik`);
}
await oneByOne();
await together();
```
```output
mulai   pengguna
selesai pengguna
mulai   pesanan
selesai pesanan
mulai   stok
selesai stok
satu per satu: 0.9 detik

mulai   pengguna
mulai   pesanan
mulai   stok
selesai pengguna
selesai pesanan
selesai stok
[ 'data pengguna', 'data pesanan', 'data stok' ] bersamaan: 0.3 detik
```

`Promise.all` tidak memulai apa pun: ketiga panggilan sudah dimulai saat ditulis, dan `all` menunggu semuanya lalu menyimpan hasilnya **sesuai urutan yang diberikan**. Jika salah satu ditolak, `all` langsung ditolak.

## Kombinator lainnya

| Fungsi | Selesai ketika | Hasil |
| --- | --- | --- |
| `Promise.all` | semua berhasil, atau yang pertama ditolak | array nilai |
| `Promise.allSettled` | semua selesai | array `{ status, value / reason }` |
| `Promise.race` | yang pertama selesai | nilai atau error itu |
| `Promise.any` | yang pertama berhasil | nilai itu (hanya ditolak jika semua gagal) |

```javascript run
const sleep = (ms, value, fail = false) =>
  new Promise((resolve, reject) => setTimeout(() => (fail ? reject(new Error(value)) : resolve(value)), ms));
const results = await Promise.allSettled([sleep(30, "a"), sleep(10, "b failed", true), sleep(20, "c")]);
console.log(results.map((r) => (r.status === "fulfilled" ? r.value : `error: ${r.reason.message}`)));
console.log(await Promise.race([sleep(50, "slow"), sleep(10, "fast")]));
console.log(await Promise.any([sleep(10, "x", true), sleep(30, "first success")]));
function withTimeout(promise, ms) {
  const timeout = new Promise((_, reject) => setTimeout(() => reject(new Error(`timed out after ${ms} ms`)), ms));
  return Promise.race([promise, timeout]);
}
try {
  await withTimeout(sleep(500, "too late"), 100);
} catch (err) {
  console.log(err.message);
}
```
```output
[ 'a', 'error: b failed', 'c' ]
fast
first success
timed out after 100 ms
```

Contoh batas waktu itu tidak menghentikan pekerjaan yang lambat, ia hanya berhenti menunggunya. API sungguhan seperti `fetch` menerima `AbortSignal` (`AbortSignal.timeout(100)`) yang benar-benar membatalkan permintaannya.

## Jangan memblokir thread

Perhitungan yang panjang memblokir segalanya: tidak ada timer yang berjalan dan, di browser, halamannya membeku. Pecah pekerjaan berat menjadi potongan, atau pindahkan ke **Web Worker** (thread terpisah dengan event loop sendiri yang berkomunikasi dengan halaman lewat pesan; halaman ini menjalankan kodemu di dalam worker).

```javascript run
const start = performance.now();
const elapsed = () => Math.round((performance.now() - start) / 100) * 100;
setTimeout(() => console.log("timer wanted 100 ms, ran at about", elapsed(), "ms"), 100);
let x = 0;
while (performance.now() - start < 500) x++;
console.log("busy loop finished at about", elapsed(), "ms");
```
```output
busy loop finished at about 500 ms
timer wanted 100 ms, ran at about 500 ms
```

```javascript
// main.js: hand heavy work to a worker
const worker = new Worker(new URL("./primes.js", import.meta.url), { type: "module" });
worker.postMessage(10_000_000);
worker.onmessage = (e) => console.log("primes below 10 million:", e.data);

// primes.js
self.onmessage = (e) => {
  const limit = e.data;
  const sieve = new Uint8Array(limit);
  let count = 0;
  for (let i = 2; i < limit; i++) {
    if (sieve[i]) continue;
    count++;
    for (let j = i * i; j < limit; j += i) sieve[j] = 1;
  }
  self.postMessage(count);
};
```

<!-- quiz -->
1. Dalam urutan apa ini tercetak: sebuah log, `setTimeout` 0 ms, dan `Promise.resolve().then`?
   - [ ] Timer, promise, log
   - [x] Log, promise, timer
   - [ ] Log, timer, promise
   > Kode sinkron lebih dulu, lalu microtask (promise), lalu task (timer).
2. Apa yang dijeda oleh `await`?
   - [ ] Seluruh program
   - [x] Hanya fungsi async tempat ia berada
   - [ ] Semua timer
   > Kode lain tetap berjalan di event loop selama itu.
3. Dalam urutan apa `Promise.all` mengembalikan hasil?
   - [ ] Urutan selesai
   - [x] Urutan array input
   - [ ] Acak
   > Array hasilnya sejajar dengan promise yang kamu berikan.
4. Bagaimana menjaga perhitungan 10 detik agar tidak membekukan halaman web?
   - [ ] Bungkus dengan `async`
   - [x] Jalankan di Web Worker
   - [ ] Pakai `setTimeout(fn, 0)` sekali
   > `async` tidak membuat thread; worker menjalankan perhitungan secara paralel.
<!-- /quiz -->
