---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. Which type holds `10_000_000_000`?
   - [ ] `int`
   - [x] `long` (written with L)
   - [ ] `short`
   > int stops at about 2.1 billion.
2. What does `Integer.parseInt("x")` do?
   - [ ] Returns 0
   - [x] Throws NumberFormatException
   - [ ] Returns null
   > Catch it to handle bad input.
3. What does `final int x = 5;` prevent?
   - [ ] Reading x
   - [x] Assigning x again
   - [ ] Printing x
   > final variables are assigned once.
<!-- /quiz -->

<!-- task -->
## Safe numbers

For each input line print `<n> doubled is <2n>` when the line is a whole number (use `Integer.parseInt` on the stripped line), otherwise `"<text>" is not a number` with the original line in quotes.

```java starter
import java.util.Scanner;

public class Main {
    static String describe(String line) {
        // your code here
        return line;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(describe(in.nextLine()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String describe(String line) {
        try {
            int n = Integer.parseInt(line.strip());
            return n + " doubled is " + (n * 2);
        } catch (NumberFormatException e) {
            return "\"" + line + "\" is not a number";
        }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(describe(in.nextLine()));
    }
}
```

```tests
in:
21
out:
21 doubled is 42
---
in:
abc
-4
out:
"abc" is not a number
-4 doubled is -8
---
in:
3.5
 7 
out:
"3.5" is not a number
7 doubled is 14
```

<!-- explain -->
**Theory.** Parsing text can fail, and Java signals that with an exception rather than a special value. `NumberFormatException` is unchecked, so catching it is your choice.

**Practice.** Strip first so ` 7 ` is accepted, and put the parse inside `try`. Escape quotes inside a Java string with `\"`.
<!-- /task -->

<!-- task -->
## Big totals

Read whole numbers (any amount, separated by spaces or newlines) that may be close to the `int` limit. Print their sum and their product modulo 1,000,000,007, one per line. Use `long` so nothing overflows.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        final long MOD = 1_000_000_007L;
        long sum = 0, product = 1;
        while (in.hasNextLong()) {
            long n = in.nextLong();
            // your code here
        }
        System.out.println(sum);
        System.out.println(product);
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        final long MOD = 1_000_000_007L;
        long sum = 0, product = 1;
        while (in.hasNextLong()) {
            long n = in.nextLong();
            sum += n;
            product = product * (n % MOD) % MOD;
        }
        System.out.println(sum);
        System.out.println(product);
    }
}
```

```tests
in:
2147483647 2147483647
out:
4294967294
850618742
---
in:
3 4 5
out:
12
60
---
in:
1000000007
2
out:
1000000009
0
```

<!-- explain -->
**Theory.** `int` overflows silently at about 2.1 billion; `long` reaches about 9.2 × 10¹⁸. Even a `long` would overflow when multiplying many large numbers, so the product is kept small with `% MOD` after every step.

**Practice.** Reduce `n` first (`n % MOD`), multiply, then reduce again. `final` marks `MOD` as a constant that cannot be reassigned by mistake.
<!-- /task -->
