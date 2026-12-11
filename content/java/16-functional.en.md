---
title: Functional style and iterators
level: advanced
minutes: 25
summary: Lambdas and method references, the Stream API with map, filter and reduce, collectors for grouping and joining, Optional, and custom Iterable classes.
---

## Streams

A **stream** is a pipeline over a source (a collection, an array, a range): intermediate steps such as `filter`, `map`, `sorted` and `distinct` describe the work, and a terminal step such as `toList`, `sum`, `count` or `collect` runs it. Streams never change their source, and they are lazy: nothing happens until the terminal step.

<!-- diagram: pipeline -->

```java run
import java.util.List;

public class Main {
    record Order(String customer, int total, boolean paid) {}

    public static void main(String[] args) {
        List<Order> orders = List.of(
            new Order("Ana", 120_000, true),
            new Order("Budi", 45_000, false),
            new Order("Ana", 80_000, true),
            new Order("Cici", 200_000, true));

        List<Integer> paidTotals = orders.stream().filter(Order::paid).map(Order::total).toList();
        int revenue = orders.stream().filter(Order::paid).mapToInt(Order::total).sum();
        long bigOnes = orders.stream().filter(o -> o.total() >= 100_000).count();
        List<String> names = orders.stream().map(Order::customer).distinct().sorted().toList();
        System.out.println(paidTotals + " " + revenue + " " + bigOnes + " " + names);
        System.out.println(orders.stream().anyMatch(o -> !o.paid()) + " " + orders.stream().allMatch(o -> o.total() > 0));
    }
}
```
```output
[120000, 80000, 200000] 400000 2 [Ana, Budi, Cici]
true true
```

`mapToInt` produces an `IntStream` with numeric helpers (`sum`, `average`, `max`) and no boxing. `Order::paid` is a method reference for `o -> o.paid()`.

## Collectors

`collect` with a `Collector` builds richer results: `Collectors.joining` makes a string, `groupingBy` makes a map of groups, `counting` and `summingInt` aggregate each group, `partitioningBy` splits into true and false.

```java run
import java.util.*;
import java.util.stream.*;

public class Main {
    record Sale(String city, String item, int amount) {}

    public static void main(String[] args) {
        List<Sale> sales = List.of(
            new Sale("Bandung", "tea", 120), new Sale("Medan", "cake", 80),
            new Sale("Bandung", "rice", 45), new Sale("Solo", "tea", 200));

        Map<String, Integer> byCity = sales.stream()
            .collect(Collectors.groupingBy(Sale::city, TreeMap::new, Collectors.summingInt(Sale::amount)));
        Map<String, Long> itemCounts = sales.stream()
            .collect(Collectors.groupingBy(Sale::item, TreeMap::new, Collectors.counting()));
        Map<Boolean, List<String>> big = sales.stream()
            .collect(Collectors.partitioningBy(s -> s.amount() >= 100, Collectors.mapping(Sale::item, Collectors.toList())));
        String cities = sales.stream().map(Sale::city).distinct().collect(Collectors.joining(", ", "[", "]"));
        System.out.println(byCity);
        System.out.println(itemCounts);
        System.out.println(big);
        System.out.println(cities);
    }
}
```
```output
{Bandung=165, Medan=80, Solo=200}
{cake=1, rice=1, tea=2}
{false=[cake, rice], true=[tea, tea]}
[Bandung, Medan, Solo]
```

## reduce and Optional

`reduce` folds a stream into one value. Without a starting value it returns an `Optional`, because an empty stream has no answer; `max`, `min` and `findFirst` do the same.

```java run
import java.util.*;
import java.util.stream.*;

public class Main {
    public static void main(String[] args) {
        List<Integer> nums = List.of(4, 8, 15, 16, 23, 42);
        int product = nums.stream().limit(3).reduce(1, (a, b) -> a * b);
        Optional<Integer> largest = nums.stream().reduce(Integer::max);
        Optional<Integer> none = Stream.<Integer>empty().reduce(Integer::max);
        System.out.println(product + " " + largest.orElse(-1) + " " + none.orElse(-1) + " " + none.isPresent());

        Optional<String> firstLong = Stream.of("go", "java", "kotlin").filter(s -> s.length() > 4).findFirst();
        System.out.println(firstLong.map(String::toUpperCase).orElse("none"));
        System.out.println(IntStream.rangeClosed(1, 5).map(i -> i * i).boxed().toList());
    }
}
```
```output
480 42 -1 false
KOTLIN
[1, 4, 9, 16, 25]
```

## Iterators and lazy sequences

Any class that implements `Iterable<T>` works in an enhanced `for`; it only needs an `iterator()` method returning an `Iterator` with `hasNext` and `next`. `Stream.iterate` and `Stream.generate` make **infinite** streams that `limit` or `takeWhile` cut short.

```java run
import java.util.Iterator;
import java.util.stream.Stream;

public class Main {
    record Range(int from, int to, int step) implements Iterable<Integer> {
        public Iterator<Integer> iterator() {
            return new Iterator<>() {
                private int next = from;
                public boolean hasNext() { return next < to; }
                public void remove() { throw new UnsupportedOperationException(); } // needed in the browser build only
                public Integer next() {
                    int v = next;
                    next += step;
                    return v;
                }
            };
        }
    }

    public static void main(String[] args) {
        for (int n : new Range(0, 20, 5)) System.out.print(n + " ");
        System.out.println();
        System.out.println(Stream.iterate(new long[] {0, 1}, p -> new long[] {p[1], p[0] + p[1]})
            .map(p -> p[0]).limit(10).toList());
        System.out.println(Stream.iterate(1, n -> n * 2).takeWhile(n -> n < 100).toList());
    }
}
```
```output
0 5 10 15 
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
[1, 2, 4, 8, 16, 32, 64]
```

<!-- quiz -->
1. When does a stream pipeline actually run?
   - [ ] At each intermediate step
   - [x] When the terminal operation is called
   - [ ] Never
   > Streams are lazy.
2. Does `list.stream().map(…)` change `list`?
   - [ ] Yes
   - [x] No, it produces new values
   - [ ] Only for ArrayList
   > Collect the result with toList().
3. Why does `reduce(Integer::max)` return an Optional?
   - [x] An empty stream has no maximum
   - [ ] For speed
   - [ ] Integers can be null
   > Give a start value to get a plain result.
4. What does a class need to work in an enhanced `for`?
   - [ ] To extend ArrayList
   - [x] To implement Iterable
   - [ ] A size() method
   > Its iterator() supplies the values.
<!-- /quiz -->
