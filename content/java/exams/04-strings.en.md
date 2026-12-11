---
title: Exam: Strings and text
---

<!-- quiz -->
1. What does `"  a b  ".strip().split(" ")` return?
   - [x] `[a, b]`
   - [ ] `["", "", a, b]`
   - [ ] `[a b]`
   > strip removes the outer spaces first.
2. Why use StringBuilder in a loop?
   - [x] It avoids creating a new string every time
   - [ ] Strings cannot be joined
   - [ ] It sorts
   > Strings are immutable.
3. What does `"%-5s|".formatted("ab")` give?
   - [x] `ab   |`
   - [ ] `   ab|`
   - [ ] `ab|`
   > A minus sign left-aligns.
<!-- /quiz -->

<!-- task -->
## Title case

For each line print it in title case: words are separated by runs of spaces; each word gets an upper-case first letter and lower-case rest; words are joined by single spaces.

```java starter
import java.util.Scanner;

public class Main {
    static String titleCase(String line) {
        // your code here
        return line;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(titleCase(in.nextLine()));
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static String titleCase(String line) {
        StringBuilder sb = new StringBuilder();
        for (String w : line.strip().split("\\s+")) {
            if (w.isEmpty()) continue;
            if (sb.length() > 0) sb.append(' ');
            sb.append(Character.toUpperCase(w.charAt(0))).append(w.substring(1).toLowerCase());
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(titleCase(in.nextLine()));
    }
}
```

```tests
in:
nasi goreng spesial
out:
Nasi Goreng Spesial
---
in:
  hELLO   wORLD  
out:
Hello World
---
in:
a
JAVA is FUN
out:
A
Java Is Fun
```

<!-- explain -->
**Theory.** Strings are immutable, so each step (`strip`, `split`, `substring`, `toLowerCase`) returns a new string; `StringBuilder` collects the result efficiently.

**Practice.** Split on `\\s+` to treat runs of spaces as one separator, add a space only between words, and build each word from its upper-cased first character plus the lower-cased rest.
<!-- /task -->

<!-- task -->
## Palindromes

For each line, ignore everything that is not a letter or digit and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`. A line with no letters or digits counts as `yes`.

```java starter
import java.util.Scanner;

public class Main {
    static boolean isPalindrome(String s) {
        // your code here
        return false;
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(isPalindrome(in.nextLine()) ? "yes" : "no");
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static boolean isPalindrome(String s) {
        StringBuilder kept = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c)) kept.append(Character.toLowerCase(c));
        }
        String forward = kept.toString();
        return forward.equals(kept.reverse().toString());
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) System.out.println(isPalindrome(in.nextLine()) ? "yes" : "no");
    }
}
```

```tests
in:
Kasur ini rusak
out:
yes
---
in:
A man, a plan, a canal: Panama!
hello
out:
yes
no
---
in:
?!
Racecar 2
out:
yes
no
```

<!-- explain -->
**Theory.** `Character.isLetterOrDigit` and `toLowerCase` work per character; `StringBuilder.reverse()` reverses in place, so take the forward string before reversing.

**Practice.** Normalise first (keep letters and digits, lower case), then compare the text with its reverse using `equals`, never `==`.
<!-- /task -->
