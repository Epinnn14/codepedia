---
title: Variables, values and types
level: beginner
minutes: 20
summary: Declaring variables, the eight primitive types, String and other reference types, var, final constants, casting, and parsing numbers from text.
---

## Declaring variables

A variable has a type, written before its name: `int count = 3;`. The type never changes. Local variables must be given a value before they are read; the compiler refuses to read an unassigned one. `var` lets the compiler infer the type from the value (the type is still fixed).

```java run
public class Main {
    public static void main(String[] args) {
        int count = 3;
        count = count + 1;
        String city = "Bandung";
        var price = 12_500.0; // inferred: double
        boolean open = true;
        char grade = 'A';
        System.out.println(count + " " + city + " " + price + " " + open + " " + grade);
    }
}
```
```output
4 Bandung 12500.0 true A
```

## Primitive and reference types

Java has eight **primitive** types that hold plain values:

| Type | Holds |
| --- | --- |
| `int` | whole numbers, about ±2.1 billion |
| `long` | bigger whole numbers (write `10_000_000_000L`) |
| `double` | numbers with a fraction (64-bit) |
| `float`, `short`, `byte` | smaller sizes, rarely needed |
| `boolean` | `true` or `false` |
| `char` | one UTF-16 character, in single quotes |

Everything else is a **reference type**: `String`, arrays, lists, your own classes. A reference variable can be `null`, meaning it refers to nothing.

```java run
public class Main {
    public static void main(String[] args) {
        int max = Integer.MAX_VALUE;
        System.out.println(max + " " + (max + 1));
        long big = 10_000_000_000L;
        System.out.println(big * 3);
        double d = 7.0 / 2;
        System.out.println(d + " " + (7 / 2));
        String nothing = null;
        System.out.println(nothing == null);
    }
}
```
```output
2147483647 -2147483648
30000000000
3.5 3
true
```

`int` overflows silently: one past the maximum wraps to the minimum. Use `long` (or `Math.addExact`, which throws on overflow) when values can get large.

## Constants

`final` makes a variable unchangeable after it is set. Class-level constants are written `static final` in `UPPER_CASE`.

```java run
public class Main {
    static final double TAX_RATE = 0.11;
    static final int MAX_ITEMS = 50;

    public static void main(String[] args) {
        final int price = 150_000;
        double tax = price * TAX_RATE;
        System.out.println(tax + " " + MAX_ITEMS);
        price = 200_000;
    }
}
```
```output
Main.java:9: error: cannot assign a value to final variable price
```

## Casting and parsing

Java widens automatically when no information is lost (`int` to `long` or `double`). Narrowing needs a **cast**, `(int) 7.9`, which cuts off the fraction. Text is turned into numbers with `Integer.parseInt` and `Double.parseDouble`, which throw a `NumberFormatException` for bad input; `String.valueOf` and `+ ""` go the other way.

```java run
public class Main {
    public static void main(String[] args) {
        int items = 3;
        double price = 12500;          // int widened to double
        double total = price * items;  // items widened too
        int whole = (int) 7.9;
        long rounded = Math.round(7.5);
        System.out.println(total + " " + whole + " " + rounded);

        int n = Integer.parseInt("42");
        double x = Double.parseDouble("3.5");
        String s = String.valueOf(99) + "!";
        System.out.println((n + 1) + " " + (x * 2) + " " + s);
        System.out.println(Integer.parseInt("4x2"));
    }
}
```
```output
37500.0 7 8
43 7.0 99!
Exception in thread "main" java.lang.NumberFormatException: String contains digits out of radix 10: 4x2
	at Main.main(Main.java:14)
```

<!-- quiz -->
1. Which type holds a number with a fraction?
   - [ ] `int`
   - [x] `double`
   - [ ] `char`
   > `int` holds whole numbers only.
2. What is `Integer.MAX_VALUE + 1`?
   - [ ] An error
   - [x] `Integer.MIN_VALUE` (it wraps around)
   - [ ] A long
   > int overflow is silent.
3. What does `(int) 7.9` give?
   - [ ] `8`
   - [x] `7`
   - [ ] A compile error
   > Casting to int drops the fraction.
4. What does `var x = 5;` declare?
   - [ ] A variable of any type
   - [x] An `int`, inferred from the value
   - [ ] A constant
   > The type is still fixed at compile time.
<!-- /quiz -->
