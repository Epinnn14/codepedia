---
title: Exam: Modules and the standard library
---

<!-- quiz -->
1. What is visible to other packages?
   - [x] Only `public` members (and `protected` to subclasses)
   - [ ] Everything
   - [ ] Only static members
   > Package-private and private stay hidden.
2. Which package is imported automatically?
   - [ ] `java.util`
   - [x] `java.lang`
   - [ ] `java.io`
   > String, Math and Integer live there.
3. Which type represents a date without time or zone?
   - [x] `LocalDate`
   - [ ] `Date`
   - [ ] `Instant`
   > java.time types are immutable.
<!-- /quiz -->

<!-- task -->
## Due dates

Each line is `YYYY-MM-DD days`. Using `java.time.LocalDate`, add the days and print `<due date> (<DAY_OF_WEEK>)`, for example `2026-09-16 (WEDNESDAY)`. Print `invalid date` if `LocalDate.parse` fails.

```java starter
import java.util.Scanner;

public class Main {
    static String due(String date, int days) {
        // your code here
        return date;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(due(in.next(), in.nextInt()));
    }
}
```

```java solution
import java.time.LocalDate;
import java.time.format.DateTimeParseException;
import java.util.Scanner;

public class Main {
    static String due(String date, int days) {
        try {
            LocalDate d = LocalDate.parse(date).plusDays(days);
            return d + " (" + d.getDayOfWeek() + ")";
        } catch (DateTimeParseException e) {
            return "invalid date";
        }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(due(in.next(), in.nextInt()));
    }
}
```

```tests
in:
2026-08-17 30
out:
2026-09-16 (WEDNESDAY)
---
in:
2026-12-25 7
2024-02-28 1
out:
2027-01-01 (FRIDAY)
2024-02-29 (THURSDAY)
---
in:
2026-02-30 1
out:
invalid date
```

<!-- explain -->
**Theory.** The standard library's `java.time` handles month lengths and leap years; `LocalDate` is immutable, so `plusDays` returns a new date. Parsing an impossible date throws `DateTimeParseException`.

**Practice.** Import from `java.time` and `java.time.format`. `getDayOfWeek()` returns an enum whose name prints in capitals.
<!-- /task -->

<!-- task -->
## Exact money

Each line is a price and a quantity, such as `19.99 3`. Using `BigDecimal`, print the line total, the 11% tax (rounded HALF_UP to 2 decimals) and the total with tax, separated by spaces. Finally print `grand <sum of totals with tax>`.

```java starter
import java.math.BigDecimal;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        BigDecimal grand = BigDecimal.ZERO;
        while (in.hasNext()) {
            BigDecimal price = new BigDecimal(in.next());
            int qty = in.nextInt();
            // your code here
        }
        System.out.println("grand " + grand);
    }
}
```

```java solution
import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        BigDecimal grand = BigDecimal.ZERO;
        BigDecimal rate = new BigDecimal("0.11");
        while (in.hasNext()) {
            BigDecimal price = new BigDecimal(in.next());
            int qty = in.nextInt();
            BigDecimal total = price.multiply(BigDecimal.valueOf(qty));
            BigDecimal tax = total.multiply(rate).setScale(2, RoundingMode.HALF_UP);
            BigDecimal withTax = total.add(tax);
            System.out.println(total + " " + tax + " " + withTax);
            grand = grand.add(withTax);
        }
        System.out.println("grand " + grand);
    }
}
```

```tests
in:
19.99 3
out:
59.97 6.60 66.57
grand 66.57
---
in:
0.10 3
2.50 1
out:
0.30 0.03 0.33
2.50 0.28 2.78
grand 3.11
---
in:
100 2
out:
200 22.00 222.00
grand 222.00
```

<!-- explain -->
**Theory.** `BigDecimal` stores decimal digits exactly, so 0.10 × 3 is exactly 0.30, which `double` cannot promise. It is immutable: every operation returns a new value that must be kept.

**Practice.** Create values from strings (`new BigDecimal("0.11")`), not doubles. Round only the tax with `setScale(2, RoundingMode.HALF_UP)`; the totals keep their natural scale.
<!-- /task -->
