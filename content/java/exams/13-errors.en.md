---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. Which exception type must be caught or declared?
   - [ ] IllegalArgumentException
   - [x] IOException
   - [ ] NullPointerException
   > IOException is checked.
2. Why must `catch (NumberFormatException e)` come before `catch (IllegalArgumentException e)`?
   - [ ] Alphabetical order
   - [x] It is a subclass; otherwise it would be unreachable
   - [ ] No reason
   > The first matching catch wins.
3. What does try-with-resources call automatically?
   - [x] `close()`
   - [ ] `flush()`
   - [ ] `finalize()`
   > Even when an exception is thrown.
<!-- /quiz -->

<!-- task -->
## Parse a date

Write `static int[] parseDate(String s)` for `YYYY-MM-DD` text that throws `IllegalArgumentException` with message `bad format`, `bad month` (not 1 to 12) or `bad day` (not valid for that month, February 29 only in leap years). Print `ok y/m/d` or `error: <message>` per line. Do not use java.time.

```java starter
import java.util.Scanner;

public class Main {
    static int[] parseDate(String s) {
        // your code here
        return new int[] {0, 0, 0};
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            try {
                int[] d = parseDate(in.nextLine());
                System.out.println("ok " + d[0] + "/" + d[1] + "/" + d[2]);
            } catch (IllegalArgumentException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static int[] parseDate(String s) {
        if (!s.matches("\\d{4}-\\d{2}-\\d{2}")) throw new IllegalArgumentException("bad format");
        int y = Integer.parseInt(s.substring(0, 4));
        int m = Integer.parseInt(s.substring(5, 7));
        int d = Integer.parseInt(s.substring(8, 10));
        if (m < 1 || m > 12) throw new IllegalArgumentException("bad month");
        boolean leap = y % 4 == 0 && (y % 100 != 0 || y % 400 == 0);
        int[] days = {31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
        if (d < 1 || d > days[m - 1]) throw new IllegalArgumentException("bad day");
        return new int[] {y, m, d};
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            try {
                int[] d = parseDate(in.nextLine());
                System.out.println("ok " + d[0] + "/" + d[1] + "/" + d[2]);
            } catch (IllegalArgumentException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
    }
}
```

```tests
in:
2026-08-17
out:
ok 2026/8/17
---
in:
2024-02-29
2026-02-29
2026-13-01
out:
ok 2024/2/29
error: bad day
error: bad month
---
in:
17/08/2026
1900-02-29
2000-02-29
out:
error: bad format
error: bad day
ok 2000/2/29
```

<!-- explain -->
**Theory.** Throwing an unchecked exception with a precise message stops the method at the first problem; the caller catches it in one place. `matches` with a regular expression checks the shape before any parsing.

**Practice.** Validate in order: format, month, day. Leap years are divisible by 4, except centuries that are not divisible by 400.
<!-- /task -->

<!-- task -->
## Checked stock errors

Define a checked `class StockException extends Exception` with a field `item`. `take(Map<String, Integer> stock, String item, int n) throws StockException` throws it with message `only <k> left` when short, and throws `IllegalArgumentException("unknown item")` for a missing item. The first line is `item=qty` pairs, then `item n` lines. Print `took n item`, `stock error (item): message` or `other error: message`.

```java starter
import java.util.*;

public class Main {
    static class StockException extends Exception {
        final String item;
        StockException(String item, String message) {
            super(message);
            this.item = item;
        }
    }

    static void take(Map<String, Integer> stock, String item, int n) throws StockException {
        // your code here
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Map<String, Integer> stock = new HashMap<>();
        for (String pair : in.nextLine().split(" ")) {
            String[] kv = pair.split("=");
            stock.put(kv[0], Integer.parseInt(kv[1]));
        }
        while (in.hasNext()) {
            String item = in.next();
            int n = in.nextInt();
            try {
                take(stock, item, n);
                System.out.println("took " + n + " " + item);
            } catch (StockException e) {
                System.out.println("stock error (" + e.item + "): " + e.getMessage());
            } catch (IllegalArgumentException e) {
                System.out.println("other error: " + e.getMessage());
            }
        }
    }
}
```

```java solution
import java.util.*;

public class Main {
    static class StockException extends Exception {
        final String item;
        StockException(String item, String message) {
            super(message);
            this.item = item;
        }
    }

    static void take(Map<String, Integer> stock, String item, int n) throws StockException {
        Integer have = stock.get(item);
        if (have == null) throw new IllegalArgumentException("unknown item");
        if (have < n) throw new StockException(item, "only " + have + " left");
        stock.put(item, have - n);
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Map<String, Integer> stock = new HashMap<>();
        for (String pair : in.nextLine().split(" ")) {
            String[] kv = pair.split("=");
            stock.put(kv[0], Integer.parseInt(kv[1]));
        }
        while (in.hasNext()) {
            String item = in.next();
            int n = in.nextInt();
            try {
                take(stock, item, n);
                System.out.println("took " + n + " " + item);
            } catch (StockException e) {
                System.out.println("stock error (" + e.item + "): " + e.getMessage());
            } catch (IllegalArgumentException e) {
                System.out.println("other error: " + e.getMessage());
            }
        }
    }
}
```

```tests
in:
tea=5 cake=1
tea 3
tea 3
out:
took 3 tea
stock error (tea): only 2 left
---
in:
rice=2
milk 1
rice 2
out:
other error: unknown item
took 2 rice
---
in:
a=0
a 1
out:
stock error (a): only 0 left
```

<!-- explain -->
**Theory.** A checked exception is part of the method signature (`throws StockException`), so every caller must deal with it; the unchecked `IllegalArgumentException` signals misuse. A custom exception can carry data such as the item name.

**Practice.** `stock.get` returns `null` for a missing key, so test for `null` before comparing (unboxing `null` would throw). Update the map only after both checks pass.
<!-- /task -->
