---
title: Memori, referensi, dan penyalinan
level: advanced
minutes: 30
summary: Array copy-on-write, objek sebagai handle, clone dan __clone untuk salinan dalam, referensi &, penghitungan referensi dengan __destruct, pengumpul siklus, dan WeakMap.
---

## Array disalin, objek dibagi

Memberikan sebuah **array** memberi variabel baru salinannya sendiri. PHP membuat ini murah dengan **copy-on-write**: kedua variabel berbagi memori yang sama sampai salah satunya berubah. Memberikan sebuah **objek** menyalin *handle*-nya, jadi kedua variabel menjangkau objek yang sama. Aturan yang sama berlaku ketika mengirim argumen ke fungsi.

<!-- diagram: names-objects -->

```php run
<?php
$a = [1, 2, 3];
$b = $a;          // copy (shared until changed)
$b[] = 4;
echo count($a), " ", count($b), "\n";

class Playlist
{
    public array $songs = [];
}

$mine = new Playlist();
$alias = $mine;   // same object
$alias->songs[] = "Bengawan Solo";
echo count($mine->songs), " ", var_export($mine === $alias, true), "\n";

function addSong(Playlist $p): void
{
    $p->songs[] = "Kopi Dangdut"; // the caller sees this
}
function replace(Playlist $p): void
{
    $p = new Playlist(); // only the local handle changes
}
addSong($mine);
replace($mine);
echo implode(", ", $mine->songs), "\n";
```
```output
3 4
1 true
Bengawan Solo, Kopi Dangdut
```

`===` pada objek bernilai true hanya untuk instance yang sama; `==` membandingkan property-nya.

## clone, dangkal dan dalam

`clone $obj` membuat objek baru dengan salinan property-nya. Property berupa array ikut disalin (karena array adalah nilai), tetapi property berupa objek tetap menunjuk ke objek di dalamnya yang sama: **salinan dangkal**. Definisikan `__clone` untuk menyalin dalam objek-objek itu. `&` membuat **referensi**: dua nama untuk satu variabel, yang jarang dibutuhkan di luar `foreach` dan fungsi seperti `sort`.

<!-- diagram: shallow-copy -->

```php run
<?php
class Address
{
    public function __construct(public string $city) {}
}

class Customer
{
    public array $tags = [];
    public function __construct(public string $name, public Address $address) {}
}

class SafeCustomer extends Customer
{
    public function __clone()
    {
        $this->address = clone $this->address; // deep-copy the inner object
    }
}

$c1 = new Customer("Sari", new Address("Bandung"));
$c2 = clone $c1;
$c2->tags[] = "vip";
$c2->address->city = "Medan";
echo count($c1->tags), " ", $c1->address->city, "\n";

$s1 = new SafeCustomer("Budi", new Address("Solo"));
$s2 = clone $s1;
$s2->address->city = "Malang";
echo $s1->address->city, " ", $s2->address->city, "\n";

$x = 1;
$y = &$x;
$y++;
echo "$x $y\n";
```
```output
0 Medan
Solo Malang
2 2
```

## Kapan memori dibebaskan

PHP menghitung referensi ke setiap nilai. Ketika hitungannya turun ke nol (variabel terakhir di-unset, diberi nilai baru, atau keluar dari cakupan), memorinya dibebaskan **saat itu juga** dan `__destruct` milik objek berjalan. Objek yang saling merujuk dalam siklus tidak pernah mencapai nol, jadi **pengumpul siklus** terpisah menemukan dan membebaskannya dari waktu ke waktu. `WeakMap` menyimpan data tentang objek tanpa membuatnya tetap hidup. Pada permintaan web semua memori dilepas di akhir permintaan.

```php run
<?php
class Connection
{
    public function __construct(public string $name)
    {
        echo "open {$this->name}\n";
    }

    public function __destruct()
    {
        echo "close {$this->name}\n";
    }
}

function useConnection(): void
{
    $c = new Connection("temp");
    echo "using temp\n";
} // $c goes out of scope: closed here

$db = new Connection("db");
$other = $db;
useConnection();
unset($db);
echo "db still referenced by \$other\n";
$other = null;
echo "after releasing\n";

$cache = new WeakMap();
$key = new Connection("cached");
$cache[$key] = "metadata";
echo count($cache), "\n";
unset($key);
echo count($cache), "\n";
```
```output
open db
open temp
using temp
close temp
db still referenced by $other
close db
after releasing
open cached
1
close cached
0
```

<!-- quiz -->
1. Setelah `$b = $a;` dengan `$a` sebuah array, apakah `$b[] = 1;` mengubah `$a`?
   - [x] Tidak, array disalin (secara malas)
   - [ ] Ya
   - [ ] Hanya pertama kali
   > Objek berbeda: handle-nya yang disalin.
2. Apa yang disalin `clone` untuk property berupa objek?
   - [x] Handle-nya, jadi kedua salinan berbagi objek di dalamnya
   - [ ] Salinan dalam
   - [ ] Tidak ada
   > __clone bisa menyalinnya secara dalam.
3. Kapan `__destruct` berjalan untuk objek tanpa siklus?
   - [x] Begitu referensi terakhirnya hilang
   - [ ] Di waktu acak kemudian
   - [ ] Tidak pernah
   > Penghitungan referensi membuatnya langsung.
4. Apa yang dihindari WeakMap?
   - [x] Membuat objek key-nya tetap hidup
   - [ ] Key ganda
   - [ ] Menyalin nilai
   > Entri hilang ketika objeknya dibebaskan.
<!-- /quiz -->
