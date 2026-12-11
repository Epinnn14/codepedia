---
title: Loops
level: beginner
minutes: 20
summary: for, enhanced for, while and do-while, break, continue and labels, iterating collections and maps, and modifying a list safely while looping.
---

## for and enhanced for

The counting `for (init; condition; update)` loop gives you an index. The **enhanced for** (`for (String s : list)`) visits every element of an array or collection without an index, and is the usual choice.

```java run
import java.util.List;

public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 3; i++) {
            System.out.println(i + " x 7 = " + i * 7);
        }
        List<String> fruits = List.of("mango", "salak", "durian");
        for (String f : fruits) {
            System.out.print(f.toUpperCase() + " ");
        }
        System.out.println();
        for (int i = 0; i < fruits.size(); i++) {
            System.out.println((i + 1) + ". " + fruits.get(i));
        }
    }
}
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
MANGO SALAK DURIAN 
1. mango
2. salak
3. durian
```

## while and do-while

`while` repeats while its condition is true and may run zero times. `do { … } while (cond);` checks after the body, so it always runs at least once, useful for "ask until valid".

```java run stdin="-5\n-1\n30\n"
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int n = 27, steps = 0;
        while (n != 1) {
            n = n % 2 == 0 ? n / 2 : 3 * n + 1;
            steps++;
        }
        System.out.println("Collatz steps for 27: " + steps);

        Scanner in = new Scanner(System.in);
        int age;
        do {
            age = in.nextInt();
            if (age < 0) System.out.println(age + " is not valid, reading again");
        } while (age < 0);
        System.out.println("age " + age);
    }
}
```
```output
Collatz steps for 27: 111
-5 is not valid, reading again
-1 is not valid, reading again
age 30
```

## break, continue and labels

`break` leaves the innermost loop, `continue` jumps to its next round. A **label** on an outer loop (`search:`) lets `break search` leave both loops at once.

```java run
public class Main {
    public static void main(String[] args) {
        int[][] grid = {{3, 8, 1}, {9, -2, 7}, {4, 6, 5}};
        int foundRow = -1, foundCol = -1;
        search:
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[r].length; c++) {
                if (grid[r][c] < 0) {
                    foundRow = r;
                    foundCol = c;
                    break search;
                }
            }
        }
        System.out.println("first negative at " + foundRow + "," + foundCol);

        for (int i = 1; i <= 10; i++) {
            if (i % 3 != 0) continue;
            System.out.print(i + " ");
        }
        System.out.println();
    }
}
```
```output
first negative at 1,1
3 6 9 
```

## Maps and safe removal

Loop over a map's `entrySet()` to get each key and value. Removing elements from a collection inside an enhanced `for` throws `ConcurrentModificationException`; use `removeIf`, or an explicit `Iterator` and its `remove()` method.

```java run
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Map<String, Integer> stock = new TreeMap<>(Map.of("rice", 25, "salt", 4, "coffee", 7));
        for (Map.Entry<String, Integer> e : stock.entrySet()) {
            System.out.printf("%-7s %d%n", e.getKey(), e.getValue());
        }

        List<Integer> nums = new ArrayList<>(List.of(1, 2, 3, 4, 5, 6));
        nums.removeIf(n -> n % 2 == 0);
        System.out.println(nums);

        Iterator<Integer> it = nums.iterator();
        while (it.hasNext()) {
            if (it.next() > 3) it.remove();
        }
        System.out.println(nums);
    }
}
```
```output
coffee  7
rice    25
salt    4
[1, 3, 5]
[1, 3]
```

`TreeMap` keeps keys sorted, so the output order is predictable; a `HashMap` gives no order guarantee (lesson 10).

<!-- quiz -->
1. Which loop always runs its body at least once?
   - [ ] `while`
   - [x] `do-while`
   - [ ] `for`
   > Its condition is checked after the body.
2. What does `break search` do?
   - [x] Leaves the loop labelled `search`
   - [ ] Searches the array
   - [ ] Restarts the loop
   > Labels name loops for break and continue.
3. How do you remove even numbers from an ArrayList safely?
   - [ ] `for (int n : list) list.remove(n)`
   - [x] `list.removeIf(n -> n % 2 == 0)`
   - [ ] It is impossible
   > Removing inside an enhanced for throws.
4. Which loops over keys and values of a map?
   - [x] `for (var e : map.entrySet())`
   - [ ] `for (var e : map)`
   - [ ] `map.forEachIndex`
   > Each entry has getKey() and getValue().
<!-- /quiz -->
