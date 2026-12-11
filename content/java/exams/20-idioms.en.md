---
title: Exam: Idioms and good style
---

<!-- quiz -->
1. What should a method return when there is no result?
   - [ ] `null`
   - [x] `Optional.empty()` or an empty collection
   - [ ] -1
   > Callers cannot forget a null check that does not exist.
2. Which type should a variable usually be declared as?
   - [x] The interface (List, Map)
   - [ ] The concrete class (ArrayList)
   - [ ] Object
   > The implementation can change in one place.
3. What is the modern way to model plain data?
   - [ ] A class with getters and setters
   - [x] A record
   - [ ] A Map<String, Object>
   > Records are concise and immutable.
<!-- /quiz -->

<!-- task -->
## Optional lookup

The first line has `id=email` pairs. Write `static Optional<String> email(String id)`. For each further line (an id), print `<id>: <email>` or `<id>: (unknown)`, then on one line the domains of the found emails in lower case, sorted and unique, joined by `, ` (or `-`). Use `Optional.map` and `orElse`, never `null` checks in the caller.

```java starter
import java.util.*;

public class Main {
    static final Map<String, String> EMAILS = new HashMap<>();

    static Optional<String> email(String id) {
        // your code here
        return Optional.empty();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        for (String pair : in.nextLine().split(" ")) {
            String[] kv = pair.split("=");
            EMAILS.put(kv[0], kv[1]);
        }
        Set<String> domains = new TreeSet<>();
        while (in.hasNext()) {
            String id = in.next();
            System.out.println(id + ": " + email(id).orElse("(unknown)"));
        }
        System.out.println(domains.isEmpty() ? "-" : String.join(", ", domains));
    }
}
```

```java solution
import java.util.*;

public class Main {
    static final Map<String, String> EMAILS = new HashMap<>();

    static Optional<String> email(String id) {
        return Optional.ofNullable(EMAILS.get(id));
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        for (String pair : in.nextLine().split(" ")) {
            String[] kv = pair.split("=");
            EMAILS.put(kv[0], kv[1]);
        }
        Set<String> domains = new TreeSet<>();
        while (in.hasNext()) {
            String id = in.next();
            Optional<String> found = email(id);
            System.out.println(id + ": " + found.orElse("(unknown)"));
            found.map(e -> e.substring(e.indexOf('@') + 1).toLowerCase()).ifPresent(domains::add);
        }
        System.out.println(domains.isEmpty() ? "-" : String.join(", ", domains));
    }
}
```

```tests
in:
ana=ana@Example.com budi=b@mail.id
ana
zaki
budi
out:
ana: ana@Example.com
zaki: (unknown)
budi: b@mail.id
example.com, mail.id
---
in:
x=x@a.io
nope
out:
nope: (unknown)
-
---
in:
a=1@z.com b=2@z.com
a
b
out:
a: 1@z.com
b: 2@z.com
z.com
```

<!-- explain -->
**Theory.** `Optional.ofNullable` turns a possibly-null lookup into an explicit "maybe". The caller then uses `orElse` for a default and `map` plus `ifPresent` to act only when there is a value, with no `null` in sight.

**Practice.** A `TreeSet` collects domains uniquely and in order. Lower-case after extracting the part after `@`.
<!-- /task -->

<!-- task -->
## Clean up the code

The starter works but uses parallel arrays and index loops. Rewrite `summary` to take a `List<Item>` of records and use streams; keep the same output. Each input line is `name qty price`; print `name×qty` for items with qty ≥ 1 joined by `, ` and ` = <total with , thousands>`, or `nothing to show`.

```java starter
import java.util.*;

public class Main {
    record Item(String name, int qty, int price) {}

    static String summary(List<Item> items) {
        // your code here
        String[] names = new String[items.size()];
        int[] qtys = new int[items.size()];
        int[] prices = new int[items.size()];
        for (int i = 0; i < items.size(); i++) {
            names[i] = items.get(i).name();
            qtys[i] = items.get(i).qty();
            prices[i] = items.get(i).price();
        }
        String out = "";
        int total = 0;
        for (int i = 0; i < names.length; i++) {
            if (qtys[i] >= 1) {
                if (!out.isEmpty()) out = out + ", ";
                out = out + names[i] + "×" + qtys[i];
                total = total + qtys[i] * prices[i];
            }
        }
        if (out.isEmpty()) return "nothing to show";
        return out + " = " + String.format("%,d", total);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Item> items = new ArrayList<>();
        while (in.hasNext()) items.add(new Item(in.next(), in.nextInt(), in.nextInt()));
        System.out.println(summary(items));
    }
}
```

```java solution
import java.util.*;
import java.util.stream.Collectors;

public class Main {
    record Item(String name, int qty, int price) {}

    static String summary(List<Item> items) {
        List<Item> kept = items.stream().filter(i -> i.qty() >= 1).toList();
        if (kept.isEmpty()) return "nothing to show";
        String names = kept.stream().map(i -> i.name() + "×" + i.qty()).collect(Collectors.joining(", "));
        int total = kept.stream().mapToInt(i -> i.qty() * i.price()).sum();
        return "%s = %,d".formatted(names, total);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Item> items = new ArrayList<>();
        while (in.hasNext()) items.add(new Item(in.next(), in.nextInt(), in.nextInt()));
        System.out.println(summary(items));
    }
}
```

```tests
in:
tea 2 5000
cake 0 18000
rice 1 12000
out:
tea×2, rice×1 = 22,000
---
in:
cake 0 1
out:
nothing to show
---
in:
salt 3 1500
out:
salt×3 = 4,500
```

<!-- explain -->
**Theory.** Parallel arrays split one concept across three variables that can drift apart; a record keeps each item together. Streams state the steps (keep, describe, total) instead of managing indexes and string concatenation by hand.

**Practice.** Filter once, then build the text with `Collectors.joining(", ")` and the total with `mapToInt(...).sum()`. Return early for the empty case.
<!-- /task -->
