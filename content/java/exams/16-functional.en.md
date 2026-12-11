---
title: Exam: Functional style and iterators
---

<!-- quiz -->
1. When does a stream pipeline run?
   - [x] When a terminal operation is called
   - [ ] At each map call
   - [ ] At compile time
   > Streams are lazy.
2. What does `Collectors.groupingBy(Sale::city, Collectors.summingInt(Sale::amount))` build?
   - [ ] A list of cities
   - [x] A map from city to total amount
   - [ ] A sum
   > The downstream collector aggregates each group.
3. What is `String::length`?
   - [ ] A field
   - [x] A method reference, like `s -> s.length()`
   - [ ] A constant
   > Method references are short lambdas.
<!-- /quiz -->

<!-- task -->
## Sales by city

Each line is `city item amount`. With streams, keep sales of at least 100, sum them per city, and print `city total` from highest to lowest total (A to Z on ties).

```java starter
import java.util.*;
import java.util.stream.*;

public class Main {
    record Sale(String city, String item, int amount) {}

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Sale> sales = new ArrayList<>();
        while (in.hasNext()) sales.add(new Sale(in.next(), in.next(), in.nextInt()));
        // your code here
    }
}
```

```java solution
import java.util.*;
import java.util.stream.*;

public class Main {
    record Sale(String city, String item, int amount) {}

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Sale> sales = new ArrayList<>();
        while (in.hasNext()) sales.add(new Sale(in.next(), in.next(), in.nextInt()));
        Map<String, Integer> totals = sales.stream()
            .filter(s -> s.amount() >= 100)
            .collect(Collectors.groupingBy(Sale::city, Collectors.summingInt(Sale::amount)));
        totals.entrySet().stream()
            .sorted(Map.Entry.<String, Integer>comparingByValue().reversed().thenComparing(Map.Entry.comparingByKey()))
            .forEach(e -> System.out.println(e.getKey() + " " + e.getValue()));
    }
}
```

```tests
in:
west tea 150
east cake 90
west rice 200
east tea 300
out:
west 350
east 300
---
in:
north a 50
out:

---
in:
b x 100
a y 100
out:
a 100
b 100
```

<!-- explain -->
**Theory.** A stream pipeline says what to compute: filter, group, sum. `groupingBy` with the downstream `summingInt` builds the per-city totals in one step.

**Practice.** Sort the map's entries with `comparingByValue().reversed()` and break ties with `comparingByKey()`. Filtering first means cities with only small sales never appear.
<!-- /task -->

<!-- task -->
## Lazy primes

Build an infinite stream of primes with `IntStream.iterate(2, n -> n + 1).filter(Main::isPrime)`. The input is `skip take`; print the selected primes separated by spaces using `skip`, `limit` and `Collectors.joining`.

```java starter
import java.util.Scanner;
import java.util.stream.*;

public class Main {
    static boolean isPrime(int n) {
        // your code here
        return false;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int skip = in.nextInt(), take = in.nextInt();
        System.out.println(skip + " " + take);
    }
}
```

```java solution
import java.util.Scanner;
import java.util.stream.*;

public class Main {
    static boolean isPrime(int n) {
        if (n < 2) return false;
        for (int d = 2; (long) d * d <= n; d++) {
            if (n % d == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int skip = in.nextInt(), take = in.nextInt();
        String primes = IntStream.iterate(2, n -> n + 1)
            .filter(Main::isPrime)
            .skip(skip)
            .limit(take)
            .mapToObj(String::valueOf)
            .collect(Collectors.joining(" "));
        System.out.println(primes);
    }
}
```

```tests
in:
0 5
out:
2 3 5 7 11
---
in:
10 3
out:
31 37 41
---
in:
99 1
out:
541
```

<!-- explain -->
**Theory.** `IntStream.iterate` without a limit is infinite, which is fine because streams are lazy: `skip` and `limit` pull only the values they need, then the pipeline stops.

**Practice.** Trial division up to the square root is enough for `isPrime`. `mapToObj(String::valueOf)` turns numbers into text so `joining` can put spaces between them.
<!-- /task -->
