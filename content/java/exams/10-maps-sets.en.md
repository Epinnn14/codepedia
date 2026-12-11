---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. Which map keeps insertion order?
   - [ ] `HashMap`
   - [x] `LinkedHashMap`
   - [ ] `TreeMap`
   > TreeMap sorts by key.
2. What does `map.getOrDefault("x", 0)` return for a missing key?
   - [ ] `null`
   - [x] `0`
   - [ ] It throws
   > get would return null.
3. What does `set.add(x)` return when x is already present?
   - [ ] `true`
   - [x] `false`
   - [ ] It throws
   > Handy for detecting duplicates.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all words, lower-case them and strip the characters `.,!?` from both ends; skip words that become empty. Print `word count` lines, most frequent first and A to Z on ties. Use `merge` to count.

```java starter
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Map<String, Integer> counts = new HashMap<>();
        while (in.hasNext()) {
            String w = in.next();
            // your code here
        }
    }
}
```

```java solution
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Map<String, Integer> counts = new HashMap<>();
        while (in.hasNext()) {
            String w = in.next().toLowerCase().replaceAll("^[.,!?]+|[.,!?]+$", "");
            if (!w.isEmpty()) counts.merge(w, 1, Integer::sum);
        }
        List<Map.Entry<String, Integer>> entries = new ArrayList<>(counts.entrySet());
        entries.sort(Map.Entry.<String, Integer>comparingByValue().reversed().thenComparing(Map.Entry.comparingByKey()));
        for (Map.Entry<String, Integer> e : entries) System.out.println(e.getKey() + " " + e.getValue());
    }
}
```

```tests
in:
The cat. The hat!
out:
the 2
cat 1
hat 1
---
in:
Go, go, GO?
stop
out:
go 3
stop 1
---
in:
!!! ...
out:

```

<!-- explain -->
**Theory.** `merge(w, 1, Integer::sum)` starts a new key at 1 and adds 1 to an existing one. A `HashMap` has no order, so copy its entries into a list and sort them.

**Practice.** The anchored regular expression trims punctuation only at the ends. `comparingByValue().reversed().thenComparing(comparingByKey())` gives "count descending, then word".
<!-- /task -->

<!-- task -->
## Course overlap

Two lines list student names for two courses. Print `both: …`, `only first: …` and `only second: …` with names sorted and joined by `, `, or `-` when empty. Use `TreeSet` with `retainAll` and `removeAll` on copies.

```java starter
import java.util.*;

public class Main {
    static Set<String> toSet(String line) {
        return new TreeSet<>(Arrays.asList(line.strip().split("\\s+")));
    }

    static String show(Set<String> s) {
        // your code here
        return "-";
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Set<String> first = toSet(in.nextLine()), second = toSet(in.nextLine());
        System.out.println("both: " + show(first) + " " + second.size());
    }
}
```

```java solution
import java.util.*;

public class Main {
    static Set<String> toSet(String line) {
        return new TreeSet<>(Arrays.asList(line.strip().split("\\s+")));
    }

    static String show(Set<String> s) {
        return s.isEmpty() ? "-" : String.join(", ", s);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Set<String> first = toSet(in.nextLine()), second = toSet(in.nextLine());
        Set<String> both = new TreeSet<>(first);
        both.retainAll(second);
        Set<String> onlyFirst = new TreeSet<>(first);
        onlyFirst.removeAll(second);
        Set<String> onlySecond = new TreeSet<>(second);
        onlySecond.removeAll(first);
        System.out.println("both: " + show(both));
        System.out.println("only first: " + show(onlyFirst));
        System.out.println("only second: " + show(onlySecond));
    }
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only first: budi
only second: dedi
---
in:
x y
x y
out:
both: x, y
only first: -
only second: -
---
in:
a
b
out:
both: -
only first: a
only second: b
```

<!-- explain -->
**Theory.** `retainAll` keeps only common elements (intersection) and `removeAll` drops the other set's elements (difference); both change the set they are called on, so work on copies.

**Practice.** A `TreeSet` keeps names sorted, so `String.join` prints them in order without a separate sort.
<!-- /task -->
