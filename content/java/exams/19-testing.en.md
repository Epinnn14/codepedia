---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. Which annotation runs one test per row of data?
   - [x] `@ParameterizedTest`
   - [ ] `@RepeatedTest`
   - [ ] `@Data`
   > Rows come from @CsvSource or similar.
2. What does `assertEquals(expected, actual)` report on failure?
   - [ ] Nothing
   - [x] Both values
   - [ ] Only the line
   > Argument order matters for the message.
3. Why pass a `LocalTime` into a method instead of calling `LocalTime.now()` inside?
   - [x] Tests can use fixed times
   - [ ] It is faster
   - [ ] now() is removed
   > Explicit inputs make code testable.
<!-- /quiz -->

<!-- task -->
## Make the tests pass

The starter has a tiny test harness and a buggy `slug`. A slug is lower case, with each run of characters other than `a`–`z` and `0`–`9` replaced by one `-`, and no `-` at either end. Fix `slug`; the program prints the test summary, then the slug of each input line.

```java starter
import java.util.Scanner;

public class Main {
    static String slug(String title) {
        // your code here
        return title.toLowerCase().replace(" ", "-");
    }

    public static void main(String[] args) {
        String[][] cases = {
            {"Hello World", "hello-world"},
            {"  Java 21: what's new?  ", "java-21-what-s-new"},
            {"!!!", ""},
        };
        int failed = 0;
        for (String[] c : cases) {
            String got = slug(c[0]);
            if (!got.equals(c[1])) {
                failed++;
                System.out.println("FAIL \"" + c[0] + "\": got \"" + got + "\"");
            }
        }
        System.out.println(failed == 0 ? "all tests pass" : failed + " failed");
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(slug(in.nextLine()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String slug(String title) {
        return title.toLowerCase().replaceAll("[^a-z0-9]+", "-").replaceAll("^-+|-+$", "");
    }

    public static void main(String[] args) {
        String[][] cases = {
            {"Hello World", "hello-world"},
            {"  Java 21: what's new?  ", "java-21-what-s-new"},
            {"!!!", ""},
        };
        int failed = 0;
        for (String[] c : cases) {
            String got = slug(c[0]);
            if (!got.equals(c[1])) {
                failed++;
                System.out.println("FAIL \"" + c[0] + "\": got \"" + got + "\"");
            }
        }
        System.out.println(failed == 0 ? "all tests pass" : failed + " failed");
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(slug(in.nextLine()));
    }
}
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
a--b
out:
all tests pass
a-b
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Theory.** A table of cases with expected outputs is what a JUnit `@ParameterizedTest` runs; here a loop plays that role and reports every failure. The edge cases (spaces at the ends, punctuation, nothing left) are where the naive version fails.

**Practice.** `replaceAll("[^a-z0-9]+", "-")` turns each run of unwanted characters into one dash, then `replaceAll("^-+|-+$", "")` trims dashes at both ends.
<!-- /task -->

<!-- task -->
## Testable opening hours

Write `static boolean isOpen(DayOfWeek day, LocalTime time)` for a shop open Monday to Friday 08:00–17:00 and Saturday 09:00–13:00, closed Sunday; the closing minute is closed. Input lines are `DAY HH:MM` (for example `MONDAY 08:00`); print `open` or `closed`.

```java starter
import java.time.DayOfWeek;
import java.time.LocalTime;
import java.util.Scanner;

public class Main {
    static boolean isOpen(DayOfWeek day, LocalTime time) {
        // your code here
        return false;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) {
            DayOfWeek day = DayOfWeek.valueOf(in.next());
            LocalTime time = LocalTime.parse(in.next());
            System.out.println(isOpen(day, time) ? "open" : "closed");
        }
    }
}
```

```java solution
import java.time.DayOfWeek;
import java.time.LocalTime;
import java.util.Scanner;

public class Main {
    static boolean isOpen(DayOfWeek day, LocalTime time) {
        return switch (day) {
            case SUNDAY -> false;
            case SATURDAY -> !time.isBefore(LocalTime.of(9, 0)) && time.isBefore(LocalTime.of(13, 0));
            default -> !time.isBefore(LocalTime.of(8, 0)) && time.isBefore(LocalTime.of(17, 0));
        };
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) {
            DayOfWeek day = DayOfWeek.valueOf(in.next());
            LocalTime time = LocalTime.parse(in.next());
            System.out.println(isOpen(day, time) ? "open" : "closed");
        }
    }
}
```

```tests
in:
MONDAY 08:00
out:
open
---
in:
FRIDAY 16:59
FRIDAY 17:00
SATURDAY 12:30
SATURDAY 13:00
out:
open
closed
open
closed
---
in:
SUNDAY 10:00
WEDNESDAY 07:59
SATURDAY 08:30
out:
closed
closed
closed
```

<!-- explain -->
**Theory.** Taking the day and time as parameters makes `isOpen` a pure function that a test can call with any moment, instead of depending on the real clock.

**Practice.** A switch over the `DayOfWeek` enum handles each kind of day. `!time.isBefore(open) && time.isBefore(close)` is the half-open range `open <= time < close`.
<!-- /task -->
