---
title: Error dan exception
level: intermediate
minutes: 25
summary: throw, try, catch, dan finally, mengapa nilai yang ditangkap bertipe unknown, class error buatan sendiri, penyebab error, dan mengembalikan hasil alih-alih melempar.
---

## throw, try, catch, finally

`throw` menghentikan fungsi saat ini dan mundur sampai `catch` dari sebuah blok `try` menangani masalahnya. `finally` tetap berjalan apa pun yang terjadi, cocok untuk beres-beres. Tanpa `catch` sama sekali, program berhenti dan mencetak error-nya.

<!-- diagram: exception-flow -->

```typescript run
function withdraw(balance: number, amount: number): number {
  if (amount > balance) throw new Error(`only ${balance} available`);
  return balance - amount;
}

try {
  console.log(withdraw(100, 30));
  console.log(withdraw(100, 300));
  console.log("not reached");
} catch (e) {
  console.log("caught:", e instanceof Error ? e.message : e);
} finally {
  console.log("done");
}
```
```output
70
caught: only 100 available
done
```

## Nilai yang ditangkap bertipe unknown

JavaScript mengizinkanmu melempar (`throw`) apa saja, bukan hanya error: string, angka, objek. Jadi di mode strict variabel `catch` bertipe `unknown`, dan kamu harus mempersempitnya sebelum membaca `.message`. `instanceof Error` adalah pemeriksaan yang biasa.

```typescript run
try {
  JSON.parse("{oops");
} catch (e) {
  console.log(e.message);
}
```
```output
main.ts:4:15 - error TS18046: 'e' is of type 'unknown'.
```

```typescript run
function message(e: unknown): string {
  if (e instanceof Error) return `${e.name}: ${e.message}`;
  return `non-error thrown: ${String(e)}`;
}
for (const job of [() => JSON.parse("{oops"), () => { throw "plain text"; }, () => (1).toFixed(200)]) {
  try {
    job();
  } catch (e) {
    console.log(message(e));
  }
}
```
```output
SyntaxError: Expected property name or '}' in JSON at position 1 (line 1 column 2)
non-error thrown: plain text
RangeError: toFixed() digits argument must be between 0 and 100
```

Pekerjaan ketiga lolos pemeriksaan tipe (`toFixed` menerima angka), tetapi 200 digit melebihi batas `toFixed`, yang baru terlihat saat berjalan sebagai `RangeError`. Tipe menangkap banyak kesalahan, tetapi tidak semuanya.

## Class error buatan sendiri

Warisi `Error` untuk memberi sekelompok masalah tipenya sendiri. Pemanggil lalu bisa menangkap error-mu dengan `instanceof` dan membiarkan yang lain (bug sungguhan) terus naik. Berikan `{ cause }` agar error aslinya tetap terlampir.

```typescript run
class ValidationError extends Error {
  override name = "ValidationError";
  constructor(readonly field: string, message: string, options?: ErrorOptions) {
    super(message, options);
  }
}

function parseConfig(text: string): { port: number } {
  let data: unknown;
  try {
    data = JSON.parse(text);
  } catch (e) {
    throw new ValidationError("body", "config is not valid JSON", { cause: e });
  }
  if (typeof data !== "object" || data === null || !("port" in data) || typeof data.port !== "number") {
    throw new ValidationError("port", "port must be a number");
  }
  return { port: data.port };
}

for (const text of ['{"port": 8080}', '{"port": "80"}', "{bad"]) {
  try {
    console.log("ok", parseConfig(text));
  } catch (e) {
    if (!(e instanceof ValidationError)) throw e;
    const cause = e.cause instanceof Error ? ` (caused by ${e.cause.name})` : "";
    console.log(`${e.name} in ${e.field}: ${e.message}${cause}`);
  }
}
```
```output
ok { port: 8080 }
ValidationError in port: port must be a number
ValidationError in body: config is not valid JSON (caused by SyntaxError)
```

Perhatikan bagaimana pemeriksaan pada `data` mempersempitnya langkah demi langkah dari `unknown` menjadi "objek dengan `port` berupa angka", sehingga `data.port` diizinkan di akhir tanpa cast apa pun.

## Hasil alih-alih exception

Tipe sebuah fungsi tidak memperlihatkan error apa yang mungkin dilemparnya. Ketika kegagalan adalah hasil yang wajar (input pengguna yang salah, data yang tidak ada), mengembalikan **union hasil** menjadikannya bagian dari tipe, dan pemanggil tidak bisa lupa menanganinya.

```typescript run
type Result<T, E = string> = { ok: true; value: T } | { ok: false; error: E };

function divide(a: number, b: number): Result<number> {
  if (b === 0) return { ok: false, error: "division by zero" };
  return { ok: true, value: a / b };
}

for (const [a, b] of [[10, 4], [1, 0]]) {
  const r = divide(a, b);
  if (r.ok) console.log(`${a} / ${b} = ${r.value}`);
  else console.log(`${a} / ${b}: ${r.error}`);
}
```
```output
10 / 4 = 2.5
1 / 0: division by zero
```

Pembagian yang masuk akal: lempar error untuk kesalahan pemrograman dan situasi yang tidak bisa diperbaiki pemanggil saat itu juga; kembalikan hasil untuk kegagalan yang memang diperkirakan dan perlu diputuskan pemanggil.

<!-- quiz -->
1. Apa tipe `e` di `catch (e)` dalam mode strict?
   - [ ] `Error`
   - [x] `unknown`
   - [ ] `any`
   > Apa saja bisa dilempar, jadi harus dipersempit.
2. Kapan `finally` berjalan?
   - [ ] Hanya jika tidak ada error
   - [ ] Hanya setelah `catch`
   - [x] Selalu, ada error atau tidak
   > Pakai untuk beres-beres.
3. Mengapa melempar ulang error yang bukan class milikmu?
   - [x] Itu bug sungguhan yang tidak boleh dibungkam
   - [ ] TypeScript mewajibkannya
   - [ ] Agar program lebih cepat
   > Tangkap hanya yang kamu tahu cara menanganinya.
4. Apa keuntungan mengembalikan `Result<T>` dibanding melempar error?
   - [ ] Lebih pendek
   - [x] Kegagalannya terlihat di tipe dan wajib ditangani
   - [ ] Tidak bisa gagal
   > Tipe fungsi tidak mendaftar apa yang dilemparnya.
<!-- /quiz -->
