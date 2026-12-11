---
title: Exam: Functions
---

<!-- quiz -->
1. How does Java offer a shorter call without default parameters?
   - [x] Overloading
   - [ ] Optional parameters with `?`
   - [ ] Macros
   > A shorter overload calls the full one.
2. What does `int... nums` receive?
   - [ ] One int
   - [x] Any number of ints as an array
   - [ ] A list
   > It is a varargs parameter.
3. A method does `n = n * 2` on its int parameter. What does the caller see?
   - [ ] The doubled value
   - [x] No change
   - [ ] A compile error
   > Primitives are passed as copies.
<!-- /quiz -->

<!-- task -->
## Stats with varargs

Write `static double[] stats(double... nums)` returning `{min, max, mean}`, or an empty array for no numbers. Each input line holds numbers; print the three values with 2 decimals separated by spaces, or `empty` for a blank line.

```java starter
import java.util.Scanner;

public class Main {
    static double[] stats(double... nums) {
        // your code here
        return new double[0];
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().strip();
            String[] parts = line.isEmpty() ? new String[0] : line.split("\\s+");
            double[] nums = new double[parts.length];
            for (int i = 0; i < parts.length; i++) nums[i] = Double.parseDouble(parts[i]);
            double[] s = stats(nums);
            System.out.println(s.length == 0 ? "empty" : String.format("%.2f %.2f %.2f", s[0], s[1], s[2]));
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static double[] stats(double... nums) {
        if (nums.length == 0) return new double[0];
        double min = nums[0], max = nums[0], sum = 0;
        for (double n : nums) {
            min = Math.min(min, n);
            max = Math.max(max, n);
            sum += n;
        }
        return new double[] {min, max, sum / nums.length};
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().strip();
            String[] parts = line.isEmpty() ? new String[0] : line.split("\\s+");
            double[] nums = new double[parts.length];
            for (int i = 0; i < parts.length; i++) nums[i] = Double.parseDouble(parts[i]);
            double[] s = stats(nums);
            System.out.println(s.length == 0 ? "empty" : String.format("%.2f %.2f %.2f", s[0], s[1], s[2]));
        }
    }
}
```

```tests
in:
3 9 6
out:
3.00 9.00 6.00
---
in:
2.5

-1 1
out:
2.50 2.50 2.50
empty
-1.00 1.00 0.00
---
in:
10 20 30 40
out:
10.00 40.00 25.00
```

<!-- explain -->
**Theory.** A varargs parameter is an array inside the method, so an existing `double[]` can be passed directly. Returning an empty array (never `null`) lets the caller test `length`.

**Practice.** Seed `min` and `max` with the first element, then loop once to update them and the sum. Check for no numbers before touching `nums[0]`.
<!-- /task -->

<!-- task -->
## Recursive digits

Write recursive methods `digitSum(long n)` (sum of decimal digits) and `digitalRoot(long n)` (repeat the digit sum until one digit remains). For each non-negative number in the input print `n: sum root`.

```java starter
import java.util.Scanner;

public class Main {
    static long digitSum(long n) {
        // your code here
        return n;
    }

    static long digitalRoot(long n) {
        return n;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLong()) {
            long n = in.nextLong();
            System.out.println(n + ": " + digitSum(n) + " " + digitalRoot(n));
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static long digitSum(long n) {
        return n < 10 ? n : n % 10 + digitSum(n / 10);
    }

    static long digitalRoot(long n) {
        return n < 10 ? n : digitalRoot(digitSum(n));
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLong()) {
            long n = in.nextLong();
            System.out.println(n + ": " + digitSum(n) + " " + digitalRoot(n));
        }
    }
}
```

```tests
in:
98765
out:
98765: 35 8
---
in:
0
7
out:
0: 0 0
7: 7 7
---
in:
9999999999
out:
9999999999: 90 9
```

<!-- explain -->
**Theory.** Each recursive call works on a smaller problem (`n / 10`), and the base case (`n < 10`) stops it. `digitalRoot` calls `digitSum`, then itself, until a single digit remains.

**Practice.** `n % 10` is the last digit and `n / 10` drops it. Use `long` so ten-digit inputs fit.
<!-- /task -->
