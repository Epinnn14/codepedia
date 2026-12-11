---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. What must the public class in `Main.java` be called?
   - [ ] Anything
   - [x] `Main`
   - [ ] `main`
   > The file name matches the public class.
2. What is the difference between `print` and `println`?
   - [ ] None
   - [x] `println` ends the line
   - [ ] `print` adds a space
   > Use `print` to keep writing on the same line.
3. What does `"2 + 3 = " + 2 + 3` produce?
   - [ ] `2 + 3 = 5`
   - [x] `2 + 3 = 23`
   - [ ] A compile error
   > Wrap the sum in parentheses.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line and print exactly three lines: `Hello, <name>!`, `Welcome to Java.` and `<name> has <n> letters.` where `n` is the length of the name.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        String name = in.nextLine();
        // your code here
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        String name = in.nextLine();
        System.out.println("Hello, " + name + "!");
        System.out.println("Welcome to Java.");
        System.out.println(name + " has " + name.length() + " letters.");
    }
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Java.
Sari has 4 letters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Java.
Budi Santoso has 12 letters.
---
in:
X
out:
Hello, X!
Welcome to Java.
X has 1 letters.
```

<!-- explain -->
**Theory.** `Scanner.nextLine()` reads the whole first line, spaces included. `length()` is a method on `String` (with parentheses), unlike an array's `length` field.

**Practice.** Each `println` prints one line. `+` joins the name and the number into one string; the output is compared line by line, so spelling and punctuation must match.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.

```java starter
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        String name = new Scanner(System.in).nextLine();
        // your code here
        System.out.println(name);
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        String name = new Scanner(System.in).nextLine();
        String border = "+" + "-".repeat(name.length() + 2) + "+";
        System.out.println(border);
        System.out.println("| " + name + " |");
        System.out.println(border);
    }
}
```

```tests
in:
Sari
out:
+------+
| Sari |
+------+
---
in:
Go
out:
+----+
| Go |
+----+
---
in:
Java 21
out:
+---------+
| Java 21 |
+---------+
```

<!-- explain -->
**Theory.** `String.repeat(n)` builds a string of `n` copies; strings are joined with `+`. Storing the border in a variable avoids writing the same expression twice.

**Practice.** The border is two characters longer than the name because of the spaces inside the box. Count the dashes in the expected output to check your formula.
<!-- /task -->
