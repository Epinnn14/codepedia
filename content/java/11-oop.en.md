---
title: Classes, structs and objects
level: intermediate
minutes: 30
summary: Classes with fields, constructors and methods, encapsulation with private, this, static members, inheritance with extends and super, overriding toString and equals, and records.
---

## Classes and objects

A **class** describes a kind of object: its **fields** (data) and **methods** (behaviour). `new` creates an **object** (an instance) and runs a **constructor**, which sets up the fields. Inside the class, `this` refers to the current object.

<!-- diagram: class-instances -->

```java run
public class Main {
    static class Account {
        private final String owner;
        private long balance;

        Account(String owner, long balance) {
            if (balance < 0) throw new IllegalArgumentException("balance cannot be negative");
            this.owner = owner;
            this.balance = balance;
        }

        void deposit(long amount) {
            if (amount <= 0) throw new IllegalArgumentException("amount must be positive");
            balance += amount;
        }

        long getBalance() { return balance; }
        String getOwner() { return owner; }
    }

    public static void main(String[] args) {
        Account a = new Account("Nina", 50_000);
        Account b = new Account("Budi", 0);
        a.deposit(25_000);
        System.out.println(a.getOwner() + " " + a.getBalance() + ", " + b.getOwner() + " " + b.getBalance());
    }
}
```
```output
Nina 75000, Budi 0
```

- **Encapsulation**: fields are `private`, so other code must go through methods that enforce the rules (no negative balance).
- `final` fields must be set in the constructor and never change afterwards.
- `static class Account` nests the class inside `Main` to keep the example in one file; in a project each public class gets its own file.

## static members

A `static` field or method belongs to the class itself, shared by all objects: counters, constants, factory methods such as `Temperature.fromFahrenheit`.

```java run
public class Main {
    static class Temperature {
        static int created = 0;
        private final double celsius;

        private Temperature(double celsius) {
            this.celsius = celsius;
            created++;
        }

        static Temperature fromCelsius(double c) { return new Temperature(c); }
        static Temperature fromFahrenheit(double f) { return new Temperature((f - 32) * 5 / 9); }

        @Override
        public String toString() { return String.format("%.1f°C", celsius); }
    }

    public static void main(String[] args) {
        Temperature a = Temperature.fromCelsius(30);
        Temperature b = Temperature.fromFahrenheit(98.6);
        System.out.println(a + " " + b + " created " + Temperature.created);
    }
}
```
```output
30.0°C 37.0°C created 2
```

`toString()` decides how an object prints; `@Override` asks the compiler to confirm that a method really replaces an inherited one, catching typos such as `tostring`.

## Inheritance

`class Dog extends Animal` inherits Animal's fields and methods. `super(…)` calls the parent's constructor and `super.method()` the parent's version of a method. A variable of type `Animal` can hold any subclass, and calls go to the subclass's override (**polymorphism**). Java allows only one parent class; prefer composition when "is a" does not really hold.

```java run
import java.util.List;

public class Main {
    static abstract class Shape {
        private final String name;
        Shape(String name) { this.name = name; }
        abstract double area();
        String describe() { return String.format("%s with area %.2f", name, area()); }
    }

    static class Circle extends Shape {
        private final double r;
        Circle(double r) { super("circle"); this.r = r; }
        @Override double area() { return Math.PI * r * r; }
    }

    static class Square extends Shape {
        private final double side;
        Square(double side) { super("square"); this.side = side; }
        @Override double area() { return side * side; }
        @Override String describe() { return super.describe() + " (side " + side + ")"; }
    }

    public static void main(String[] args) {
        List<Shape> shapes = List.of(new Circle(1), new Square(3));
        for (Shape s : shapes) System.out.println(s.describe());
    }
}
```
```output
circle with area 3.14
square with area 9.00 (side 3.0)
```

An `abstract` class cannot be created with `new` and may declare `abstract` methods that every subclass must implement.

## equals, hashCode and records

By default `equals` compares identity. Classes whose objects are values (a point, a money amount) should override `equals` and `hashCode` together. A **record** does all of this for you and is the modern choice for plain data.

```java run
import java.util.Objects;

public class Main {
    static final class Money {
        private final long amount;
        private final String currency;

        Money(long amount, String currency) {
            this.amount = amount;
            this.currency = currency;
        }

        @Override
        public boolean equals(Object o) {
            return o instanceof Money m && m.amount == amount && m.currency.equals(currency);
        }

        @Override
        public int hashCode() { return Objects.hash(amount, currency); }

        @Override
        public String toString() { return currency + " " + amount; }
    }

    record Point(int x, int y) {
        Point {
            if (x < 0 || y < 0) throw new IllegalArgumentException("negative coordinate");
        }
        double distance() { return Math.sqrt(x * x + y * y); }
    }

    public static void main(String[] args) {
        System.out.println(new Money(500, "IDR").equals(new Money(500, "IDR")) + " " + new Money(500, "IDR"));
        Point p = new Point(3, 4);
        System.out.println(p + " " + p.distance() + " " + p.equals(new Point(3, 4)));
    }
}
```
```output
true IDR 500
Point[x=3, y=4] 5.0 true
```

The record's **compact constructor** (`Point { … }`) validates the values before the fields are set. Records can also have methods, like `distance()`.

<!-- quiz -->
1. Why make fields `private`?
   - [ ] Speed
   - [x] So only the class’s methods can change them and enforce its rules
   - [ ] It is required
   > This is encapsulation.
2. What does `@Override` do?
   - [ ] Makes a method faster
   - [x] Asks the compiler to check that the method replaces an inherited one
   - [ ] Hides the parent method at run time
   > Typos in overrides become compile errors.
3. How many classes can a Java class extend?
   - [x] One
   - [ ] Any number
   - [ ] Two
   > Interfaces allow implementing several types.
4. What must accompany an `equals` override?
   - [ ] `toString`
   - [x] `hashCode`
   - [ ] `clone`
   > Equal objects must have equal hash codes.
<!-- /quiz -->
