---
title: Ujian: Konkurensi
---

<!-- quiz -->
1. Apa yang dilakukan `await Promise.all([a(), b()])` jika `b()` ditolak?
   - [ ] Mengembalikan `[hasil, undefined]`
   - [x] Melempar error dari b di titik await
   - [ ] Menunggu selamanya
   > Pakai `allSettled` untuk mendapat setiap hasil.
2. Apa tipe kembali `async function f() { return 1; }`?
   - [ ] `number`
   - [x] `Promise<number>`
   - [ ] `void`
   > Fungsi async selalu mengembalikan promise.
3. Dua `await sleep(100)` berturut-turut butuh sekitar…
   - [ ] 100 ms
   - [x] 200 ms
   - [ ] 0 ms
   > Await yang berurutan dijumlahkan.
<!-- /quiz -->

<!-- task -->
## Pengambilan konkuren

Setiap baris berisi `nama jeda` (milidetik, semuanya berbeda). Simulasikan pengambilan masing-masing dengan `fetchItem(name, ms): Promise<string>` yang menunggu `ms` lalu selesai dengan `<nama>:ok`, atau ditolak dengan `Error("<nama> failed")` ketika namanya diawali `x`. Mulai semuanya sekaligus, cetak `done <nama>` setiap kali satu selesai dengan sukses, lalu cetak hasil `allSettled` sesuai urutan input sebagai `ok <nilai>` atau `failed <pesan>`.

```typescript starter
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

async function fetchItem(name: string, ms: number): Promise<string> {
  // tulis kodemu di sini
  return "";
}

const jobs: [string, number][] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push([name, Number(ms)]);
}
```

```typescript solution
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));

async function fetchItem(name: string, ms: number): Promise<string> {
  await sleep(ms);
  if (name.startsWith("x")) throw new Error(`${name} failed`);
  console.log(`done ${name}`);
  return `${name}:ok`;
}

const jobs: [string, number][] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, ms] = line.split(" ");
  jobs.push([name, Number(ms)]);
}
const results = await Promise.allSettled(jobs.map(([name, ms]) => fetchItem(name, ms)));
for (const r of results) {
  console.log(r.status === "fulfilled" ? `ok ${r.value}` : `failed ${(r.reason as Error).message}`);
}
```

```tests
in:
slow 90
fast 10
mid 50
out:
done fast
done mid
done slow
ok slow:ok
ok fast:ok
ok mid:ok
---
in:
a 40
xb 10
out:
done a
ok a:ok
failed xb failed
---
in:
xonly 5
out:
failed xonly failed
```

<!-- explain -->
**Teori.** Memanggil `fetchItem` untuk setiap pekerjaan sebelum melakukan await akan memulai semuanya; masing-masing selesai setelah jedanya sendiri. `allSettled` menunggu semuanya dan menjaga urutan input, melaporkan setiap hasil tanpa ditolak.

**Praktik.** Persempit setiap hasil dengan `r.status`: `value` hanya ada pada hasil fulfilled dan `reason` (bertipe `any`) hanya pada yang rejected. `await` di tingkat atas menjaga kode tetap datar.
<!-- /task -->

<!-- task -->
## Mencoba ulang dengan jeda

Baris pertama berisi `kegagalan maksCoba`. Sebuah operasi gagal (melempar `Error("busy")`) pada `kegagalan` panggilan pertama lalu mengembalikan `"done"`. Tulis `retry<T>(op: () => Promise<T>, maxTries: number): Promise<T>` yang menunggu 10, 20, 40 … ms di antara percobaan dan mencetak `attempt <n> failed: busy` setelah setiap kegagalan. Cetak hasil akhirnya, atau `gave up after <maksCoba>` jika semua percobaan gagal.

```typescript starter
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
const [failures, maxTries] = (prompt() ?? "0 1").split(" ").map(Number);
let calls = 0;
const op = async (): Promise<string> => {
  calls++;
  if (calls <= failures) throw new Error("busy");
  return "done";
};

async function retry<T>(fn: () => Promise<T>, tries: number): Promise<T> {
  // tulis kodemu di sini
  return fn();
}

try {
  console.log(await retry(op, maxTries));
} catch {
  console.log(`gave up after ${maxTries}`);
}
```

```typescript solution
const sleep = (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms));
const [failures, maxTries] = (prompt() ?? "0 1").split(" ").map(Number);
let calls = 0;
const op = async (): Promise<string> => {
  calls++;
  if (calls <= failures) throw new Error("busy");
  return "done";
};

async function retry<T>(fn: () => Promise<T>, tries: number): Promise<T> {
  let delay = 10;
  for (let attempt = 1; ; attempt++) {
    try {
      return await fn();
    } catch (e) {
      console.log(`attempt ${attempt} failed: ${(e as Error).message}`);
      if (attempt >= tries) throw e;
      await sleep(delay);
      delay *= 2;
    }
  }
}

try {
  console.log(await retry(op, maxTries));
} catch {
  console.log(`gave up after ${maxTries}`);
}
```

```tests
in:
2 5
out:
attempt 1 failed: busy
attempt 2 failed: busy
done
---
in:
0 3
out:
done
---
in:
3 3
out:
attempt 1 failed: busy
attempt 2 failed: busy
attempt 3 failed: busy
gave up after 3
```

<!-- explain -->
**Teori.** `return await fn()` di dalam `try` itu perlu: tanpa `await`, promise yang ditolak akan dikembalikan tanpa ditangani dan `catch` tidak pernah melihatnya. Generic `T` meneruskan tipe hasil operasinya.

**Praktik.** Gandakan jeda setelah setiap kegagalan (exponential backoff) dan lempar ulang setelah percobaan terakhir, agar pemanggil yang memutuskan arti "menyerah".
<!-- /task -->
