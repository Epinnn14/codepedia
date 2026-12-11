---
title: Testing and debugging
level: advanced
minutes: 25
summary: Unit tests with JUnit 5, assertions and parameterized tests, test structure, designing code for testing, assert statements, and debugging with stack traces and breakpoints.
---

## JUnit

**JUnit 5** is the standard test framework. Tests are methods annotated `@Test` in classes under `src/test/java`; assertions such as `assertEquals(expected, actual)` and `assertThrows` check results. `./gradlew test` or `mvn test` runs them all and reports failures with the expected and actual values.

```java
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;

class SlugTest {
    @Test
    void joinsWordsWithDashes() {
        assertEquals("hello-world", Slug.make("Hello World"));
    }

    @ParameterizedTest
    @CsvSource({
        "'Java 21: what''s new?', java-21-what-s-new",
        "'  a  b  ', a-b",
        "'!!!', ''",
    })
    void cleansText(String input, String expected) {
        assertEquals(expected, Slug.make(input));
    }

    @Test
    void rejectsNull() {
        assertThrows(NullPointerException.class, () -> Slug.make(null));
    }
}
```

A **parameterized test** runs one method for every row of data, the Java form of a table of cases. Tests are named for the behaviour they check, so a failure report reads like a broken requirement.

JUnit cannot run on this page, so here is the same idea as a plain program: a tiny checker that runs named cases and reports every failure.

```java run
public class Main {
    static String slug(String title) {
        return title.toLowerCase().replaceAll("[^a-z0-9]+", "-");
    }

    static int failures = 0;

    static void check(String name, String expected, String actual) {
        if (!expected.equals(actual)) {
            failures++;
            System.out.printf("FAIL %s: expected \"%s\" but was \"%s\"%n", name, expected, actual);
        }
    }

    public static void main(String[] args) {
        check("simple", "hello-world", slug("Hello World"));
        check("punctuation", "java-21-what-s-new", slug("Java 21: what's new?"));
        check("only symbols", "", slug("!!!"));
        System.out.println(failures == 0 ? "all tests pass" : failures + " failed");
    }
}
```
```output
FAIL punctuation: expected "java-21-what-s-new" but was "java-21-what-s-new-"
FAIL only symbols: expected "" but was "-"
2 failed
```

Two cases fail: this version leaves dashes at the ends. Adding `.replaceAll("^-+|-+$", "")` fixes both, and the tests prove it.

## Design for testing

Code is easy to test when its inputs are explicit. Pass in what varies (a `Clock` or `LocalTime` instead of calling `LocalTime.now()`, a `Reader` instead of a file name, an interface instead of a concrete database) and tests can supply fixed values or simple fakes. Libraries such as **Mockito** create fakes for interfaces when writing them by hand gets long.

```java run
import java.time.LocalTime;

public class Main {
    static String greeting(LocalTime now) {
        int h = now.getHour();
        if (h >= 5 && h < 12) return "Good morning";
        if (h >= 12 && h < 18) return "Good afternoon";
        return "Good evening";
    }

    public static void main(String[] args) {
        for (String t : new String[] {"07:30", "12:00", "23:15"}) {
            System.out.println(t + " " + greeting(LocalTime.parse(t)));
        }
    }
}
```
```output
07:30 Good morning
12:00 Good afternoon
23:15 Good evening
```

## assert and debugging

The `assert condition : message;` statement checks an assumption, but only when the JVM runs with `-ea`; it is for catching programming mistakes during development, not for validating input. For debugging:

- read the **stack trace** from the top: the first `at` line in your own code is usually where to look;
- use your IDE's **debugger**: breakpoints, stepping, watching variables;
- log with `System.err.println` or a logging library (`java.util.logging`, SLF4J) rather than leaving `println` calls around.

<!-- quiz -->
1. Which annotation marks a JUnit 5 test method?
   - [ ] `@Check`
   - [x] `@Test`
   - [ ] `@Run`
   > `@ParameterizedTest` runs one test per data row.
2. What does `assertThrows(X.class, () -> code)` check?
   - [x] That the code throws an X
   - [ ] That it does not throw
   - [ ] That X is a class
   > Tests of failure are as important as tests of success.
3. When are `assert` statements checked?
   - [ ] Always
   - [x] Only when the JVM runs with -ea
   - [ ] Only in tests
   > Do not use them to validate input.
4. Why pass a `LocalTime` into `greeting` instead of calling `now()` inside?
   - [ ] It is faster
   - [x] Tests can use fixed times
   - [ ] now() is deprecated
   > Explicit inputs make code testable.
<!-- /quiz -->
