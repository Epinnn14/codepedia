---
title: Ujian: Idiom dan gaya penulisan yang baik
---

<!-- quiz -->
1. Apa yang kamu dapat dari `const cfg = {...} satisfies Config`?
   - [x] Pemeriksaan terhadap Config sambil mempertahankan tipe inferensi yang tepat
   - [ ] Konversi menjadi Config
   - [ ] Tidak ada apa pun saat kompilasi
   > Tidak seperti anotasi, ia tidak melebarkan.
2. Mana yang biasanya dipilih untuk sekumpulan nilai string yang tetap?
   - [x] Union dari literal string
   - [ ] `any`
   - [ ] Enum numerik
   > Tanpa kode saat berjalan, pemeriksaan penuh.
3. Apa yang berisiko dari `value as User`?
   - [ ] Lambat
   - [x] Ia melewati pemeriksaan; jika salah, bug-nya muncul belakangan
   - [ ] Ia menyalin nilainya
   > Utamakan penyempitan atau type guard.
<!-- /quiz -->

<!-- task -->
## Mesin keadaan

Modelkan sebuah request sebagai `type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string }`. Event (satu per baris): `start <t>`, `success <data>`, `fail <pesan>`, `reset`. Transisi yang sah: idle → loading (start), loading → ok (success) atau error (fail), ok atau error → idle (reset). Cetak keadaan setelah setiap event sebagai `idle`, `loading since <t>`, `ok <data>`, atau `error <pesan>`; event yang tidak sah mencetak `ignored <event>` dan keadaannya tetap.

```typescript starter
type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string };

function next(state: State, event: string, arg: string): State | null {
  // tulis kodemu di sini
  return null;
}

function show(state: State): string {
  return state.s;
}

let state: State = { s: "idle" };
let line: string | null;
while ((line = prompt()) !== null) {
  const [event, ...rest] = line.split(" ");
  const updated = next(state, event, rest.join(" "));
  if (updated) {
    state = updated;
    console.log(show(state));
  } else console.log(`ignored ${event}`);
}
```

```typescript solution
type State = { s: "idle" } | { s: "loading"; since: number } | { s: "ok"; data: string } | { s: "error"; message: string };

function next(state: State, event: string, arg: string): State | null {
  switch (state.s) {
    case "idle":
      return event === "start" ? { s: "loading", since: Number(arg) } : null;
    case "loading":
      if (event === "success") return { s: "ok", data: arg };
      if (event === "fail") return { s: "error", message: arg };
      return null;
    case "ok":
    case "error":
      return event === "reset" ? { s: "idle" } : null;
  }
}

function show(state: State): string {
  switch (state.s) {
    case "idle": return "idle";
    case "loading": return `loading since ${state.since}`;
    case "ok": return `ok ${state.data}`;
    case "error": return `error ${state.message}`;
  }
}

let state: State = { s: "idle" };
let line: string | null;
while ((line = prompt()) !== null) {
  const [event, ...rest] = line.split(" ");
  const updated = next(state, event, rest.join(" "));
  if (updated) {
    state = updated;
    console.log(show(state));
  } else console.log(`ignored ${event}`);
}
```

```tests
in:
start 5
success 3 items
reset
out:
loading since 5
ok 3 items
idle
---
in:
success x
start 1
fail timed out
start 2
out:
ignored success
loading since 1
error timed out
ignored start
---
in:
reset
start 0
reset
out:
ignored reset
loading since 0
ignored reset
```

<!-- explain -->
**Teori.** Discriminated union hanya mendaftar keadaan yang mungkin ada, dan setiap keadaan hanya membawa datanya sendiri, sehingga "ok dengan pesan error" bahkan tidak bisa ditulis. Switch pada `s` mempersempit ke field yang benar.

**Praktik.** Taruh semua transisi di satu fungsi murni `next` yang mengembalikan `null` untuk event yang tidak sah; pemanggil yang memutuskan apa yang dicetak. Kedua `switch` mencakup setiap keadaan, jadi tidak butuh default.
<!-- /task -->

<!-- task -->
## Rapikan kodenya

Kode awal sudah bekerja tetapi bergantung pada `any` dan loop indeks. Tulis ulang `summary` dengan parameter bertipe, `filter`, `map`, `reduce`, destructuring, dan template literal; output harus tetap sama. Setiap baris input berisi `nama jumlah harga`; cetak `nama×jumlah` untuk item dengan jumlah ≥ 1 digabung dengan `, ` dan ` = <total>` (dengan ribuan `id-ID`), atau `nothing to show`.

```typescript starter
type Item = { name: string; qty: number; price: number };

function summary(items: any): string {
  // tulis kodemu di sini
  let parts = [];
  let total = 0;
  for (let i = 0; i < items.length; i++) {
    if (items[i].qty >= 1) {
      parts.push(items[i].name + "×" + items[i].qty);
      total = total + items[i].qty * items[i].price;
    }
  }
  if (parts.length == 0) return "nothing to show";
  return parts.join(", ") + " = " + total.toLocaleString("id-ID");
}

const items: Item[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, qty, price] = line.split(" ");
  items.push({ name, qty: Number(qty), price: Number(price) });
}
console.log(summary(items));
```

```typescript solution
type Item = { name: string; qty: number; price: number };

function summary(items: readonly Item[]): string {
  const kept = items.filter(({ qty }) => qty >= 1);
  if (kept.length === 0) return "nothing to show";
  const names = kept.map(({ name, qty }) => `${name}×${qty}`).join(", ");
  const total = kept.reduce((sum, { qty, price }) => sum + qty * price, 0);
  return `${names} = ${total.toLocaleString("id-ID")}`;
}

const items: Item[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, qty, price] = line.split(" ");
  items.push({ name, qty: Number(qty), price: Number(price) });
}
console.log(summary(items));
```

```tests
in:
tea 2 5000
cake 0 18000
rice 1 12000
out:
tea×2, rice×1 = 22.000
---
in:
cake 0 1
out:
nothing to show
---
in:
salt 3 1500
out:
salt×3 = 4.500
```

<!-- explain -->
**Teori.** `any` mematikan pemeriksaan untuk semua yang disentuhnya, sehingga salah ketik seperti `items[i].prcie` lolos diam-diam. Parameter bertipe `readonly Item[]` mengembalikan pemeriksaannya dan mendokumentasikan bahwa fungsi tidak mengubah inputnya.

**Praktik.** Saring sekali, lalu bangun teks dan totalnya dari item yang tersisa; destructuring di parameter arrow menamai tepat field yang dipakai setiap langkah. Kembali lebih awal untuk kasus kosong.
<!-- /task -->
