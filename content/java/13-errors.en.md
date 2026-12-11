---
title: Errors and exceptions
level: intermediate
minutes: 25
summary: try, catch and finally, checked and unchecked exceptions, throws, custom exception classes, causes, try-with-resources, and when to use Optional instead.
---

## try, catch, finally

When something goes wrong, Java **throws** an exception object. It travels up the call stack until a `catch` block for its type handles it; if nothing does, the program stops with a stack trace. `finally` runs whether or not an exception happened. One `catch` can list several types with `|`.

<!-- diagram: exception-flow -->

```java run
public class Main {
    static int parseAge(String text) {
        int age = Integer.parseInt(text.strip());
        if (age < 0 || age > 150) throw new IllegalArgumentException("age out of range: " + age);
        return age;
    }

    public static void main(String[] args) {
        for (String text : new String[] {"42", "abc", "200"}) {
            try {
                System.out.println("age " + parseAge(text));
            } catch (NumberFormatException e) {
                System.out.println("not a number: " + text);
            } catch (IllegalArgumentException e) {
                System.out.println("error: " + e.getMessage());
            } finally {
                System.out.println("checked " + text);
            }
        }
    }
}
```
```output
age 42
checked 42
not a number: abc
checked abc
error: age out of range: 200
checked 200
```

The order of `catch` blocks matters: `NumberFormatException` is a subclass of `IllegalArgumentException`, so it must come first, or the compiler reports it as unreachable.

## Checked and unchecked

Java has two families:

- **Checked** exceptions (subclasses of `Exception`, such as `IOException`) describe problems outside your control. A method that can throw one must declare it with `throws`, and callers must catch it or declare it too.
- **Unchecked** exceptions (subclasses of `RuntimeException`, such as `NullPointerException`, `IllegalArgumentException`) usually mean a programming mistake; declaring them is optional.

```java run
public class Main {
    static class InsufficientFundsException extends Exception {
        private final long missing;

        InsufficientFundsException(long missing) {
            super("missing " + missing);
            this.missing = missing;
        }

        long getMissing() { return missing; }
    }

    static long withdraw(long balance, long amount) throws InsufficientFundsException {
        if (amount > balance) throw new InsufficientFundsException(amount - balance);
        return balance - amount;
    }

    public static void main(String[] args) {
        try {
            System.out.println(withdraw(100, 30));
            System.out.println(withdraw(100, 250));
        } catch (InsufficientFundsException e) {
            System.out.println("refused, " + e.getMessage() + " (" + e.getMissing() + ")");
        }
    }
}
```
```output
70
refused, missing 150 (150)
```

Remove the `try` and the compiler refuses: `unreported exception InsufficientFundsException; must be caught or declared to be thrown`. Checked exceptions make failure part of a method's signature.

## Causes

When you catch a low-level exception and throw your own, pass the original as the **cause** so the details are not lost: `new ConfigException("bad config", e)`. `getCause()` retrieves it.

```java run
public class Main {
    static class ConfigException extends RuntimeException {
        ConfigException(String message, Throwable cause) { super(message, cause); }
    }

    static int port(String text) {
        try {
            return Integer.parseInt(text);
        } catch (NumberFormatException e) {
            throw new ConfigException("port must be a number, got '" + text + "'", e);
        }
    }

    public static void main(String[] args) {
        try {
            port("http");
        } catch (ConfigException e) {
            System.out.println(e.getMessage());
            System.out.println("caused by a NumberFormatException: " + (e.getCause() instanceof NumberFormatException));
        }
    }
}
```
```output
port must be a number, got 'http'
caused by a NumberFormatException: true
```

## try-with-resources

Objects that hold resources (files, network connections, scanners) implement `AutoCloseable`. Declared in `try (…)`, they are closed automatically at the end, even when an exception is thrown, in reverse order of creation.

```java run
public class Main {
    static class Resource implements AutoCloseable {
        private final String name;
        Resource(String name) { this.name = name; System.out.println("open " + name); }
        void use(boolean fail) {
            if (fail) throw new IllegalStateException(name + " failed");
            System.out.println("using " + name);
        }
        @Override public void close() { System.out.println("close " + name); }
    }

    public static void main(String[] args) {
        try (Resource a = new Resource("db"); Resource b = new Resource("file")) {
            a.use(false);
            b.use(true);
        } catch (IllegalStateException e) {
            System.out.println("handled: " + e.getMessage());
        }
    }
}
```
```output
open db
open file
using db
close file
close db
handled: file failed
```

## Exceptions or Optional?

Throw exceptions for real problems. When "not found" is an ordinary answer (looking up a user who may not exist), return `Optional<T>` instead, so the caller sees the possibility in the type and handles it with `orElse`, `map` or `ifPresent`.

<!-- quiz -->
1. Which exceptions must be declared with `throws` or caught?
   - [ ] Unchecked (RuntimeException)
   - [x] Checked (Exception but not RuntimeException)
   - [ ] All
   > IOException is the classic checked exception.
2. When does `finally` run?
   - [ ] Only after an exception
   - [x] Always
   - [ ] Only without exceptions
   > Use it for clean-up, or better, try-with-resources.
3. Why pass `e` as the cause when wrapping an exception?
   - [x] To keep the original details
   - [ ] It is required
   - [ ] For speed
   > Stack traces then show "Caused by".
4. What does try-with-resources guarantee?
   - [ ] No exceptions
   - [x] The resources are closed, even on exceptions
   - [ ] Faster code
   > They are closed in reverse order.
<!-- /quiz -->
