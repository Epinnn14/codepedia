---
title: Ujian: Memori, referensi, dan mutabilitas
---

<!-- quiz -->
1. Mana yang membuat salinan yang sepenuhnya mandiri dari `{ a: [1, 2] }`?
   - [ ] `{ ...obj }`
   - [x] `structuredClone(obj)`
   - [ ] `Object.freeze(obj)`
   > Spread bersifat dangkal; freeze tidak menyalin apa pun.
2. Apa yang dilakukan `as const` pada `["a", "b"]`?
   - [x] Menjadikannya tuple readonly berisi literal
   - [ ] Membekukannya saat berjalan
   - [ ] Tidak ada
   > Tipenya `readonly ["a", "b"]`.
3. Mengapa `Map` yang terus membesar sebagai cache bisa membocorkan memori?
   - [ ] Map lambat
   - [x] Ia membuat setiap kunci dan nilai tetap terjangkau
   - [ ] Map tidak bisa di-garbage collect
   > Objek yang terjangkau tidak pernah dikumpulkan.
<!-- /quiz -->

<!-- task -->
## Pembaruan imutabel

Baris pertama adalah array JSON berisi todo `{ id, title, done }`. Setiap baris berikutnya berisi `done <id>`, `rename <id> <judul…>`, atau `remove <id>`. Terapkan masing-masing dengan fungsi yang mengembalikan array **baru** (id yang tidak dikenal tidak mengubah apa pun). Terakhir cetak JSON aslinya tanpa perubahan, lalu array akhirnya sebagai JSON.

```typescript starter
type Todo = Readonly<{ id: number; title: string; done: boolean }>;

function apply(todos: readonly Todo[], command: string): readonly Todo[] {
  const [cmd, idText, ...rest] = command.split(" ");
  const id = Number(idText);
  // tulis kodemu di sini
  return todos;
}

const original: readonly Todo[] = JSON.parse(prompt() ?? "[]");
let todos = original;
let line: string | null;
while ((line = prompt()) !== null) todos = apply(todos, line);
console.log(JSON.stringify(original));
console.log(JSON.stringify(todos));
```

```typescript solution
type Todo = Readonly<{ id: number; title: string; done: boolean }>;

function apply(todos: readonly Todo[], command: string): readonly Todo[] {
  const [cmd, idText, ...rest] = command.split(" ");
  const id = Number(idText);
  switch (cmd) {
    case "done":
      return todos.map((t) => (t.id === id ? { ...t, done: true } : t));
    case "rename":
      return todos.map((t) => (t.id === id ? { ...t, title: rest.join(" ") } : t));
    case "remove":
      return todos.filter((t) => t.id !== id);
    default:
      return todos;
  }
}

const original: readonly Todo[] = JSON.parse(prompt() ?? "[]");
let todos = original;
let line: string | null;
while ((line = prompt()) !== null) todos = apply(todos, line);
console.log(JSON.stringify(original));
console.log(JSON.stringify(todos));
```

```tests
in:
[{"id":1,"title":"a","done":false},{"id":2,"title":"b","done":false}]
done 2
rename 1 buy rice
out:
[{"id":1,"title":"a","done":false},{"id":2,"title":"b","done":false}]
[{"id":1,"title":"buy rice","done":false},{"id":2,"title":"b","done":true}]
---
in:
[{"id":1,"title":"x","done":true}]
remove 1
out:
[{"id":1,"title":"x","done":true}]
[]
---
in:
[{"id":5,"title":"y","done":false}]
done 9
remove 7
out:
[{"id":5,"title":"y","done":false}]
[{"id":5,"title":"y","done":false}]
```

<!-- explain -->
**Teori.** `readonly Todo[]` dan `Readonly<…>` melarang perubahan saat kompilasi, sehingga satu-satunya cara "mengubah" daftarnya adalah membangun daftar baru. Item yang tidak berubah dipakai ulang, bukan disalin.

**Praktik.** `map` dengan spread mengganti satu item, `filter` membuang satu; keduanya membiarkan input apa adanya, itulah sebabnya mencetak `original` di akhir tetap memperlihatkan keadaan pertama.
<!-- /task -->

<!-- task -->
## Salinan dan berbagi

Baris input berisi ukuran grid `baris kolom`. Buat `grid` berisi 0 dengan `Array.from`, lalu `alias = grid`, `shallow = [...grid]`, dan `deep = structuredClone(grid)`. Set `alias[0][0] = 1`, `shallow[0][1] = 2` (jika kolom > 1), `deep[0][0] = 9`, dan dorong `[7]` ke `shallow`. Cetak `grid`, `shallow`, dan `deep` sebagai JSON, lalu `grid === alias`, `grid === shallow`, dan `grid[0] === shallow[0]`.

```typescript starter
const [rows, cols] = (prompt() ?? "1 1").split(" ").map(Number);
// tulis kodemu di sini
```

```typescript solution
const [rows, cols] = (prompt() ?? "1 1").split(" ").map(Number);
const grid: number[][] = Array.from({ length: rows }, () => Array<number>(cols).fill(0));
const alias = grid;
const shallow = [...grid];
const deep = structuredClone(grid);
alias[0][0] = 1;
if (cols > 1) shallow[0][1] = 2;
deep[0][0] = 9;
shallow.push([7]);
console.log(JSON.stringify(grid));
console.log(JSON.stringify(shallow));
console.log(JSON.stringify(deep));
console.log(grid === alias, grid === shallow, grid[0] === shallow[0]);
```

```tests
in:
2 2
out:
[[1,2],[0,0]]
[[1,2],[0,0],[7]]
[[9,0],[0,0]]
true false true
---
in:
1 1
out:
[[1]]
[[1],[7]]
[[9]]
true false true
---
in:
2 3
out:
[[1,2,0],[0,0,0]]
[[1,2,0],[0,0,0],[7]]
[[9,0,0],[0,0,0]]
true false true
```

<!-- explain -->
**Teori.** `alias` adalah array yang sama; `shallow` adalah array luar baru yang memuat array baris yang sama; `deep` menyalin setiap tingkat. Jadi perubahan lewat `alias` dan `shallow[0]` sampai ke `grid`, tetapi `deep` dan baris yang didorong tidak.

**Praktik.** `Array.from` dengan fungsi membuat baris terpisah setiap kali; `fill` dengan sebuah array akan membuat satu baris dipakai bersama. `===` membandingkan referensi, sehingga pembagiannya terlihat.
<!-- /task -->
