---
title: Exam: Making decisions
---

<!-- quiz -->
1. What does a switch expression case `case A, B -> x` do differently from `case A:`?
   - [ ] Nothing
   - [x] No fall-through and it can produce a value
   - [ ] It is slower
   > Arrow cases end by themselves.
2. What does `case Integer i when i > 0 ->` match?
   - [x] Positive Integers
   - [ ] Any Integer
   - [ ] Only zero
   > `when` adds a guard.
3. In a classic switch, what happens without break?
   - [x] Fall-through into the next case
   - [ ] A compile error
   - [ ] Nothing
   > A common source of bugs.
<!-- /quiz -->

<!-- task -->
## Ticket price

Each line is `age day` (day is `weekday` or `weekend`). Under 3 is free (`0`), 3 to 12 costs 20000, 60 and over 25000, otherwise 40000; weekends add 10000 to any non-free ticket. Print the price, or `invalid` for an age below 0 or above 130 or an unknown day. Use a switch expression for the day.

```java starter
import java.util.Scanner;

public class Main {
    static String price(int age, String day) {
        // your code here
        return "invalid";
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(price(in.nextInt(), in.next()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String price(int age, String day) {
        int surcharge = switch (day) {
            case "weekday" -> 0;
            case "weekend" -> 10000;
            default -> -1;
        };
        if (age < 0 || age > 130 || surcharge < 0) return "invalid";
        if (age < 3) return "0";
        int base = age <= 12 ? 20000 : age >= 60 ? 25000 : 40000;
        return String.valueOf(base + surcharge);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(price(in.nextInt(), in.next()));
    }
}
```

```tests
in:
2 weekend
out:
0
---
in:
12 weekday
13 weekend
60 weekday
out:
20000
50000
25000
---
in:
30 holiday
-1 weekday
131 weekend
out:
invalid
invalid
invalid
```

<!-- explain -->
**Theory.** A switch expression returns a value from the matching arrow case; `default` covers every other string. Chained ternaries pick the base price in one expression, read from left to right.

**Practice.** Compute the surcharge first so an unknown day can be rejected together with an invalid age. Free tickets return before the surcharge is added.
<!-- /task -->

<!-- task -->
## Shapes

Each line is `circle r`, `rect w h` or `triangle b h`. Parse it into records of a sealed interface `Shape` and compute the area with a pattern-matching switch. Print the area with 2 decimals, or `unknown shape` for anything else.

```java starter
import java.util.Scanner;

public class Main {
    sealed interface Shape permits Circle, Rect, Triangle {}
    record Circle(double r) implements Shape {}
    record Rect(double w, double h) implements Shape {}
    record Triangle(double b, double h) implements Shape {}

    static Shape parse(String line) {
        String[] p = line.split(" ");
        // your code here
        return null;
    }

    static double area(Shape s) {
        return 0;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            Shape s = parse(in.nextLine());
            System.out.println(s == null ? "unknown shape" : String.format("%.2f", area(s)));
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    sealed interface Shape permits Circle, Rect, Triangle {}
    record Circle(double r) implements Shape {}
    record Rect(double w, double h) implements Shape {}
    record Triangle(double b, double h) implements Shape {}

    static Shape parse(String line) {
        String[] p = line.split(" ");
        return switch (p[0]) {
            case "circle" -> new Circle(Double.parseDouble(p[1]));
            case "rect" -> new Rect(Double.parseDouble(p[1]), Double.parseDouble(p[2]));
            case "triangle" -> new Triangle(Double.parseDouble(p[1]), Double.parseDouble(p[2]));
            default -> null;
        };
    }

    static double area(Shape s) {
        return switch (s) {
            case Circle c -> Math.PI * c.r() * c.r();
            case Rect r -> r.w() * r.h();
            case Triangle t -> t.b() * t.h() / 2;
        };
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            Shape s = parse(in.nextLine());
            System.out.println(s == null ? "unknown shape" : String.format("%.2f", area(s)));
        }
    }
}
```

```tests
in:
circle 1
out:
3.14
---
in:
rect 2 3
triangle 4 5
out:
6.00
10.00
---
in:
hexagon 2
circle 2
out:
unknown shape
12.57
```

<!-- explain -->
**Theory.** Because `Shape` is sealed, the compiler knows the only implementations, so the `switch` in `area` needs no `default` and would fail to compile if a case were missing. Each case binds a typed variable to read the record's fields.

**Practice.** Parse with a switch on the first word and return `null` for unknown names; the caller checks for `null` before computing the area.
<!-- /task -->
