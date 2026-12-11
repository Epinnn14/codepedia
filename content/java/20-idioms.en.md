---
title: Idioms and good style
level: advanced
minutes: 25
summary: Naming conventions, records for data, immutability by default, Optional instead of null, streams with care, switch and pattern matching, and the tools of a Java project.
---

## Conventions

Classes and records are `PascalCase`, methods and variables `camelCase`, constants `UPPER_SNAKE_CASE`, packages all lower case (`com.example.shop`). Braces go at the end of the line, indentation is four spaces. Formatters such as google-java-format or Spotless apply these automatically.

## Modern Java in a few rules

- Use **records** for plain data, and `final` fields elsewhere unless something must change.
- Return **empty collections** or `Optional`, never `null`, from methods that may have nothing to give.
- Prefer **interfaces** in declarations (`List`, `Map`) and the concrete class only at `new`.
- Use `var` for local variables when the type is obvious from the right-hand side.
- Use **switch expressions** and pattern matching instead of long `if`/`else` chains and casts.

```java run
import java.util.*;

public class Main {
    record User(String name, String email) {}

    private static final Map<String, User> USERS = Map.of(
        "ana", new User("Ana", "ana@example.com"),
        "budi", new User("Budi", "budi@example.com"));

    static Optional<User> findUser(String id) {
        return Optional.ofNullable(USERS.get(id));
    }

    static List<String> tagsFor(String id) {
        return id.equals("ana") ? List.of("admin") : List.of(); // empty, never null
    }

    public static void main(String[] args) {
        for (var id : List.of("ana", "zaki")) {
            String email = findUser(id).map(User::email).orElse("(unknown)");
            System.out.println(id + " " + email + " " + tagsFor(id).size());
        }
    }
}
```
```output
ana ana@example.com 1
zaki (unknown) 0
```

## Streams with care

Streams express "filter, transform, collect" clearly, but a plain loop is fine (and often clearer) when you need early exits, several results at once, or index arithmetic. Keep lambdas short and free of side effects; extract a named method when one grows.

## Fail fast with clear messages

Validate arguments at the start of public methods (`Objects.requireNonNull`, `IllegalArgumentException` with a helpful message), so a bug shows up where it starts, not three calls later.

```java run
import java.util.List;
import java.util.Objects;

public class Main {
    record Item(String name, int qty, int price) {
        Item {
            Objects.requireNonNull(name, "name");
            if (qty < 0) throw new IllegalArgumentException("qty must not be negative: " + qty);
        }
        int total() { return qty * price; }
    }

    static String summary(List<Item> items) {
        var kept = items.stream().filter(i -> i.qty() > 0).toList();
        if (kept.isEmpty()) return "nothing to show";
        int total = kept.stream().mapToInt(Item::total).sum();
        String names = String.join(", ", kept.stream().map(i -> i.name() + "×" + i.qty()).toList());
        return "%s = %,d".formatted(names, total);
    }

    public static void main(String[] args) {
        System.out.println(summary(List.of(new Item("tea", 2, 5000), new Item("cake", 0, 18000), new Item("rice", 1, 12000))));
        System.out.println(summary(List.of()));
        try {
            new Item("milk", -1, 8000);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
    }
}
```
```output
tea×2, rice×1 = 22,000
nothing to show
qty must not be negative: -1
```

## Tools

- **Build**: Gradle or Maven, with a fixed Java version (a toolchain) for everyone.
- **Static analysis**: the compiler's `-Xlint:all` warnings, plus Error Prone, SpotBugs or SonarLint.
- **Tests**: JUnit 5, AssertJ for readable assertions, Mockito for fakes.
- **Style**: google-java-format or Spotless in the build, so formatting never comes up in review.
- **Reading**: *Effective Java* by Joshua Bloch remains the standard book on writing good Java.

<!-- quiz -->
1. Which name follows Java conventions for a constant?
   - [ ] `maxUsers`
   - [x] `MAX_USERS`
   - [ ] `Max_Users`
   > Constants are static final and UPPER_SNAKE_CASE.
2. What should a method that finds nothing return?
   - [ ] `null`
   - [x] An empty collection or `Optional.empty()`
   - [ ] -1 always
   > Callers then cannot forget the null check.
3. Where should argument validation happen?
   - [x] At the start of the method (fail fast)
   - [ ] Never
   - [ ] In the caller only
   > The error then points at the real cause.
4. When is a plain loop better than a stream?
   - [ ] Never
   - [x] With early exits, several results at once or index arithmetic
   - [ ] For lists only
   > Choose whichever reads more clearly.
<!-- /quiz -->
