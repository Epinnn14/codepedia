---
title: Modul dan pustaka standar
level: intermediate
minutes: 25
summary: import dan export modul ES, import khusus tipe, paket npm dan @types, hal penting di tsconfig.json, serta objek bawaan yang bisa dipakai setiap program.
---

## Modul

Setiap file `.ts` yang punya `import` atau `export` adalah **modul**: nama-namanya privat kecuali diekspor. TypeScript memakai sintaks modul ES standar. Contoh di halaman ini hanya satu file, jadi potongan kode di bawah untuk dibaca; kode itu bekerja apa adanya di proyek dengan dua file.

```typescript
// cart.ts
export const TAX_RATE = 0.11;

export interface Item {
  name: string;
  price: number;
  qty: number;
}

export function total(items: readonly Item[]): number {
  const sub = items.reduce((sum, i) => sum + i.price * i.qty, 0);
  return Math.round(sub * (1 + TAX_RATE));
}

export default class Cart {
  items: Item[] = [];
}
```

```typescript
// main.ts
import Cart, { total, TAX_RATE } from "./cart.js";
import type { Item } from "./cart.js";       // erased from the output
import * as cart from "./cart.js";           // everything as one object

const tea: Item = { name: "tea", price: 5000, qty: 2 };
console.log(total([tea]), TAX_RATE, cart.TAX_RATE, new Cart().items);
```

- **Named export** (`export function total`) diimpor dengan namanya di dalam kurung kurawal; utamakan ini, karena mengganti nama dan auto-import bekerja lebih baik.
- **Default export** diimpor dengan nama apa pun yang kamu suka.
- `import type` hanya mengimpor tipe; ia hilang dari output JavaScript, sehingga tidak perlu memuat modul hanya demi tipenya.
- Dengan `"module": "nodenext"` kamu menulis ekstensi `.js` di import, meskipun file di disk berekstensi `.ts`, karena import harus menyebut file yang akan ada saat berjalan. Bundler seperti Vite menerima import tanpa ekstensi.

## Paket dan @types

Pasang paket dengan `npm install nama`. Banyak paket menyertakan deklarasi tipenya sendiri (file `.d.ts`). Untuk paket JavaScript lama, komunitas menerbitkan tipe secara terpisah: `npm install --save-dev @types/nama`. API milik Node sendiri berasal dari `@types/node`.

## tsconfig.json

`npx tsc --init` membuat `tsconfig.json`. Pengaturan yang paling penting:

```json
{
  "compilerOptions": {
    "target": "es2022",              // which JavaScript to produce
    "module": "nodenext",            // how imports work (Node); "esnext" + "bundler" for Vite
    "strict": true,                  // all the important checks; always on
    "noUncheckedIndexedAccess": true,// arr[i] and obj[key] may be undefined
    "outDir": "dist",                // where tsc writes .js files
    "skipLibCheck": true             // do not re-check every package's .d.ts
  },
  "include": ["src"]
}
```

Halaman ini mengompilasi dengan `strict` aktif, yang memang seharusnya dipakai proyek baru.

## Pustaka standar

Tidak perlu import untuk objek bawaan JavaScript, dan semuanya bertipe lengkap: `Math`, `JSON`, `Date`, `Intl`, `Map`, `Set`, `Promise`, `structuredClone`, dan lainnya. Runtime menambahkan API-nya sendiri: `fetch` dan DOM di browser; `fs`, `path`, dan `process` di Node.js (diimpor dari `node:fs` dan seterusnya).

```typescript run
console.log(Math.max(3, 9, 4), Math.sqrt(2).toFixed(4), Math.PI.toFixed(2));

const money = new Intl.NumberFormat("id-ID", { style: "currency", currency: "IDR", maximumFractionDigits: 0 });
console.log(money.format(1_250_000));

const day = new Date(Date.UTC(2026, 7, 17));
console.log(day.toISOString().slice(0, 10), day.getUTCDay());
const long = new Intl.DateTimeFormat("en-GB", { dateStyle: "full", timeZone: "UTC" });
console.log(long.format(day));

const list = new Intl.ListFormat("en", { type: "conjunction" });
console.log(list.format(["tea", "coffee", "milk"]));
```
```output
9 1.4142 3.14
Rp 1.250.000
2026-08-17 1
Monday, 17 August 2026
tea, coffee, and milk
```

## Mendeklarasikan yang tidak kamu tulis

Ketika kode berasal dari luar TypeScript (tag script, variabel global yang diatur halaman), `declare` memberi tahu pemeriksa bahwa ia ada tanpa menghasilkan kode apa pun. Halaman ini sendiri mendeklarasikan `prompt` dan `console` dengan cara itu. File `.d.ts` adalah kumpulan deklarasi seperti itu.

```typescript
// globals.d.ts
declare const APP_VERSION: string;
declare function track(event: string, data?: Record<string, unknown>): void;

// a package without types
declare module "tiny-slugify" {
  export default function slugify(text: string): string;
}
```

<!-- quiz -->
1. Bagaimana mengimpor named export `total` dari `./cart.js`?
   - [ ] `import total from "./cart.js"`
   - [x] `import { total } from "./cart.js"`
   - [ ] `require total`
   > Tanpa kurung kurawal kamu mendapat default export.
2. Apa yang terjadi pada `import type { Item }` di output JavaScript?
   - [x] Dihapus
   - [ ] Memuat modulnya dua kali
   - [ ] Menjadi variabel
   > Tipe tidak ada saat berjalan.
3. Dari mana tipe untuk paket npm tanpa tipe biasanya berasal?
   - [x] `@types/<nama>`
   - [ ] Dibuat saat berjalan
   - [ ] `tsconfig.json`
   > Proyek DefinitelyTyped menerbitkannya.
4. Opsi tsconfig mana yang sebaiknya diaktifkan setiap proyek baru?
   - [x] `"strict": true`
   - [ ] `"allowJs": true`
   - [ ] `"noEmit": false`
   > Ia mengaktifkan pemeriksaan null, `unknown` di catch, dan lainnya.
<!-- /quiz -->
