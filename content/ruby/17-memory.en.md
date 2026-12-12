---
title: Memory, references and copying
level: advanced
minutes: 30
summary: Variables as references, object_id and equal?, mutation versus reassignment, dup and clone as shallow copies, deep copies, freeze, the garbage collector, and WeakRef.
---

## Variables refer to objects

Every Ruby variable holds a **reference** to an object. Assigning (`b = a`) copies the reference, so both names reach the same object, and **mutating** it through one name (`b << 4`) shows through the other. **Reassigning** a name (`b = [9]`) only points that name elsewhere. `equal?` (or comparing `object_id`) tells whether two names are the same object. Small integers, symbols, `nil`, `true` and `false` are immutable, so sharing them is always safe.

<!-- diagram: names-objects -->

```ruby run
a = [1, 2, 3]
b = a
b << 4
p a, a.equal?(b)
b = [9]
p a, b

def add_song(list) = list << "Kopi Dangdut"   # the caller sees this
def replace(list) = (list = ["new"])          # only the local name changes

songs = ["Bengawan Solo"]
add_song(songs)
replace(songs)
p songs

greeting = "hi"
shout = greeting.upcase    # a new string
greeting2 = greeting
greeting2 << "!"           # mutates the shared string
p greeting, shout
```
```output
[1, 2, 3, 4]
true
[1, 2, 3, 4]
[9]
["Bengawan Solo", "Kopi Dangdut"]
"hi!"
"HI"
```

## Shallow and deep copies

`dup` and `clone` copy an object, but only one level deep: a copied array still holds the **same** inner objects, so changing an inner string or hash changes it in both. For a **deep copy**, copy each level yourself (`map(&:dup)`), or round-trip through `Marshal.dump`/`Marshal.load` for plain data. `clone` also keeps the frozen state; `dup` does not.

<!-- diagram: shallow-copy -->

```ruby run
playlist = { name: "road trip", songs: ["Bengawan Solo"] }
shallow = playlist.dup
shallow[:name] = "copy"
shallow[:songs] << "Kopi Dangdut"
p playlist

deep = Marshal.load(Marshal.dump(playlist))
deep[:songs] << "Rayuan Pulau Kelapa"
p playlist[:songs].size, deep[:songs].size

frozen = "fixed".freeze
p frozen.dup.frozen?, frozen.clone.frozen?
rows = [[1, 2], [3, 4]].freeze
rows[0] << 99   # freeze is shallow too
p rows
rows << [5]
```
```output
{name: "road trip", songs: ["Bengawan Solo", "Kopi Dangdut"]}
2
3
false
true
[[1, 2, 99], [3, 4]]
main.rb:16:in '<main>': can't modify frozen Array: [[1, 2, 99], [3, 4]] (FrozenError)
```

`freeze` is shallow as well: the outer array cannot change, but the arrays inside it can.

## Garbage collection

Ruby frees memory automatically: the **garbage collector** finds objects that nothing references any more and reclaims them. You never free memory by hand, but you can keep it alive by accident, for example in a constant or a cache that only grows. `ObjectSpace` and `GC.stat` show what the process holds, and a `WeakRef` refers to an object without keeping it alive.

```ruby run
require "weakref"
require "objspace"

CACHE = {}
def remember(key) = CACHE[key] ||= "value for #{key}" * 100

1_000.times { |i| remember(i) }
p CACHE.size, ObjectSpace.memsize_of(CACHE) > 0
CACHE.clear    # without this, the cache keeps every value alive

big = "x" * 1_000_000
ref = WeakRef.new(big)
p ref.weakref_alive?, ref.size
big = nil
p GC.count >= 0
```
```output
1000
true
true
1000000
true
```

<!-- quiz -->
1. After `b = a` with an array, what does `b << 1` change?
   - [x] The one array both names refer to
   - [ ] Only b
   - [ ] Nothing
   > b = [1] would only move the name b.
2. What does `dup` copy for an array of strings?
   - [x] The array, but the same string objects
   - [ ] Everything, deeply
   - [ ] Nothing
   > map(&:dup) copies the strings too.
3. Is `freeze` deep?
   - [x] No, inner objects can still change
   - [ ] Yes
   - [ ] Only for hashes
   > Freeze each level for full immutability.
4. How can a program keep memory alive by accident?
   - [x] A constant or cache that keeps growing
   - [ ] Using local variables
   - [ ] Calling GC.start
   > Referenced objects are never collected.
<!-- /quiz -->
