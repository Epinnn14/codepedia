---
title: Exam: Loops
---

<!-- quiz -->
1. Which loop runs its body at least once?
   - [ ] `while`
   - [x] `do-while`
   - [ ] `for`
   > The check comes after the body.
2. What happens when you remove from a list inside an enhanced for?
   - [ ] It works
   - [x] ConcurrentModificationException
   - [ ] The loop restarts
   > Use removeIf or an Iterator.
3. What does `continue` do?
   - [ ] Leaves the loop
   - [x] Skips to the next round
   - [ ] Pauses
   > `break` leaves the loop.
<!-- /quiz -->

<!-- task -->
## FizzBuzz range

The input holds `from to`. For each number from `from` up to `to` (inclusive), print `FizzBuzz` if divisible by 15, `Fizz` by 3, `Buzz` by 5, otherwise the number. Print nothing if `from > to`.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int from = in.nextInt(), to = in.nextInt();
        // your code here
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int from = in.nextInt(), to = in.nextInt();
        for (int n = from; n <= to; n++) {
            String out = n % 15 == 0 ? "FizzBuzz" : n % 3 == 0 ? "Fizz" : n % 5 == 0 ? "Buzz" : String.valueOf(n);
            System.out.println(out);
        }
    }
}
```

```tests
in:
9 15
out:
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1 2
out:
1
2
---
in:
5 3
out:

```

<!-- explain -->
**Theory.** A `for` whose condition is false at the start never runs, which handles `from > to` without an extra check. Chained ternaries read top to bottom like an `if`/`else if` chain.

**Practice.** Test 15 before 3 and 5, because multiples of 15 are multiples of both.
<!-- /task -->

<!-- task -->
## First repeated word

Read words (case-insensitive) across all lines. Print the first word that appears a second time, in lower case, with the 1-based position of that second appearance: `<word> at <pos>`. If no word repeats, print `no repeats`.

```java starter
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Set<String> seen = new HashSet<>();
        String answer = "no repeats";
        // your code here
        System.out.println(answer);
    }
}
```

```java solution
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Set<String> seen = new HashSet<>();
        String answer = "no repeats";
        int pos = 0;
        while (in.hasNext()) {
            String w = in.next().toLowerCase();
            pos++;
            if (!seen.add(w)) {
                answer = w + " at " + pos;
                break;
            }
        }
        System.out.println(answer);
    }
}
```

```tests
in:
the cat saw The dog
out:
the at 4
---
in:
one two
three two one
out:
two at 4
---
in:
all different words
out:
no repeats
```

<!-- explain -->
**Theory.** `Set.add` returns `false` when the value is already there, so one call both checks and records a word. `Scanner.next()` reads words across line breaks.

**Practice.** Count positions as you read, lower-case before comparing, and `break` at the first repeat so the rest of the input is never read.
<!-- /task -->
