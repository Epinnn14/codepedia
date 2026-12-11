---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What does `"a" == new String("a")` give?
   - [ ] `true`
   - [x] `false`
   - [ ] A compile error
   > Different objects; use equals for content.
2. What is `-7 % 3` in Java?
   - [ ] `2`
   - [x] `-1`
   - [ ] `1`
   > The sign follows the left side; Math.floorMod gives 2.
3. What does `x > 0 ? "pos" : "non-pos"` evaluate to when x is 0?
   - [ ] `"pos"`
   - [x] `"non-pos"`
   - [ ] An error
   > The ternary picks the second value when the condition is false.
<!-- /quiz -->

<!-- task -->
## Change in coins

Read an amount of rupiah. Using as many 1000 coins as possible, then 500, then 100, print one line per coin type used as `<coin> x <count>`, largest first, then `rest <r>` (always printed).

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int amount = new Scanner(System.in).nextInt();
        int[] coins = {1000, 500, 100};
        // your code here
        System.out.println("rest " + amount);
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        int amount = new Scanner(System.in).nextInt();
        int[] coins = {1000, 500, 100};
        for (int coin : coins) {
            int count = amount / coin;
            if (count > 0) System.out.println(coin + " x " + count);
            amount %= coin;
        }
        System.out.println("rest " + amount);
    }
}
```

```tests
in:
2750
out:
1000 x 2
500 x 1
100 x 2
rest 50
---
in:
99
out:
rest 99
---
in:
600
out:
500 x 1
100 x 1
rest 0
```

<!-- explain -->
**Theory.** With two `int`s, `/` is whole-number division and `%` the remainder, exactly what a change machine computes. `%=` updates the amount in place.

**Practice.** Go from the largest coin down and skip coins with a count of 0. The remainder is printed last, after the loop.
<!-- /task -->

<!-- task -->
## Compare strings

Each line holds two words. Print `same` if they are equal, `same ignoring case` if they differ only in case, otherwise `<first> before <second>` or `<second> before <first>` by dictionary order (`compareTo`).

```java starter
import java.util.Scanner;

public class Main {
    static String compare(String a, String b) {
        // your code here
        return "same";
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(compare(in.next(), in.next()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String compare(String a, String b) {
        if (a.equals(b)) return "same";
        if (a.equalsIgnoreCase(b)) return "same ignoring case";
        return a.compareTo(b) < 0 ? a + " before " + b : b + " before " + a;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNext()) System.out.println(compare(in.next(), in.next()));
    }
}
```

```tests
in:
java java
out:
same
---
in:
Java JAVA
apple banana
out:
same ignoring case
apple before banana
---
in:
pear apple
Zebra apple
out:
apple before pear
Zebra before apple
```

<!-- explain -->
**Theory.** `equals` compares content, `==` only identity, so `equals` is the right test. `compareTo` returns negative, zero or positive, and upper-case letters sort before lower case.

**Practice.** Check the most specific case first (exactly equal), then case-insensitive equality, then order with the ternary operator.
<!-- /task -->
