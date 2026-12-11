---
title: Idiom dan gaya penulisan yang baik
level: advanced
minutes: 25
summary: Membiarkan inferensi bekerja, union alih-alih enum, satisfies, discriminated union untuk state, menghindari any dan cast, serta alat yang menjaga basis kode tetap konsisten.
---

## Beri anotasi di tepi, simpulkan di tengah

Tulis tipe di tempat nilai masuk dan keluar: parameter fungsi, tipe kembali fungsi yang diekspor, data dari luar. Di dalam fungsi, biarkan inferensi bekerja: `const total = items.reduce(...)` tidak butuh anotasi, dan anotasi tambahan hanya menambah keramaian yang harus dijaga keselarasannya.

## Union type alih-alih enum

`enum` adalah salah satu dari sedikit fitur TypeScript yang menghasilkan kode JavaScript, dan enum numerik menerima angka apa pun. Union dari literal string memberi keamanan, pelengkapan otomatis, dan pemeriksaan kelengkapan yang sama tanpa biaya saat berjalan; objek `as const` menambahkan konstanta bernama jika kamu menginginkannya.

```typescript run
const Status = { Draft: "draft", Live: "live", Archived: "archived" } as const;
type Status = (typeof Status)[keyof typeof Status];   // "draft" | "live" | "archived"

function badge(s: Status): string {
  return s === Status.Live ? "🟢 live" : s;
}
console.log(badge(Status.Live), badge("draft"), Object.values(Status));
```
```output
🟢 live draft [ 'draft', 'live', 'archived' ]
```

## satisfies

`nilai satisfies Tipe` memeriksa bahwa sebuah nilai cocok dengan suatu tipe **tanpa** melebarkannya ke tipe itu. Kamu tetap mendapat tipe hasil inferensi yang tepat (kunci persis, nilai literal) sekaligus pemeriksaannya: kunci yang salah ketik dan nilai yang salah tertangkap.

```typescript run
type Route = { path: string; auth: boolean };
const routes = {
  home: { path: "/", auth: false },
  settings: { path: "/settings", auth: true },
} satisfies Record<string, Route>;

// the keys are still known exactly, so this autocompletes and is checked:
console.log(routes.settings.path, Object.keys(routes));
```
```output
/settings [ 'home', 'settings' ]
```

```typescript run
type Route = { path: string; auth: boolean };
const routes = {
  home: { path: "/", auth: false },
  settings: { path: "/settings", auht: true },
} satisfies Record<string, Route>;
```
```output
main.ts:4:34 - error TS2353: Object literal may only specify known properties, and 'auht' does not exist in type 'Route'.
```

## Buat keadaan mustahil benar-benar mustahil

Sekumpulan field opsional (`loading?: boolean; data?: T; error?: string`) mengizinkan hal tak masuk akal seperti "sedang memuat sambil error dan punya data". Discriminated union hanya mendaftar keadaan yang nyata, dan penyempitan memberi setiap cabang tepat field yang dimilikinya.

```typescript run
type Remote<T> =
  | { state: "idle" }
  | { state: "loading" }
  | { state: "error"; message: string }
  | { state: "ready"; data: T };

function render(r: Remote<string[]>): string {
  switch (r.state) {
    case "idle": return "Press load";
    case "loading": return "Loading…";
    case "error": return `Error: ${r.message}`;
    case "ready": return r.data.length ? r.data.join(", ") : "(empty)";
  }
}
const states: Remote<string[]>[] = [
  { state: "idle" },
  { state: "loading" },
  { state: "error", message: "offline" },
  { state: "ready", data: ["tea", "cake"] },
];
for (const s of states) console.log(render(s));
```
```output
Press load
Loading…
Error: offline
tea, cake
```

## Hindari any, cast, dan !

`any`, `as SuatuTipe`, dan `!` masing-masing berkata kepada pemeriksa "percayalah padaku", dan masing-masing adalah titik tempat pemeriksa tidak bisa lagi melindungimu. Utamakan `unknown` ditambah penyempitan, type guard, dan menangani `undefined` secara eksplisit. Ketika cast tidak terhindarkan (pustaka tanpa tipe), simpan di satu fungsi kecil dengan nama yang jelas.

## Kebiasaan kecil yang berbuah

- Pakai `const` secara bawaan; `readonly` untuk data yang tidak ingin kamu ubah.
- Utamakan named export dan modul kecil dengan satu tujuan.
- Kembali lebih awal alih-alih menumpuk `if`; pakai `??` dan `?.` alih-alih rangkaian pemeriksaan.
- Namai tipe menurut artinya (`OrderId`, `Money`), bukan menurut strukturnya.

## Alat

- **tsc --noEmit** di CI, dengan `strict` aktif.
- **ESLint** dengan `typescript-eslint` untuk bug yang tidak ditangkap compiler (promise yang mengambang, nilai yang tidak dipakai).
- **Prettier** (atau Biome) untuk format, agar review membahas logika, bukan spasi.

```typescript run
type Item = { name: string; qty: number; price: number };

function summary(items: readonly Item[], minQty = 1): string {
  const kept = items.filter((i) => i.qty >= minQty);
  if (kept.length === 0) return "nothing to show";
  const total = kept.reduce((sum, i) => sum + i.qty * i.price, 0);
  const names = kept.map((i) => `${i.name}×${i.qty}`).join(", ");
  return `${names} = ${total.toLocaleString("id-ID")}`;
}

const items: Item[] = [
  { name: "tea", qty: 2, price: 5000 },
  { name: "cake", qty: 0, price: 18000 },
  { name: "rice", qty: 1, price: 12000 },
];
console.log(summary(items));
console.log(summary(items, 5));
```
```output
tea×2, rice×1 = 22.000
nothing to show
```

<!-- quiz -->
1. Di mana tipe eksplisit paling berharga?
   - [ ] Di setiap variabel lokal
   - [x] Di tepi: parameter, tipe kembali yang diekspor, data dari luar
   - [ ] Tidak di mana pun
   > Inferensi menangani sisanya.
2. Apa yang dilakukan `satisfies` tetapi tidak dilakukan anotasi?
   - [x] Memeriksa nilainya tetapi mempertahankan tipe hasil inferensi yang tepat
   - [ ] Mengonversi nilainya
   - [ ] Mematikan pemeriksaan
   > Anotasi melebarkan nilai ke tipe yang dideklarasikan.
3. Mengapa memodelkan keadaan pemuatan sebagai discriminated union?
   - [ ] Memakai lebih sedikit memori
   - [x] Kombinasi yang mustahil tidak bisa direpresentasikan
   - [ ] Diwajibkan React
   > Setiap keadaan membawa tepat field yang dimilikinya.
4. Alat mana yang melaporkan promise mengambang (tidak di-await)?
   - [ ] Prettier
   - [x] typescript-eslint
   - [ ] tsc --init
   > Aturan `no-floating-promises`-nya memakai informasi tipe.
<!-- /quiz -->
