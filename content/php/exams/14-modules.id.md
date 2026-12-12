---
title: Ujian: Namespace, file, dan Composer
---

<!-- quiz -->
1. Mengapa memakai `require_once` untuk file berisi definisi class?
   - [x] Memuatnya dua kali akan mendeklarasikan class dua kali, sebuah fatal error
   - [ ] Lebih cepat
   - [ ] Ia mengabaikan error
   > Autoloader Composer membuatnya tidak perlu.
2. Apa yang dilakukan `use App\Billing\Invoice;`?
   - [x] Membuat file bisa merujuk class itu sebagai Invoice
   - [ ] Memuat file-nya
   - [ ] Membuat Invoice
   > Memuat adalah tugas autoloader.
3. File mana yang mencatat versi paket yang terpasang secara tepat?
   - [x] composer.lock
   - [ ] composer.json
   - [ ] vendor/autoload.php
   > Commit kedua file itu.
<!-- /quiz -->

<!-- task -->
## Modul suhu

Di dalam namespace `Units`, tulis `final class Temperature` dengan method statis publik `cToF`, `fToC`, dan `cToK` (semuanya `float -> float`) serta fungsi bantu statis privat `round1` yang dipakai ketiganya untuk membulatkan ke satu desimal. Setiap baris input berisi bilangan dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.

```php starter
<?php
namespace Units {
    final class Temperature
    {
        // tulis kodemu di sini
    }
}

namespace {
    while (($line = fgets(STDIN)) !== false) {
        [$value, $conversion] = explode(" ", trim($line));
    }
}
```

```php solution
<?php
namespace Units {
    final class Temperature
    {
        public static function cToF(float $c): float { return self::round1($c * 9 / 5 + 32); }
        public static function fToC(float $f): float { return self::round1(($f - 32) * 5 / 9); }
        public static function cToK(float $c): float { return self::round1($c + 273.15); }

        private static function round1(float $x): float
        {
            return round($x, 1);
        }
    }
}

namespace {
    use Units\Temperature;

    while (($line = fgets(STDIN)) !== false) {
        [$value, $conversion] = explode(" ", trim($line));
        $result = match ($conversion) {
            "C>F" => Temperature::cToF((float) $value),
            "F>C" => Temperature::fToC((float) $value),
            "C>K" => Temperature::cToK((float) $value),
            default => null,
        };
        echo $result === null ? "unsupported" : sprintf("%.1f", $result), "\n";
    }
}
```

```tests
in:
20 C>F
68 F>C
out:
68.0
20.0
---
in:
0 C>K
-40 C>F
out:
273.2
-40.0
---
in:
100 K>C
98.6 F>C
out:
unsupported
37.0
```

<!-- explain -->
**Teori.** Namespace mencegah `Temperature` bentrok dengan class bernama sama milik pustaka lain, dan `use Units\Temperature;` memendekkannya. Method `public` adalah antarmuka modul; `private static round1` adalah detail yang tidak bisa diandalkan pemanggil mana pun. `round` milik PHP membulatkan setengah menjauhi nol, aturan sekolah.

**Praktik.** Satu file dengan beberapa namespace butuh sintaks berkurung; proyek sungguhan menaruh setiap namespace di file-nya sendiri.
<!-- /task -->

<!-- task -->
## Class inventaris

Di dalam namespace `Store`, tulis `final class Inventory` dengan array stok privat dan method publik `add(string $item, int $qty): void`, `take(string $item, int $qty): bool` (false dan tidak berubah jika stok kurang), dan `report(): string` (pasangan `item:jumlah` digabung spasi, terurut menurut item, item yang nol dibuang, atau `empty`). Baris input berisi `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.

```php starter
<?php
namespace Store {
    final class Inventory
    {
        // tulis kodemu di sini
    }
}

namespace {
    $inventory = new Store\Inventory();
    while (($line = fgets(STDIN)) !== false) {
        [$command, $item, $qty] = explode(" ", trim($line));
    }
}
```

```php solution
<?php
namespace Store {
    final class Inventory
    {
        /** @var array<string, int> */
        private array $stock = [];

        public function add(string $item, int $qty): void
        {
            $this->stock[$item] = ($this->stock[$item] ?? 0) + $qty;
        }

        public function take(string $item, int $qty): bool
        {
            if (($this->stock[$item] ?? 0) < $qty) {
                return false;
            }
            $this->stock[$item] -= $qty;
            if ($this->stock[$item] === 0) {
                unset($this->stock[$item]);
            }
            return true;
        }

        public function report(): string
        {
            if ($this->stock === []) {
                return "empty";
            }
            $stock = $this->stock;
            ksort($stock, SORT_STRING);
            $pairs = [];
            foreach ($stock as $item => $qty) {
                $pairs[] = "$item:$qty";
            }
            return implode(" ", $pairs);
        }
    }
}

namespace {
    $inventory = new Store\Inventory();
    while (($line = fgets(STDIN)) !== false) {
        [$command, $item, $qty] = explode(" ", trim($line));
        if ($command === "add") {
            $inventory->add($item, (int) $qty);
        } elseif (!$inventory->take($item, (int) $qty)) {
            echo "no\n";
        }
    }
    echo $inventory->report(), "\n";
}
```

```tests
in:
add rice 5
add tea 2
take rice 3
out:
rice:2 tea:2
---
in:
add salt 1
take salt 2
take sugar 1
take salt 1
out:
no
no
empty
---
in:
add b 1
add a 4
add b 2
take a 4
out:
b:3
```

<!-- explain -->
**Teori.** Array stok bersifat `private`, jadi satu-satunya cara mengubahnya adalah lewat `add` dan `take`, yang menjaga aturan "tidak pernah di bawah nol". Menghapus item ketika mencapai nol berarti `report` tidak perlu menyaring. `report` mengurutkan **salinan** (array adalah nilai), jadi membaca laporan tidak mengubah urutan stok yang tersimpan.

**Praktik.** `SORT_STRING` mengurutkan key sebagai teks walaupun nama item tampak seperti bilangan.
<!-- /task -->
