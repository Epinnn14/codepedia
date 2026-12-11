---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: Interfaces with default methods, implementing several interfaces, sealed interfaces with records, generic classes and methods, bounded type parameters, and wildcards.
---

## Interfaces

An `interface` is a contract: a list of method signatures a class promises to provide with `implements`. A class can implement **many** interfaces. Interfaces may also contain `default` methods with a body, which every implementer gets for free, and `static` helper methods.

```java run
import java.util.List;

public class Main {
    interface Shape {
        double area();
        default String describe() { return "shape with area " + String.format("%.2f", area()); }
    }

    interface Named {
        String name();
    }

    record Rect(double w, double h) implements Shape, Named {
        public double area() { return w * h; }
        public String name() { return "rectangle"; }
    }

    record Circle(double r) implements Shape {
        public double area() { return Math.PI * r * r; }
        @Override public String describe() { return "circle with area " + String.format("%.2f", area()); }
    }

    public static void main(String[] args) {
        List<Shape> shapes = List.of(new Rect(2, 3), new Circle(1));
        double total = 0;
        for (Shape s : shapes) {
            System.out.println(s instanceof Named n ? n.name() + ": " + s.describe() : s.describe());
            total += s.area();
        }
        System.out.printf("total %.2f%n", total);
    }
}
```
```output
rectangle: shape with area 6.00
circle with area 3.14
total 9.14
```

`Rect` uses the default `describe` it gets for free, while `Circle` overrides it. `s instanceof Named n` checks for the second interface.

## Sealed interfaces

A `sealed` interface lists exactly which types may implement it. Combined with records and a `switch`, the compiler knows every possible case and complains if one is missing, without a `default`.

```java run
public class Main {
    sealed interface Payment permits Cash, Card, Transfer {}
    record Cash(long amount) implements Payment {}
    record Card(long amount, String last4) implements Payment {}
    record Transfer(long amount, String bank) implements Payment {}

    static String receipt(Payment p) {
        return switch (p) {
            case Cash c -> "cash " + c.amount();
            case Card c -> "card ****" + c.last4() + " " + c.amount();
            case Transfer t -> "transfer via " + t.bank() + " " + t.amount();
        };
    }

    public static void main(String[] args) {
        Payment[] payments = {new Cash(50_000), new Card(120_000, "4242"), new Transfer(75_000, "BCA")};
        for (Payment p : payments) System.out.println(receipt(p));
    }
}
```
```output
cash 50000
card ****4242 120000
transfer via BCA 75000
```

## Generics

A **type parameter** `<T>` lets a class or method work with any type while staying type-safe: a `Box<String>` only holds strings, and the compiler inserts no casts you could get wrong. Generic methods put the parameter before the return type: `static <T> T first(List<T> list)`.

```java run
import java.util.*;

public class Main {
    static class Stack<T> {
        private final List<T> items = new ArrayList<>();
        void push(T item) { items.add(item); }
        Optional<T> pop() {
            return items.isEmpty() ? Optional.empty() : Optional.of(items.remove(items.size() - 1));
        }
        int size() { return items.size(); }
    }

    static <T> T firstOr(List<T> list, T fallback) {
        return list.isEmpty() ? fallback : list.get(0);
    }

    public static void main(String[] args) {
        Stack<String> stack = new Stack<>();
        stack.push("a");
        stack.push("b");
        System.out.println(stack.pop().orElse("empty") + " " + stack.size());
        System.out.println(stack.pop().orElse("empty") + " " + stack.pop().orElse("empty"));
        System.out.println(firstOr(List.of(3, 4), 0) + " " + firstOr(List.<String>of(), "none"));
    }
}
```
```output
b 1
a empty
3 none
```

`Optional<T>` says "maybe a value" in the type, instead of returning `null`; `orElse`, `map` and `isPresent` handle both cases.

## Bounds and wildcards

`<T extends Comparable<T>>` restricts `T` to types that can be compared, so the method may call `compareTo`. In parameters, the wildcard `List<? extends Number>` accepts a list of any number type for reading; `List<? super Integer>` accepts lists you can add integers to. The rule of thumb is **PECS**: producer `extends`, consumer `super`.

```java run
import java.util.*;

public class Main {
    static <T extends Comparable<T>> T max(List<T> items) {
        T best = items.get(0);
        for (T item : items) {
            if (item.compareTo(best) > 0) best = item;
        }
        return best;
    }

    static double sum(List<? extends Number> numbers) {
        double total = 0;
        for (Number n : numbers) total += n.doubleValue();
        return total;
    }

    static void addSquares(List<? super Integer> out, int n) {
        for (int i = 1; i <= n; i++) out.add(i * i);
    }

    public static void main(String[] args) {
        System.out.println(max(List.of(3, 9, 4)) + " " + max(List.of("kiwi", "apple")));
        System.out.println(sum(List.of(1, 2, 3)) + " " + sum(List.of(0.5, 0.25)));
        List<Number> numbers = new ArrayList<>();
        addSquares(numbers, 4);
        System.out.println(numbers);
    }
}
```
```output
9 kiwi
6.0 0.75
[1, 4, 9, 16]
```

<!-- quiz -->
1. How many interfaces can a class implement?
   - [ ] One
   - [x] Any number
   - [ ] None
   > Only one class can be extended.
2. What does a `sealed` interface allow the compiler to do?
   - [ ] Run faster
   - [x] Check that a switch covers every permitted type
   - [ ] Hide methods
   > No default case is needed.
3. What does `<T extends Comparable<T>>` mean?
   - [ ] T must be a subclass of Comparable
   - [x] T must be comparable with itself, so compareTo can be called
   - [ ] T is any type
   > Bounds unlock methods of the bound type.
4. What is `Optional<T>` for?
   - [ ] Optional parameters
   - [x] A return value that may be absent, instead of null
   - [ ] Lazy loading
   > It makes "maybe" visible in the type.
<!-- /quiz -->
