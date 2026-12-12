---
title: Ujian: Memori, referensi, dan penyalinan
---

<!-- quiz -->
1. Sebuah fungsi menerima objek lalu mengubah salah satu property-nya. Apakah pemanggil melihatnya?
   - [x] Ya, keduanya memegang handle ke objek yang sama
   - [ ] Tidak, objek disalin
   - [ ] Hanya dengan &
   > Sebaliknya, array disalin.
2. Apa arti copy-on-write untuk `$b = $a;` dengan array besar?
   - [x] Tidak ada yang disalin sampai salah satunya berubah
   - [ ] Array-nya langsung disalin
   - [ ] Keduanya berbagi selamanya
   > Assignment tetap murah.
3. Kapan objek tanpa siklus dibebaskan?
   - [x] Begitu tidak ada variabel yang merujuknya
   - [ ] Hanya di akhir skrip
   - [ ] Ketika kamu memanggil free()
   > Siklus menunggu pengumpul siklus.
<!-- /quiz -->

<!-- task -->
## Stack berantai

Implementasikan stack berisi int sebagai linked list: `final class Node` dengan `int $value` dan `?Node $next` yang readonly, dan `final class LinkedStack` yang memegang node teratas dan jumlahnya. Sediakan `push(int $v): void`, `pop(): ?int`, `peek(): ?int`, dan `count(): int`. Setiap baris input berisi `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <jumlah>`. Jangan memakai array PHP untuk stack-nya.

```php starter
<?php
final class Node
{
    public function __construct(public readonly int $value, public readonly ?Node $next) {}
}

final class LinkedStack
{
    // tulis kodemu di sini
    public function count(): int
    {
        return 0;
    }
}

$stack = new LinkedStack();
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line));
}
echo "left ", $stack->count(), "\n";
```

```php solution
<?php
final class Node
{
    public function __construct(public readonly int $value, public readonly ?Node $next) {}
}

final class LinkedStack
{
    private ?Node $top = null;
    private int $size = 0;

    public function push(int $v): void
    {
        $this->top = new Node($v, $this->top);
        $this->size++;
    }

    public function pop(): ?int
    {
        if ($this->top === null) {
            return null;
        }
        $value = $this->top->value;
        $this->top = $this->top->next;
        $this->size--;
        return $value;
    }

    public function peek(): ?int
    {
        return $this->top?->value;
    }

    public function count(): int
    {
        return $this->size;
    }
}

$stack = new LinkedStack();
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line));
    $result = match ($p[0]) {
        "push" => $stack->push((int) $p[1]),
        "pop" => ($v = $stack->pop()) === null ? "empty" : "popped $v",
        default => ($v = $stack->peek()) === null ? "empty" : "peeked $v",
    };
    if ($result !== null) {
        echo $result, "\n";
    }
}
echo "left ", $stack->count(), "\n";
```

```tests
in:
push 1
push 2
peek
pop
pop
pop
out:
peeked 2
popped 2
popped 1
empty
left 0
---
in:
peek
push 5
push 6
push 7
pop
out:
empty
popped 7
left 2
---
in:
push -3
out:
left 1
```

<!-- explain -->
**Teori.** Setiap `Node` memegang handle ke node berikutnya, jadi stack-nya adalah rantai objek. `push` membuat node yang menunjuk ke puncak lama; `pop` memindahkan `$top` ke `$top->next`. Node yang di-pop tidak dirujuk lagi, jadi hitungan referensinya mencapai nol dan PHP langsung membebaskannya. Property readonly membuat setiap node immutable; hanya `$top` yang berubah.

**Praktik.** `?int` menyatakan "mungkin tidak ada nilai" tanpa bilangan ajaib, dan `$this->top?->value` memberi `null` untuk stack kosong.
<!-- /task -->

<!-- task -->
## Playlist bersama

Dua pengguna berbagi satu objek playlist: `$userA = new Playlist(); $userB = $userA;`. `Playlist` menyimpan array lagu privat dengan `add`, `remove` (mengembalikan false jika lagunya tidak ada), dan `songs`. Setiap baris input berisi `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). Selalu lewat variabel milik user yang disebut di baris itu. `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `same <true|false>` dari `$userA === $userB`.

```php starter
<?php
final class Playlist
{
    // tulis kodemu di sini
}

$userA = new Playlist();
$userB = $userA;
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line), 3);
    $playlist = $p[0] === "a" ? $userA : $userB;
}
echo "same ", var_export($userA === $userB, true), "\n";
```

```php solution
<?php
final class Playlist
{
    /** @var list<string> */
    private array $songs = [];

    public function add(string $song): void
    {
        $this->songs[] = $song;
    }

    public function remove(string $song): bool
    {
        $i = array_search($song, $this->songs, true);
        if ($i === false) {
            return false;
        }
        array_splice($this->songs, $i, 1);
        return true;
    }

    public function songs(): array
    {
        return $this->songs;
    }
}

$userA = new Playlist();
$userB = $userA;
while (($line = fgets(STDIN)) !== false) {
    $p = explode(" ", trim($line), 3);
    $playlist = $p[0] === "a" ? $userA : $userB;
    if ($p[1] === "add") {
        $playlist->add($p[2]);
    } elseif ($p[1] === "remove") {
        if (!$playlist->remove($p[2])) {
            echo "not found\n";
        }
    } else {
        $songs = $playlist->songs();
        echo "$p[0]: ", $songs === [] ? "empty" : implode(", ", $songs), "\n";
    }
}
echo "same ", var_export($userA === $userB, true), "\n";
```

```tests
in:
a add Bengawan Solo
b add Rayuan Pulau Kelapa
a show
out:
a: Bengawan Solo, Rayuan Pulau Kelapa
same true
---
in:
b show
a remove X
out:
b: empty
not found
same true
---
in:
a add x
b remove x
a show
b add y
b add y
a remove y
b show
out:
a: empty
b: y
same true
```

<!-- explain -->
**Teori.** `$userB = $userA;` menyalin handle objeknya, jadi kedua variabel menjangkau satu `Playlist`: lagu yang ditambah lewat `b` terlihat lewat `a`, dan `===` bernilai true karena instance-nya sama. Jika `Playlist` hanyalah array biasa, assignment itu akan membuat salinan yang mandiri. `songs()` mengembalikan array berdasarkan nilai, jadi pemanggil tidak bisa mengubah list tanpa sepengetahuan objeknya.

**Praktik.** `array_search(…, true)` membandingkan secara ketat dan `array_splice` membuang elemen lalu menomori ulang list-nya.
<!-- /task -->
