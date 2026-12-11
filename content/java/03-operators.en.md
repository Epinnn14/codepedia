---
title: Operators and expressions
level: beginner
minutes: 15
summary: Arithmetic and integer division, % and Math, comparison with == versus equals, logical operators, the ternary operator, and compound assignment.
---

## Arithmetic

`+ - * / %` work as usual. When both sides are integers, `/` divides as integers (the fraction is dropped) and `%` gives the remainder, which keeps the sign of the left side; `Math.floorMod` always gives a non-negative remainder for a positive divisor. Make one side `double` to get a fraction. `Math` has `pow`, `sqrt`, `abs`, `max`, `round` and more.

```java run
public class Main {
    public static void main(String[] args) {
        int a = 17, b = 5;
        System.out.println((a + b) + " " + (a - b) + " " + (a * b) + " " + (a / b) + " " + (a % b));
        System.out.println((double) a / b + " " + (-17 / 5) + " " + (-17 % 5) + " " + Math.floorMod(-17, 5));
        System.out.println(Math.pow(2, 10) + " " + Math.sqrt(2) + " " + Math.abs(-4) + " " + Math.max(3, 9));
        System.out.println(0.1 + 0.2);
    }
}
```
```output
22 12 85 3 2
3.4 -3 -2 3
1024.0 1.4142135623730951 4 9
0.30000000000000004
```

Floating-point numbers are binary approximations, so `0.1 + 0.2` is not exactly `0.3`. For money, use whole units (rupiah, cents) in a `long`, or `BigDecimal`.

## Comparison: == and equals

`== != < <= > >=` compare primitives by value. For objects, `==` asks "is this the **same object**?", not "same content". Compare strings and other objects with `.equals(…)`. This is one of the most common Java bugs.

```java run
public class Main {
    public static void main(String[] args) {
        String a = "java";
        String b = new String("java");
        System.out.println(a == b);
        System.out.println(a.equals(b));
        System.out.println("Java".equalsIgnoreCase(a));
        System.out.println("apple".compareTo("banana") < 0);
        int score = 72;
        System.out.println(score >= 70 && score <= 100);
    }
}
```
```output
false
true
true
true
true
```

`compareTo` returns a negative number, zero or a positive number, the same convention used for sorting.

## Logic and the ternary operator

`&&` and `||` evaluate the right side only when needed (**short-circuit**), so `s != null && s.isEmpty()` is safe. `!` negates. `condition ? a : b` picks one of two values in an expression.

```java run
public class Main {
    public static void main(String[] args) {
        String nickname = null;
        boolean hasNick = nickname != null && !nickname.isEmpty();
        System.out.println(hasNick);

        int items = 1;
        String label = items == 1 ? "item" : "items";
        System.out.println(items + " " + label);

        int age = 20;
        System.out.println(age >= 18 ? "adult" : "minor");
    }
}
```
```output
false
1 item
adult
```

## Compound assignment and increments

`+=`, `-=`, `*=`, `/=` and `%=` update a variable in place. `x++` increases `x` after using its value, `++x` before. Keep them on their own line to avoid confusion.

```java run
public class Main {
    public static void main(String[] args) {
        int total = 10;
        total += 5;
        total *= 2;
        total -= 1;
        System.out.println(total);

        int i = 5;
        int a = i++; // a gets 5, then i becomes 6
        int b = ++i; // i becomes 7, then b gets 7
        System.out.println(a + " " + b + " " + i);
    }
}
```
```output
29
5 7 7
```

<!-- quiz -->
1. What is `7 / 2` when both are `int`?
   - [ ] `3.5`
   - [x] `3`
   - [ ] `4`
   > Integer division drops the fraction.
2. How should you compare two strings’ contents?
   - [ ] `a == b`
   - [x] `a.equals(b)`
   - [ ] `a = b`
   > `==` compares object identity.
3. Why is `s != null && s.isEmpty()` safe when `s` is null?
   - [x] `&&` stops after a false left side
   - [ ] isEmpty handles null
   - [ ] It is not safe
   > Short-circuit evaluation skips the right side.
4. What is `Math.floorMod(-7, 3)`?
   - [ ] `-1`
   - [x] `2`
   - [ ] `1`
   > `-7 % 3` would give -1.
<!-- /quiz -->
