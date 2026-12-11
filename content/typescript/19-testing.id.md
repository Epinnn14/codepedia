---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Apa yang sudah dibuktikan pemeriksa tipe, menulis tes dengan node:test dan Vitest, menguji perilaku di tingkat tipe, serta debugging dengan log dan debugger.
---

## Tipe adalah tes yang tidak perlu kamu tulis

Pemeriksa membuktikan sekelompok fakta untuk setiap kemungkinan input: tidak ada method yang dipanggil pada `undefined`, setiap `switch` menangani setiap case, setiap pemanggilan mengoper jenis nilai yang tepat. Tes tetap dibutuhkan untuk **perilaku**: apakah fungsinya menghitung jawaban yang benar? Bersama-sama keduanya mencakup jauh lebih banyak daripada salah satunya saja.

## Tes, dengan tangan

Tes memanggil kode dengan input yang diketahui dan membandingkan hasilnya dengan output yang diharapkan. Helper kecil di bawah adalah inti dari setiap framework tes: menjalankan kasus bernama, membandingkan, dan melaporkan kegagalan tanpa berhenti di kegagalan pertama.

```typescript run
function slugify(title: string): string {
  return title.toLowerCase().trim().replace(/[^a-z0-9]+/g, "-");
}

const results: string[] = [];
function test(name: string, actual: unknown, expected: unknown): void {
  const ok = JSON.stringify(actual) === JSON.stringify(expected);
  results.push(`${ok ? "pass" : "FAIL"} ${name}${ok ? "" : `: expected ${JSON.stringify(expected)}, got ${JSON.stringify(actual)}`}`);
}

test("simple", slugify("Hello World"), "hello-world");
test("punctuation", slugify("TypeScript: 2026!"), "typescript-2026");
test("spaces", slugify("  a  b  "), "a-b");
console.log(results.join("\n"));
```
```output
pass simple
FAIL punctuation: expected "typescript-2026", got "typescript-2026-"
pass spaces
```

Satu kasus gagal: tanda baca di akhir meninggalkan `-` di belakang. Tes menemukan kasus tepian yang tersembunyi di jalur normal. Perbaikannya satu penggantian lagi, `.replace(/^-+|-+$/g, "")`; tambahkan lalu jalankan lagi.

## Test runner sungguhan

Dalam sebuah proyek kamu memakai runner yang menemukan file tes, menjalankannya, dan melaporkan hasilnya:

- **Vitest**: pilihan biasa bersama Vite; `describe`, `it`, `expect` yang kompatibel dengan Jest, menjalankan `.ts` langsung.
- **node:test**: bawaan Node.js, tanpa instalasi; jalankan dengan `node --test`.
- **Jest**: sudah lama dipakai, butuh transformasi (`ts-jest` atau SWC) untuk TypeScript.

```typescript
// slugify.test.ts (Vitest)
import { describe, expect, it } from "vitest";
import { slugify } from "./slugify";

describe("slugify", () => {
  it("joins words with dashes", () => {
    expect(slugify("Hello World")).toBe("hello-world");
  });
  it.each([
    ["TypeScript: 2026!", "typescript-2026"],
    ["  a  b  ", "a-b"],
  ])("cleans %j", (input, expected) => {
    expect(slugify(input)).toBe(expected);
  });
  it("rejects nothing, returns empty for symbols only", () => {
    expect(slugify("!!!")).toBe("");
  });
});
```

Jalankan dengan `npx vitest`. Perhatikan bahwa tesnya tidak butuh anotasi tipe: `input` dan `expected` disimpulkan dari tabelnya.

## Menguji tipe

Kadang tipe itu sendiri adalah produknya (API sebuah pustaka). `expectTypeOf` dari Vitest dan komentar `@ts-expect-error` memeriksanya: `@ts-expect-error` membuat kompilasi gagal jika baris berikutnya **tidak** punya error, yang membuktikan bahwa pemakaian yang salah ditolak.

```typescript run
type Money = number & { readonly __brand: "Money" };
const money = (n: number) => n as Money;
function addTax(m: Money): Money {
  return money(Math.round(m * 1.11));
}

console.log(addTax(money(10_000)));
// @ts-expect-error: a plain number is not Money
addTax(10_000);
console.log("wrong usage is rejected, as intended");
```
```output
11100
wrong usage is rejected, as intended
```

`Money` adalah **branded type**: saat berjalan hanya angka, tetapi pemeriksa memisahkannya dari angka lain, sehingga kamu tidak bisa mengoper nominal mentah secara tidak sengaja. Hapus baris `@ts-expect-error` dan lihat error yang memang diharapkannya.

## Debugging

- `console.log` dengan label, atau `console.table` untuk array berisi objek.
- `debugger;` menjeda eksekusi ketika developer tools terbuka (browser, atau Node dengan `--inspect`).
- VS Code men-debug TypeScript secara langsung dengan **source map** (`"sourceMap": true`), sehingga breakpoint berada di baris `.ts` milikmu.
- Baca tipenya: arahkan kursor ke sebuah nama di editor untuk melihat apa anggapan pemeriksa tentangnya. Tipe yang mengejutkan sering kali adalah bug-nya.

<!-- quiz -->
1. Apa yang diperiksa tes tetapi tidak bisa diperiksa pemeriksa tipe?
   - [ ] Bahwa method-nya ada
   - [x] Bahwa fungsinya menghitung nilai yang benar
   - [ ] Bahwa parameter punya tipe
   > Tipe membuktikan konsistensi, bukan kebenaran hasil.
2. Apa yang dilakukan `// @ts-expect-error`?
   - [ ] Menyembunyikan error apa pun di baris berikutnya, selamanya
   - [x] Mewajibkan baris berikutnya punya error tipe; kompilasi gagal jika tidak
   - [ ] Melempar error saat berjalan
   > Tidak seperti `@ts-ignore`, ia melapor ketika tidak lagi dibutuhkan.
3. Runner mana yang bawaan Node.js?
   - [ ] Vitest
   - [x] node:test
   - [ ] Jest
   > Jalankan dengan `node --test`.
4. Apa yang ditambahkan branded type seperti `Money` saat berjalan?
   - [ ] Properti tersembunyi
   - [x] Tidak ada; tetap angka
   - [ ] Pembungkus class
   > Brand-nya hanya ada untuk pemeriksa.
<!-- /quiz -->
