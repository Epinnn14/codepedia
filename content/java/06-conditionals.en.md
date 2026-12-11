---
title: Making decisions
level: beginner
minutes: 25
summary: if, else if and else, the classic switch statement, switch expressions with arrows and yield, and pattern matching with instanceof and switch.
---

## if and else

The condition must be a `boolean` in parentheses. Braces are optional for a single statement, but writing them always avoids a classic bug when a second line is added later.

```java run
public class Main {
    static String grade(int score) {
        if (score >= 85) {
            return "A";
        } else if (score >= 70) {
            return "B";
        } else if (score >= 55) {
            return "C";
        }
        return "D";
    }

    public static void main(String[] args) {
        for (int s : new int[] {92, 70, 54}) {
            System.out.println(s + " " + grade(s));
        }
    }
}
```
```output
92 A
70 B
54 D
```

## switch statements

The classic `switch` jumps to the matching `case` and runs **until `break`**; forgetting `break` makes execution "fall through" into the next case. It works with integers, `char`, strings and enums.

```java run
public class Main {
    public static void main(String[] args) {
        String day = "Saturday";
        switch (day) {
            case "Saturday":
            case "Sunday":
                System.out.println("weekend");
                break;
            case "Friday":
                System.out.println("almost weekend");
                // no break: falls through!
            default:
                System.out.println("weekday");
        }
        day = "Friday";
        switch (day) {
            case "Friday":
                System.out.println("almost weekend");
            default:
                System.out.println("weekday");
        }
    }
}
```
```output
weekend
almost weekend
weekday
```

## switch expressions

Modern Java (14+) adds the **arrow** form: `case A, B -> value`. There is no fall-through, and a `switch` can **produce a value**. When a case needs several statements, use a block that ends with `yield value`. For enums and sealed types, the compiler checks that every case is covered.

```java run
public class Main {
    enum Day { MON, TUE, WED, THU, FRI, SAT, SUN }

    static String kind(Day d) {
        return switch (d) {
            case SAT, SUN -> "weekend";
            case FRI -> "almost weekend";
            default -> "weekday";
        };
    }

    static int shippingCost(String zone, double kg) {
        return switch (zone) {
            case "local" -> 10_000;
            case "island" -> {
                int base = 25_000;
                yield kg > 5 ? base + 15_000 : base;
            }
            default -> 50_000;
        };
    }

    public static void main(String[] args) {
        System.out.println(kind(Day.SUN) + ", " + kind(Day.FRI) + ", " + kind(Day.TUE));
        System.out.println(shippingCost("local", 2) + " " + shippingCost("island", 8) + " " + shippingCost("abroad", 1));
    }
}
```
```output
weekend, almost weekend, weekday
10000 40000 50000
```

## Pattern matching

`obj instanceof String s` tests the type **and** binds a variable of that type in one step. A `switch` can match on types too (Java 21): each `case Type name ->` handles one kind of value, and `when` adds an extra condition.

```java run
public class Main {
    static String describe(Object value) {
        return switch (value) {
            case null -> "nothing";
            case Integer i when i < 0 -> "negative number " + i;
            case Integer i -> "number " + i;
            case String s -> "text \"" + s + "\" of length " + s.length();
            case int[] arr -> "array of " + arr.length;
            default -> "something else";
        };
    }

    public static void main(String[] args) {
        Object[] values = {42, -3, "hai", new int[] {1, 2}, 3.5, null};
        for (Object v : values) System.out.println(describe(v));

        Object o = "Java";
        if (o instanceof String s && s.length() > 3) {
            System.out.println(s.toUpperCase());
        }
    }
}
```
```output
number 42
negative number -3
text "hai" of length 3
array of 2
something else
nothing
JAVA
```

<!-- quiz -->
1. What happens in a classic `switch` without `break`?
   - [ ] A compile error
   - [x] Execution falls through into the next case
   - [ ] The switch restarts
   > Arrow cases never fall through.
2. How does a block in a switch expression return its value?
   - [ ] `return value`
   - [x] `yield value`
   - [ ] `break value`
   > `return` would leave the whole method.
3. What does `if (o instanceof String s)` give you?
   - [ ] A copy of o
   - [x] A variable `s` of type String when the test is true
   - [ ] A new string
   > No separate cast needed.
4. What does `case Integer i when i < 0 ->` do?
   - [x] Matches negative integers only
   - [ ] Matches any integer
   - [ ] Is not valid Java
   > `when` adds a guard condition.
<!-- /quiz -->
