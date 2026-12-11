---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What Java is and where it runs, the shape of a Java program, System.out.println, comments, and reading compile errors and exceptions.
---

## What Java is

Java is a statically typed, object-oriented language that compiles to **bytecode** for the Java Virtual Machine (JVM). The same compiled program runs on any machine with a JVM, which is why Java runs bank systems, Android apps (through Kotlin's and Java's shared platform), big-data tools and countless web back ends. It has garbage collection, a huge standard library and a very mature ecosystem.

On this page your code is compiled with `javac` and then turned into WebAssembly by **TeaVM**, so it runs in your browser without a JVM. Almost all of the language works; a few library parts do not (threads, files), and the lessons say so where it matters.

<!-- diagram: how-code-runs -->

## Your first program

All Java code lives inside a **class**. A program starts in the method `public static void main(String[] args)`. `System.out.println` prints a value and ends the line; `System.out.print` does not end it. Statements end with a semicolon.

```java run
public class Main {
    public static void main(String[] args) {
        System.out.println("hello what can we build now?");
        System.out.print("no newline, ");
        System.out.println("then one");
        System.out.println("2 + 3 = " + (2 + 3));
    }
}
```
```output
hello what can we build now?
no newline, then one
2 + 3 = 5
```

- `public class Main` must match the file name `Main.java`.
- `public` means visible everywhere, `static` means the method belongs to the class rather than an object, `void` means it returns nothing.
- `+` joins text; the parentheses around `2 + 3` make the addition happen before joining, otherwise you would get `23`.

## Comments

`//` comments run to the end of the line, `/* … */` can span lines, and `/** … */` above a class or method is **Javadoc**, from which documentation pages are generated.

## Compile errors

`javac` checks the whole program before anything runs. A mistake such as assigning text to an `int` is reported with the file, the line and a description, and nothing runs.

```java run
public class Main {
    /** Prints a greeting. */
    public static void main(String[] args) {
        System.out.println("start");
        int year = "2026"; // text is not a number
        System.out.println(year);
    }
}
```
```output
Main.java:5: error: incompatible types: java.lang.String cannot be converted to int
```

## Exceptions at run time

Some problems only appear while the program runs, such as calling a method on `null`. Java then throws an **exception**: the program stops and prints its type and the line (`Main.java:5`). Output printed before it stays.

```java run
public class Main {
    public static void main(String[] args) {
        System.out.println("start");
        String name = null;
        System.out.println(name.length());
    }
}
```
```output
start
Exception in thread "main" java.lang.NullPointerException
	at Main.main(Main.java:5)
```

## Running Java on your computer

Install a JDK (for example Eclipse Temurin 21 or 25). A single file runs directly with `java Main.java`. For bigger programs, `javac Main.java` compiles to `Main.class` and `java Main` runs it; real projects use a build tool such as **Gradle** or **Maven** and an editor such as IntelliJ IDEA or VS Code with the Java extensions.

<!-- quiz -->
1. Where does a Java program start?
   - [ ] At the first line of the file
   - [x] In `public static void main(String[] args)`
   - [ ] In the constructor
   > The JVM calls `main` of the class you run.
2. What does `System.out.println("1" + 2 + 3)` print?
   - [ ] `6`
   - [x] `123`
   - [ ] `15`
   > Once a string is involved, `+` joins from left to right.
3. What is a `/** … */` comment for?
   - [ ] Disabling code
   - [x] Javadoc documentation
   - [ ] Compiler settings
   > Tools turn it into HTML documentation.
4. When does a compile error appear?
   - [x] Before anything runs
   - [ ] Only when that line runs
   - [ ] Never in Java
   > javac checks the whole program first.
<!-- /quiz -->
