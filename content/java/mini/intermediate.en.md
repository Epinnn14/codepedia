---
title: Mini project: a gradebook
---

A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Gradebook

Keep the scores of a class and answer commands, one per line (empty lines are ignored).

**Commands.**

- `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
- `remove <name>` removes a student and prints `removed <name>`.
- `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
- `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

After the last command print `students <how many>`.

**Ranking.** Highest average first; equal averages in alphabetical order of name.

**Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

**Errors** print one line, and the program carries on with the next command:

- `error: bad score <x>` when the score is not a whole number from 0 to 100,
- `error: no student <name>` when `remove` names an unknown student,
- `error: bad number <k>` when k is not a whole number of at least 1,
- `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
- `error: unknown command <word>` for anything else.

`top` and `report` print `(no students)` when the gradebook is empty.

Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.

```java starter
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static final class GradeException extends Exception {
        GradeException(String message) { super(message); }
    }

    static final class Student {
        final String name;
        final List<Integer> scores = new ArrayList<>();

        Student(String name) { this.name = name; }

        /** Ten times the average, rounded half up: 85.5 is 855. */
        int average10() {
            // your code here
            return 0;
        }

        String line() {
            // your code here
            return name;
        }
    }

    static final class Gradebook {
        final Map<String, Student> students = new HashMap<>();

        void add(String name, String text) throws GradeException {
            // your code here
        }

        void remove(String name) throws GradeException {
            // your code here
        }

        List<Student> ranking() {
            // your code here
            return new ArrayList<>();
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Gradebook book, String[] words) throws GradeException {
        // your code here
        return List.of();
    }

    public static void main(String[] args) throws IOException {
        Gradebook book = new Gradebook();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(book, line.split("\\s+"))) System.out.println(out);
            } catch (GradeException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("students " + book.students.size());
    }
}
```

```java solution
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static final class GradeException extends Exception {
        GradeException(String message) { super(message); }
    }

    static final class Student {
        final String name;
        final List<Integer> scores = new ArrayList<>();

        Student(String name) { this.name = name; }

        /** Ten times the average, rounded half up: 85.5 is 855. */
        int average10() {
            int sum = 0;
            for (int s : scores) sum += s;
            int n = scores.size();
            return (sum * 10 + n / 2) / n;
        }

        String line() {
            int a = average10();
            return name + " avg " + a / 10 + "." + a % 10 + " best " + Collections.max(scores) + " n " + scores.size();
        }
    }

    static final class Gradebook {
        final Map<String, Student> students = new HashMap<>();

        void add(String name, String text) throws GradeException {
            if (!text.matches("\\d+") || text.length() > 3 || Integer.parseInt(text) > 100) {
                throw new GradeException("bad score " + text);
            }
            students.computeIfAbsent(name, Student::new).scores.add(Integer.parseInt(text));
        }

        void remove(String name) throws GradeException {
            if (students.remove(name) == null) throw new GradeException("no student " + name);
        }

        List<Student> ranking() {
            List<Student> all = new ArrayList<>(students.values());
            all.sort(Comparator.comparingInt((Student s) -> -s.average10()).thenComparing(s -> s.name));
            return all;
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Gradebook book, String[] words) throws GradeException {
        String command = words[0];
        int args = words.length - 1;
        switch (command) {
            case "add" -> {
                if (args != 2) throw new GradeException("usage: add <name> <score>");
                book.add(words[1], words[2]);
                return List.of();
            }
            case "remove" -> {
                if (args != 1) throw new GradeException("usage: remove <name>");
                book.remove(words[1]);
                return List.of("removed " + words[1]);
            }
            case "top" -> {
                if (args != 1) throw new GradeException("usage: top <k>");
                if (!words[1].matches("\\d+") || words[1].length() > 9 || Integer.parseInt(words[1]) < 1) {
                    throw new GradeException("bad number " + words[1]);
                }
                List<Student> ranked = book.ranking();
                if (ranked.isEmpty()) return List.of("(no students)");
                List<String> names = new ArrayList<>();
                for (Student s : ranked.subList(0, Math.min(Integer.parseInt(words[1]), ranked.size()))) names.add(s.name);
                return List.of("top: " + String.join(", ", names));
            }
            case "report" -> {
                List<Student> ranked = book.ranking();
                if (ranked.isEmpty()) return List.of("(no students)");
                List<String> lines = new ArrayList<>();
                for (Student s : ranked) lines.add(s.line());
                return lines;
            }
            default -> throw new GradeException("unknown command " + command);
        }
    }

    public static void main(String[] args) throws IOException {
        Gradebook book = new Gradebook();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(book, line.split("\\s+"))) System.out.println(out);
            } catch (GradeException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("students " + book.students.size());
    }
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

**Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
<!-- /task -->
