---
title: Memory, references and copying
level: advanced
minutes: 30
summary: Copy-on-write arrays, objects as handles, clone and __clone for deep copies, & references, reference counting with __destruct, the cycle collector, and WeakMap.
---

## Arrays copy, objects share

Assigning an **array** gives the new variable its own copy. PHP makes this cheap with **copy-on-write**: both variables share the same memory until one of them changes. Assigning an **object** copies a *handle*, so both variables reach the same object. The same rules apply when passing arguments to functions.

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

`===` on objects is true only for the same instance; `==` compares their properties.

## clone, shallow and deep

`clone $obj` makes a new object with copies of the properties. Array properties are copied too (they are values), but object properties still point at the same inner objects: a **shallow copy**. Define `__clone` to deep-copy those inner objects. `&` creates a **reference**: two names for one variable, which is rarely needed outside `foreach` and functions like `sort`.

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

## When memory is freed

PHP counts references to each value. When the count drops to zero (the last variable is unset, reassigned or goes out of scope), the memory is freed **immediately** and the object's `__destruct` runs. Objects that refer to each other in a cycle never reach zero, so a separate **cycle collector** finds and frees them from time to time. A `WeakMap` holds data about objects without keeping them alive. In web requests all memory is released at the end of the request anyway.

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
1. After `$b = $a;` where `$a` is an array, does `$b[] = 1;` change `$a`?
   - [x] No, arrays are copied (lazily)
   - [ ] Yes
   - [ ] Only the first time
   > Objects are different: their handle is copied.
2. What does `clone` copy for an object property?
   - [x] The handle, so both copies share the inner object
   - [ ] A deep copy
   - [ ] Nothing
   > __clone can deep-copy it.
3. When does `__destruct` run for an object without cycles?
   - [x] As soon as the last reference is gone
   - [ ] At a random later time
   - [ ] Never
   > Reference counting makes it immediate.
4. What does a WeakMap avoid?
   - [x] Keeping its key objects alive
   - [ ] Duplicate keys
   - [ ] Copying values
   > Entries vanish when the object is freed.
<!-- /quiz -->
