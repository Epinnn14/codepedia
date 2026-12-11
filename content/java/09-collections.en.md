---
title: Lists, arrays and tuples
level: intermediate
minutes: 25
summary: Arrays and the Arrays helpers, ArrayList and the List interface, immutable List.of, sorting with Comparator, and records as lightweight tuples.
---

## Arrays

An array has a fixed length chosen when it is created: `new int[5]` (filled with zeros) or `{3, 1, 2}`. Elements are indexed from 0 and `length` is a field, not a method. `Arrays.toString`, `Arrays.sort`, `Arrays.fill` and `Arrays.copyOf` are the everyday helpers. Printing an array directly shows a cryptic type and address, so use `Arrays.toString`.

<!-- diagram: list-index -->

```java run
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] scores = {78, 92, 85};
        String[] names = new String[2];
        names[0] = "Ana";
        System.out.println(Arrays.toString(scores) + " " + scores.length + " " + scores[scores.length - 1]);
        System.out.println(Arrays.toString(names));
        int[] sorted = Arrays.copyOf(scores, scores.length);
        Arrays.sort(sorted);
        System.out.println(Arrays.toString(sorted) + " " + Arrays.toString(scores));
        int[][] grid = new int[2][3];
        grid[1][2] = 7;
        System.out.println(Arrays.deepToString(grid));
    }
}
```
```output
[78, 92, 85] 3 85
[Ana, null]
[78, 85, 92] [78, 92, 85]
[[0, 0, 0], [0, 0, 7]]
```

Unused slots of an object array hold `null`. On a desktop JVM, reading outside an array throws `ArrayIndexOutOfBoundsException`; in this browser build bounds are not checked, so always keep indexes within `0 .. length - 1`.

## ArrayList and List

`ArrayList<E>` is a resizable list: `add`, `get`, `set`, `remove`, `size`, `contains`, `indexOf`. Declare variables with the **interface** type `List<String>` so the implementation can change later. Lists hold objects only, so numbers are stored as `Integer` (Java boxes and unboxes them automatically).

```java run
import java.util.ArrayList;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> queue = new ArrayList<>();
        queue.add("Ana");
        queue.add("Budi");
        queue.add("Cici");
        queue.add(0, "Dedi");
        queue.remove("Budi");
        queue.set(1, "Eka");
        System.out.println(queue + " " + queue.size() + " " + queue.get(0) + " " + queue.contains("Cici"));

        List<Integer> nums = new ArrayList<>(List.of(10, 20, 30));
        nums.remove(Integer.valueOf(20)); // the value 20
        nums.remove(0);                   // the element at index 0
        System.out.println(nums);
    }
}
```
```output
[Dedi, Eka, Cici] 3 Dedi true
[30]
```

`remove(int)` removes by **index** while `remove(Object)` removes by **value**; with a `List<Integer>` the difference matters.

## Immutable lists

`List.of(…)` creates an **unmodifiable** list: calling `add` throws `UnsupportedOperationException`. Use it for fixed data; wrap it in `new ArrayList<>(…)` when you need to change it. `List.copyOf` makes an unmodifiable copy.

```java run
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<String> days = List.of("Mon", "Tue", "Wed");
        try {
            days.add("Thu");
        } catch (UnsupportedOperationException e) {
            System.out.println("List.of cannot change");
        }
        System.out.println(days);
    }
}
```
```output
List.of cannot change
[Mon, Tue, Wed]
```

## Sorting with Comparator

`list.sort(comparator)` sorts in place. `Comparator.comparing(Product::price)` builds a comparator from a key; `.reversed()` flips it and `.thenComparing(…)` breaks ties. `Collections.sort(list)` and `list.sort(null)` use the natural order.

```java run
import java.util.*;

public class Main {
    record Product(String name, int price) {}

    public static void main(String[] args) {
        List<Integer> nums = new ArrayList<>(List.of(10, 9, 1, 25));
        Collections.sort(nums);
        System.out.println(nums + " max " + Collections.max(nums));

        List<Product> products = new ArrayList<>(List.of(
            new Product("tea", 5000), new Product("cake", 18000), new Product("rice", 12000), new Product("milk", 12000)));
        products.sort(Comparator.comparingInt(Product::price).reversed().thenComparing(Product::name));
        for (Product p : products) System.out.println(p.name() + " " + p.price());
    }
}
```
```output
[1, 9, 10, 25] max 25
cake 18000
milk 12000
rice 12000
tea 5000
```

## Records as tuples

Java has no tuple type. A **record** (Java 16) is the idiomatic replacement: `record Pair(String key, int value) {}` declares an immutable class with a constructor, accessors `key()` and `value()`, `equals`, `hashCode` and a readable `toString`, in one line. Use one to return several values from a method.

```java run
public class Main {
    record MinMax(int min, int max) {}

    static MinMax minMax(int... values) {
        int lo = values[0], hi = values[0];
        for (int v : values) {
            lo = Math.min(lo, v);
            hi = Math.max(hi, v);
        }
        return new MinMax(lo, hi);
    }

    public static void main(String[] args) {
        MinMax r = minMax(7, 3, 9, 4);
        System.out.println(r + " range " + (r.max() - r.min()));
        System.out.println(r.equals(new MinMax(3, 9)));
    }
}
```
```output
MinMax[min=3, max=9] range 6
true
```

<!-- quiz -->
1. How do you print an int array readably?
   - [ ] `System.out.println(arr)`
   - [x] `Arrays.toString(arr)`
   - [ ] `arr.toString()`
   > Printing the array itself shows its type and address.
2. What does `list.remove(0)` do on a `List<Integer>`?
   - [ ] Removes the value 0
   - [x] Removes the element at index 0
   - [ ] Clears the list
   > Use `remove(Integer.valueOf(0))` for the value.
3. What happens on `List.of(1, 2).add(3)`?
   - [ ] Returns [1, 2, 3]
   - [x] Throws UnsupportedOperationException
   - [ ] A compile error
   > List.of lists are unmodifiable.
4. What does a `record` give you for free?
   - [ ] Mutable fields
   - [x] Constructor, accessors, equals, hashCode and toString
   - [ ] A database table
   > Records are immutable data carriers.
<!-- /quiz -->
