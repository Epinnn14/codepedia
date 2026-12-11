---
title: Exam: Lists, arrays and tuples
---

<!-- quiz -->
1. Which list cannot be changed after creation?
   - [ ] `new ArrayList<>()`
   - [x] `List.of(1, 2)`
   - [ ] `new LinkedList<>()`
   > add throws UnsupportedOperationException.
2. What does `Comparator.comparing(P::age).reversed()` sort by?
   - [x] Age, oldest first
   - [ ] Age, youngest first
   - [ ] Name
   > reversed flips the order.
3. What replaces tuples in modern Java?
   - [x] Records
   - [ ] Arrays of Object
   - [ ] Maps
   > They have named, typed components.
<!-- /quiz -->

<!-- task -->
## Top three

Each line is `name score`. Store the entries as records and print the three highest as `rank. name score` (fewer if there are fewer); ties sorted by name A to Z. Use `List.sort` with a `Comparator`.

```java starter
import java.util.*;

public class Main {
    record Entry(String name, int score) {}

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Entry> entries = new ArrayList<>();
        while (in.hasNext()) entries.add(new Entry(in.next(), in.nextInt()));
        // your code here
    }
}
```

```java solution
import java.util.*;

public class Main {
    record Entry(String name, int score) {}

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Entry> entries = new ArrayList<>();
        while (in.hasNext()) entries.add(new Entry(in.next(), in.nextInt()));
        entries.sort(Comparator.comparingInt(Entry::score).reversed().thenComparing(Entry::name));
        for (int i = 0; i < Math.min(3, entries.size()); i++) {
            Entry e = entries.get(i);
            System.out.println((i + 1) + ". " + e.name() + " " + e.score());
        }
    }
}
```

```tests
in:
ana 70
budi 95
cici 80
dedi 60
out:
1. budi 95
2. cici 80
3. ana 70
---
in:
zaki 50
adi 50
out:
1. adi 50
2. zaki 50
---
in:
x 1
y 3
z 3
w 3
out:
1. w 3
2. y 3
3. z 3
```

<!-- explain -->
**Theory.** A record bundles name and score with typed accessors. `comparingInt(...).reversed().thenComparing(...)` builds a two-level ordering without writing compare logic by hand.

**Practice.** Sort the whole list, then print up to `Math.min(3, size)` entries so short lists work too.
<!-- /task -->

<!-- task -->
## Rotate and chunk

The first line holds numbers, the second `k size`. Write generic `static <T> List<T> rotate(List<T> xs, int k)` (left by k, k may exceed the size, new list) and `static <T> List<List<T>> chunk(List<T> xs, int size)`. Print the rotated list and its chunks.

```java starter
import java.util.*;

public class Main {
    static <T> List<T> rotate(List<T> xs, int k) {
        // your code here
        return xs;
    }

    static <T> List<List<T>> chunk(List<T> xs, int size) {
        return List.of();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Integer> nums = new ArrayList<>();
        for (String s : in.nextLine().strip().split("\\s+")) nums.add(Integer.parseInt(s));
        int k = in.nextInt(), size = in.nextInt();
        List<Integer> rotated = rotate(nums, k);
        System.out.println(rotated);
        System.out.println(chunk(rotated, size));
    }
}
```

```java solution
import java.util.*;

public class Main {
    static <T> List<T> rotate(List<T> xs, int k) {
        if (xs.isEmpty()) return List.of();
        int s = k % xs.size();
        List<T> out = new ArrayList<>(xs.subList(s, xs.size()));
        out.addAll(xs.subList(0, s));
        return out;
    }

    static <T> List<List<T>> chunk(List<T> xs, int size) {
        List<List<T>> out = new ArrayList<>();
        for (int i = 0; i < xs.size(); i += size) out.add(xs.subList(i, Math.min(i + size, xs.size())));
        return out;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Integer> nums = new ArrayList<>();
        for (String s : in.nextLine().strip().split("\\s+")) nums.add(Integer.parseInt(s));
        int k = in.nextInt(), size = in.nextInt();
        List<Integer> rotated = rotate(nums, k);
        System.out.println(rotated);
        System.out.println(chunk(rotated, size));
    }
}
```

```tests
in:
1 2 3 4 5
2 2
out:
[3, 4, 5, 1, 2]
[[3, 4], [5, 1], [2]]
---
in:
7 8 9
4 3
out:
[8, 9, 7]
[[8, 9, 7]]
---
in:
1 2 3 4
0 1
out:
[1, 2, 3, 4]
[[1], [2], [3], [4]]
```

<!-- explain -->
**Theory.** A type parameter `<T>` makes the methods work for any element type while keeping it: `rotate` of a `List<Integer>` returns `List<Integer>`. `subList` is a view of the original, so copy it into a new list before adding.

**Practice.** `k % size` handles large shifts (guard the empty list first). Chunks use `Math.min(i + size, size())` so the last one may be shorter.
<!-- /task -->
