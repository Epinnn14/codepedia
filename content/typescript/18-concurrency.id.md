---
title: Konkurensi
level: advanced
minutes: 30
summary: Event loop, Promise<T>, async dan await, menjalankan pekerjaan secara konkuren dengan Promise.all, allSettled, dan race, timeout dengan AbortController, serta Web Worker.
---

## Satu thread, sebuah event loop

JavaScript menjalankan kodemu di satu thread. Operasi yang lambat (jaringan, timer, file) tidak memblokirnya: operasi itu dimulai, lalu sebuah callback berjalan nanti ketika hasilnya siap. **Event loop** memilih callback berikutnya yang menunggu setiap kali kode saat ini selesai. Callback promise (**microtask**) berjalan sebelum timer dan I/O (**task**).

<!-- diagram: event-loop -->

```typescript run
console.log("1 start");
setTimeout(() => console.log("4 timer"), 0);
Promise.resolve().then(() => console.log("3 microtask"));
console.log("2 end of script");
```
```output
1 start
2 end of script
3 microtask
4 timer
```

## Promise<T>, async, dan await

`Promise<T>` adalah nilai yang nanti akan menjadi `T` (atau gagal). Fungsi `async` selalu mengembalikan promise: `async function f(): Promise<number>`. `await` menjeda fungsi itu sampai promise-nya selesai dan memberimu `T`; kode lain berjalan sementara itu. Error dari promise yang di-await dilempar di titik `await`, jadi `try`/`catch` bekerja seperti biasa.

```typescript run
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

type User = { id: number; name: string };
async function fetchUser(id: number): Promise<User> {
  await sleep(50);
  if (id <= 0) throw new Error(`no user ${id}`);
  return { id, name: ["", "Ana", "Budi", "Cici"][id] ?? `user${id}` };
}

const user = await fetchUser(1);
console.log(user.name.toUpperCase());
try {
  await fetchUser(0);
} catch (e) {
  console.log("failed:", e instanceof Error ? e.message : e);
}
```
```output
ANA
failed: no user 0
```

`await` di tingkat atas bekerja di sini dan di modul ES; di susunan yang lebih lama, bungkus kodenya dalam `async function main()`.

## Menjalankan pekerjaan secara konkuren

Melakukan await satu panggilan demi satu panggilan menjalankannya berurutan. Untuk menjalankannya bersamaan, mulai semuanya lalu tunggu kelompoknya:

- `Promise.all` menunggu semuanya dan memberi tuple atau array hasil yang bertipe; ia ditolak begitu salah satunya gagal.
- `Promise.allSettled` menunggu semuanya dan melaporkan setiap hasil, berhasil atau gagal.
- `Promise.race` selesai dengan yang pertama selesai; `Promise.any` dengan yang pertama berhasil.

```typescript run
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
async function task<T>(name: string, ms: number, value: T): Promise<T> {
  await sleep(ms);
  console.log(`  ${name} finished`);
  return value;
}

let t = Date.now();
await task("a", 100, 1);
await task("b", 100, 2);
console.log("sequential ms ≥ 200:", Date.now() - t >= 200);

t = Date.now();
const [count, label] = await Promise.all([task("c", 100, 3), task("d", 100, "four")]);
console.log("concurrent ms < 200:", Date.now() - t < 200, count + 1, label.toUpperCase());

const outcomes = await Promise.allSettled([task("e", 10, "ok"), Promise.reject(new Error("boom"))]);
for (const o of outcomes) console.log(o.status === "fulfilled" ? o.value : `rejected: ${(o.reason as Error).message}`);
```
```output
  a finished
  b finished
sequential ms ≥ 200: true
  c finished
  d finished
concurrent ms < 200: true 4 FOUR
  e finished
ok
rejected: boom
```

Tuple `[count, label]` mempertahankan tipe masing-masing posisi (`number` dan `string`).

## Timeout dan pembatalan

`AbortController` menghasilkan **signal** yang bisa dipantau pekerjaan yang berjalan lama; `AbortSignal.timeout(ms)` membatalkan secara otomatis. `fetch` menerima `{ signal }`, begitu juga fungsi buatanmu sendiri. Mengadu promise dengan timer adalah pola umum lainnya.

```typescript run
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

function withTimeout<T>(work: Promise<T>, ms: number): Promise<T> {
  let timer: number | undefined;
  const timeout = new Promise<never>((_, reject) => {
    timer = setTimeout(() => reject(new Error(`timed out after ${ms} ms`)), ms);
  });
  return Promise.race([work, timeout]).finally(() => clearTimeout(timer));
}

async function countSlowly(signal: AbortSignal): Promise<number> {
  let n = 0;
  while (!signal.aborted && n < 100) {
    await sleep(20);
    n++;
  }
  return n;
}

console.log(await withTimeout(sleep(30).then(() => "fast enough"), 200));
try {
  await withTimeout(sleep(300), 50);
} catch (e) {
  console.log((e as Error).message);
}
const controller = new AbortController();
setTimeout(() => controller.abort(), 110);
const counted = await countSlowly(controller.signal);
console.log("stopped early:", counted < 100);
```
```output
fast enough
timed out after 50 ms
stopped early: true
```

`new Promise<never>` menyatakan bahwa promise ini tidak pernah selesai dengan sebuah nilai (ia hanya bisa ditolak), sehingga `Promise.race` tetap bertipe `Promise<T>`.

## Paralelisme sungguhan: worker

Kode `async` berbagi satu thread, jadi perhitungan panjang tetap memblokir semuanya. Untuk pekerjaan berat di CPU, jalankan **Web Worker** (browser, Deno, Bun) atau Worker dari `worker_threads` (Node.js): thread terpisah dengan memorinya sendiri yang berkomunikasi lewat pesan. Halaman ini sendiri menjalankan kodemu di dalam Web Worker agar editornya tetap responsif.

```typescript
// main.ts (browser)
const worker = new Worker(new URL("./primes.worker.ts", import.meta.url), { type: "module" });
worker.onmessage = (e: MessageEvent<number>) => console.log("primes below 10 million:", e.data);
worker.postMessage(10_000_000);

// primes.worker.ts
self.onmessage = (e: MessageEvent<number>) => {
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
1. Mana yang berjalan lebih dulu: callback `.then` dari promise yang sudah resolved atau timer 0 ms?
   - [ ] Timer-nya
   - [x] Callback promise (microtask)
   - [ ] Acak
   > Microtask berjalan sebelum task berikutnya.
2. Apa yang perlu dideklarasikan fungsi `async` yang mengembalikan angka?
   - [ ] `: number`
   - [x] `: Promise<number>`
   - [ ] `: async number`
   > Fungsi async selalu mengembalikan promise.
3. Mana yang menunggu semua promise dan melaporkan kegagalan tanpa ditolak?
   - [ ] `Promise.all`
   - [x] `Promise.allSettled`
   - [ ] `Promise.race`
   > Setiap hasil punya `status` "fulfilled" atau "rejected".
4. Bagaimana menjaga perhitungan berat agar tidak membekukan halaman web?
   - [ ] Tandai dengan `async`
   - [x] Jalankan di Web Worker
   - [ ] Bungkus dengan `setTimeout(…, 0)`
   > Kode async tetap berjalan di thread utama.
<!-- /quiz -->
