---
title: Maps, dictionaries and sets
level: intermediate
minutes: 25
summary: HashMap, TreeMap and LinkedHashMap, get, getOrDefault, merge and computeIfAbsent, iteration order, HashSet and TreeSet, and why keys need equals and hashCode.
---

## Maps

A `Map<K, V>` stores values by key. `put` adds or replaces, `get` returns the value or `null`, `getOrDefault` gives a fallback, `containsKey` tests, `remove` deletes. Three implementations matter:

| Class | Order of keys |
| --- | --- |
| `HashMap` | no guaranteed order (fastest) |
| `LinkedHashMap` | insertion order |
| `TreeMap` | sorted by key |

<!-- diagram: hash-buckets -->

```java run
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> stock = new LinkedHashMap<>();
        stock.put("rice", 25);
        stock.put("salt", 4);
        stock.put("coffee", 7);
        stock.put("salt", stock.get("salt") - 1);
        System.out.println(stock + " " + stock.size());
        System.out.println(stock.get("tea") + " " + stock.getOrDefault("tea", 0) + " " + stock.containsKey("rice"));
        stock.remove("rice");
        System.out.println(new TreeMap<>(stock));
    }
}
```
```output
{rice=25, salt=3, coffee=7} 3
null 0 true
{coffee=7, salt=3}
```

`get` returns `null` for a missing key; unboxing that `null` into an `int` throws a `NullPointerException`, which is why `getOrDefault` exists.

## Counting and grouping

`merge(key, 1, Integer::sum)` adds 1 to the count, starting from 1 when the key is new. `computeIfAbsent(key, k -> new ArrayList<>())` returns the list for a key, creating it the first time; perfect for grouping.

```java run
import java.util.*;

public class Main {
    public static void main(String[] args) {
        String[] words = "the cat and the hat and the bat".split(" ");
        Map<String, Integer> counts = new TreeMap<>();
        for (String w : words) counts.merge(w, 1, Integer::sum);
        System.out.println(counts);

        Map<Character, List<String>> byLetter = new TreeMap<>();
        for (String w : words) {
            byLetter.computeIfAbsent(w.charAt(0), k -> new ArrayList<>()).add(w);
        }
        System.out.println(byLetter);

        List<Map.Entry<String, Integer>> top = new ArrayList<>(counts.entrySet());
        top.sort(Map.Entry.<String, Integer>comparingByValue().reversed());
        System.out.println(top.subList(0, 2));
    }
}
```
```output
{and=2, bat=1, cat=1, hat=1, the=3}
{a=[and, and], b=[bat], c=[cat], h=[hat], t=[the, the, the]}
[the=3, and=2]
```

## Sets

A `Set<E>` holds each value at most once. `HashSet` has no order, `LinkedHashSet` keeps insertion order, `TreeSet` keeps values sorted. `add` returns `false` if the value was already there. Set algebra uses the bulk methods `retainAll` (intersection), `addAll` (union) and `removeAll` (difference), which change the set, so work on a copy.

```java run
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Set<String> morning = new TreeSet<>(List.of("Ana", "Budi", "Cici"));
        Set<String> evening = new TreeSet<>(List.of("Cici", "Dedi"));
        System.out.println(morning.add("Ana") + " " + morning.contains("Budi"));

        Set<String> both = new TreeSet<>(morning);
        both.retainAll(evening);
        Set<String> all = new TreeSet<>(morning);
        all.addAll(evening);
        Set<String> onlyMorning = new TreeSet<>(morning);
        onlyMorning.removeAll(evening);
        System.out.println(both + " " + all + " " + onlyMorning);

        List<Integer> unique = new ArrayList<>(new LinkedHashSet<>(List.of(3, 1, 3, 2, 1)));
        System.out.println(unique);
    }
}
```
```output
false true
[Cici] [Ana, Budi, Cici, Dedi] [Ana, Budi]
[3, 1, 2]
```

## Keys need equals and hashCode

Hash-based collections find keys with `hashCode()` and confirm them with `equals()`. Two objects that are "equal" must have the same hash code. Records and `String` already do this right; for your own classes, use a record or generate both methods together (lesson 11).

```java run
import java.util.*;

public class Main {
    record Cell(int row, int col) {}

    static class Plain {
        final int row, col;
        Plain(int row, int col) { this.row = row; this.col = col; }
    }

    public static void main(String[] args) {
        Map<Cell, String> board = new HashMap<>();
        board.put(new Cell(1, 1), "X");
        System.out.println(board.get(new Cell(1, 1)));

        Map<Plain, String> broken = new HashMap<>();
        broken.put(new Plain(1, 1), "X");
        System.out.println(broken.get(new Plain(1, 1)));
    }
}
```
```output
X
null
```

`Plain` inherits `equals` from `Object`, which compares identity, so a second `new Plain(1, 1)` is a different key and the lookup returns `null`.

<!-- quiz -->
1. Which map keeps keys sorted?
   - [ ] `HashMap`
   - [x] `TreeMap`
   - [ ] `LinkedHashMap`
   > LinkedHashMap keeps insertion order.
2. What does `counts.merge(w, 1, Integer::sum)` do?
   - [ ] Sets the count to 1
   - [x] Adds 1, starting at 1 for a new key
   - [ ] Merges two maps
   > The function combines old and new values.
3. What does `set.retainAll(other)` compute?
   - [ ] The union, in a new set
   - [x] The intersection, changing `set`
   - [ ] The difference
   > Work on a copy to keep the original.
4. Why can a HashMap fail to find an equal-looking key?
   - [ ] HashMap is broken
   - [x] The key class does not override equals and hashCode
   - [ ] Keys must be strings
   > Records override both automatically.
<!-- /quiz -->
