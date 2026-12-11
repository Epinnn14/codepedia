---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. What does `private` on a field achieve?
   - [ ] Faster access
   - [x] Only the class itself can touch it
   - [ ] It becomes constant
   > Methods guard the rules.
2. What does `super(name)` in a constructor do?
   - [x] Calls the parent class constructor
   - [ ] Creates a new parent object
   - [ ] Nothing
   > It must be the first statement.
3. Which methods should be overridden together?
   - [x] `equals` and `hashCode`
   - [ ] `toString` and `clone`
   - [ ] `main` and `run`
   > Equal objects need equal hash codes.
<!-- /quiz -->

<!-- task -->
## Bank account

Implement class `Account` with a private balance, `deposit(long)` and `withdraw(long)` that throw `IllegalArgumentException` with `amount must be positive` for amounts `<= 0` and `IllegalStateException` with `insufficient funds` when the balance is too small, and `getBalance()`. Input: owner name, then `d n` / `w n` lines. Print `owner: balance` after each, or `error: <message>`.

```java starter
import java.util.Scanner;

public class Main {
    static class Account {
        final String owner;
        // your code here
        Account(String owner) { this.owner = owner; }
        void deposit(long n) {}
        void withdraw(long n) {}
        long getBalance() { return 0; }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Account acc = new Account(in.next());
        while (in.hasNext()) {
            String cmd = in.next();
            long n = in.nextLong();
            try {
                if (cmd.equals("d")) acc.deposit(n);
                else acc.withdraw(n);
                System.out.println(acc.owner + ": " + acc.getBalance());
            } catch (IllegalArgumentException | IllegalStateException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
    }
}
```

```java solution
import java.util.Scanner;

public class Main {
    static class Account {
        final String owner;
        private long balance;
        Account(String owner) { this.owner = owner; }

        void deposit(long n) {
            if (n <= 0) throw new IllegalArgumentException("amount must be positive");
            balance += n;
        }

        void withdraw(long n) {
            if (n <= 0) throw new IllegalArgumentException("amount must be positive");
            if (n > balance) throw new IllegalStateException("insufficient funds");
            balance -= n;
        }

        long getBalance() { return balance; }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        Account acc = new Account(in.next());
        while (in.hasNext()) {
            String cmd = in.next();
            long n = in.nextLong();
            try {
                if (cmd.equals("d")) acc.deposit(n);
                else acc.withdraw(n);
                System.out.println(acc.owner + ": " + acc.getBalance());
            } catch (IllegalArgumentException | IllegalStateException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
    }
}
```

```tests
in:
Nina
d 100
w 30
out:
Nina: 100
Nina: 70
---
in:
Budi
w 5
d -1
d 5
w 5
out:
error: insufficient funds
error: amount must be positive
Budi: 5
Budi: 0
---
in:
X
d 0
out:
error: amount must be positive
```

<!-- explain -->
**Theory.** Encapsulation: the balance is private and only changes through methods that check their arguments first, so the object can never reach an invalid state. Unchecked exceptions report misuse to the caller.

**Practice.** Validate the amount before the balance so messages follow the rules in order; a multi-catch (`A | B e`) handles both exception types in one block.
<!-- /task -->

<!-- task -->
## Employees and pay

Create an abstract class `Employee(String name)` with abstract `long pay()`, and subclasses `Salaried(name, monthly)` and `Hourly(name, rate, hours)` where hours above 160 pay 1.5×. Lines are `s name monthly` or `h name rate hours`; print `name: pay` per employee and `total: <sum>`.

```java starter
import java.util.*;

public class Main {
    static abstract class Employee {
        final String name;
        Employee(String name) { this.name = name; }
        abstract long pay();
    }
    // your code here

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Employee> staff = new ArrayList<>();
        while (in.hasNext()) {
            String kind = in.next(), name = in.next();
        }
        System.out.println("total: " + staff.size());
    }
}
```

```java solution
import java.util.*;

public class Main {
    static abstract class Employee {
        final String name;
        Employee(String name) { this.name = name; }
        abstract long pay();
    }

    static class Salaried extends Employee {
        private final long monthly;
        Salaried(String name, long monthly) { super(name); this.monthly = monthly; }
        @Override long pay() { return monthly; }
    }

    static class Hourly extends Employee {
        private final long rate, hours;
        Hourly(String name, long rate, long hours) { super(name); this.rate = rate; this.hours = hours; }
        @Override long pay() {
            long extra = Math.max(0, hours - 160);
            return rate * (hours - extra) + rate * extra * 3 / 2;
        }
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        List<Employee> staff = new ArrayList<>();
        while (in.hasNext()) {
            String kind = in.next(), name = in.next();
            if (kind.equals("s")) staff.add(new Salaried(name, in.nextLong()));
            else staff.add(new Hourly(name, in.nextLong(), in.nextLong()));
        }
        long total = 0;
        for (Employee e : staff) {
            System.out.println(e.name + ": " + e.pay());
            total += e.pay();
        }
        System.out.println("total: " + total);
    }
}
```

```tests
in:
s Ana 8000000
h Budi 50000 100
out:
Ana: 8000000
Budi: 5000000
total: 13000000
---
in:
h Cici 40000 170
out:
Cici: 7000000
total: 7000000
---
in:
s A 1
s B 2
h C 10 160
out:
A: 1
B: 2
C: 1600
total: 1603
```

<!-- explain -->
**Theory.** The abstract class fixes what every employee has; each subclass supplies its own `pay`. A `List<Employee>` holds both kinds and each call runs the right override (polymorphism).

**Practice.** Call `super(name)` first in each constructor. Multiply by 3 before dividing by 2 so integer arithmetic keeps the half.
<!-- /task -->
