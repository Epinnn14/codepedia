---
title: Exam: Input and output
---

<!-- quiz -->
1. What does `readLine()` return when the input has ended?
   - [ ] `""`
   - [x] `null`
   - [ ] `"EOF"`
   > Loop until it returns null.
2. Which Scanner call checks whether another int is available?
   - [x] `hasNextInt()`
   - [ ] `nextInt() != null`
   - [ ] `isInt()`
   > It also returns false when the next token is not a number.
3. Which format prints 4500.5 as `4,500.50`?
   - [x] `%,.2f`
   - [ ] `%.2d`
   - [ ] `%,s`
   > Comma groups thousands, .2 sets decimals.
<!-- /quiz -->

<!-- task -->
## Receipt

Each line is `item price qty`. Print one line per item: name left-aligned in 10, `qty x price` left-aligned in 10, line total right-aligned in 10. Then 30 `-` and `TOTAL` left-aligned in 20 followed by the grand total right-aligned in 10.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int total = 0;
        while (in.hasNext()) {
            String name = in.next();
            int price = in.nextInt(), qty = in.nextInt();
            // your code here
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int total = 0;
        while (in.hasNext()) {
            String name = in.next();
            int price = in.nextInt(), qty = in.nextInt();
            int sum = price * qty;
            total += sum;
            System.out.printf("%-10s%-10s%10d\n", name, qty + " x " + price, sum);
        }
        System.out.println("-".repeat(30));
        System.out.printf("%-20s%10d\n", "TOTAL", total);
    }
}
```

```tests
in:
tea 5000 2
cake 18000 1
out:
tea       2 x 5000       10000
cake      1 x 18000      18000
------------------------------
TOTAL                    28000
---
in:
rice 12000 3
out:
rice      3 x 12000      36000
------------------------------
TOTAL                    36000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1 x 1              1
b         2 x 2              4
c         3 x 3              9
------------------------------
TOTAL                       14
```

<!-- explain -->
**Theory.** `printf` widths make columns: `%-10s` pads on the right, `%10d` on the left. The middle column is one string, so it is built first and then padded.

**Practice.** `Scanner` reads a word and two numbers per item regardless of line breaks. Keep the running total outside the loop and print the footer after it.
<!-- /task -->

<!-- task -->
## Statistics

Read whole numbers separated by spaces or newlines. Print `count <n>`, `min <a>`, `max <b>` and `mean <m>` (2 decimals). With no numbers print only `no data`.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int count = 0;
        // your code here
        System.out.println(count == 0 ? "no data" : "count " + count);
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int count = 0;
        long sum = 0;
        int min = Integer.MAX_VALUE, max = Integer.MIN_VALUE;
        while (in.hasNextInt()) {
            int n = in.nextInt();
            count++;
            sum += n;
            min = Math.min(min, n);
            max = Math.max(max, n);
        }
        if (count == 0) {
            System.out.println("no data");
            return;
        }
        System.out.println("count " + count);
        System.out.println("min " + min);
        System.out.println("max " + max);
        System.out.printf("mean %.2f\n", (double) sum / count);
    }
}
```

```tests
in:
4 8 15
16 23 42
out:
count 6
min 4
max 42
mean 18.00
---
in:
7
out:
count 1
min 7
max 7
mean 7.00
---
in:
out:
no data
```

<!-- explain -->
**Theory.** Starting `min` at `Integer.MAX_VALUE` and `max` at `Integer.MIN_VALUE` means the first number always replaces them. Casting the sum to `double` before dividing keeps the fraction.

**Practice.** Track count, sum, min and max in one pass; return early when nothing was read so no meaningless min or max is printed.
<!-- /task -->
