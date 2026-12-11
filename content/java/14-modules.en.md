---
title: Modules and the standard library
level: intermediate
minutes: 25
summary: Packages and imports, access levels, building with Maven and Gradle, dependencies, the module system in brief, and a tour of the standard library.
---

## Packages

Java code is organised in **packages**: a folder path such as `com/example/shop/cart` matches `package com.example.shop.cart;` at the top of each file in it. `import` brings names from other packages in, so you can write `List` instead of `java.util.List`. Everything in `java.lang` (String, Math, Integer…) is imported automatically.

```text
src/main/java/com/example/shop/
├── App.java              package com.example.shop;
└── cart/
    ├── Cart.java         package com.example.shop.cart;  (public class)
    └── TaxRules.java     package-private helper
```

```java
// cart/Cart.java
package com.example.shop.cart;

import java.util.ArrayList;
import java.util.List;

public class Cart {
    private final List<Integer> prices = new ArrayList<>();

    public void add(int price) { prices.add(price); }

    public int total() {
        int sub = prices.stream().mapToInt(Integer::intValue).sum();
        return TaxRules.withTax(sub);
    }
}

// cart/TaxRules.java: no "public", so only code in this package can use it
class TaxRules {
    static int withTax(int amount) { return (int) Math.round(amount * 1.11); }
}
```

## Access levels

| Modifier | Visible to |
| --- | --- |
| `public` | everyone |
| `protected` | the package and subclasses |
| (none, "package-private") | the same package only |
| `private` | the same class only |

Keep things as private as possible; make public only what other packages really need.

## Build tools and dependencies

Real projects use **Maven** (`pom.xml`) or **Gradle** (`build.gradle.kts`) to compile, test and package code, and to download libraries from Maven Central. A dependency is one line naming its group, artifact and version.

```kotlin
// build.gradle.kts
plugins { application }

repositories { mavenCentral() }

dependencies {
    implementation("com.google.code.gson:gson:2.11.0")
    testImplementation("org.junit.jupiter:junit-jupiter:5.11.0")
}

application { mainClass = "com.example.shop.App" }
```

`./gradlew run` builds and starts the app, `./gradlew test` runs the tests. With Maven: `mvn package`, `mvn test`.

The **module system** (Java 9+) adds `module-info.java`, where a module states which packages it `exports` and which modules it `requires`. Libraries and large applications use it; small projects can ignore it.

## The standard library

The JDK covers a lot without any dependency:

| Package | For |
| --- | --- |
| `java.util` | collections, `Optional`, `Scanner`, `Random` |
| `java.util.stream`, `java.util.function` | streams and functional interfaces |
| `java.time` | dates, times, durations, time zones |
| `java.math` | `BigDecimal`, `BigInteger` |
| `java.io`, `java.nio.file` | streams and files |
| `java.net.http` | an HTTP client |
| `java.util.concurrent` | thread pools, futures, concurrent collections |

```java run
import java.math.BigDecimal;
import java.math.BigInteger;
import java.math.RoundingMode;
import java.time.DayOfWeek;
import java.time.LocalDate;
import java.time.Period;
import java.util.Random;

public class Main {
    public static void main(String[] args) {
        LocalDate day = LocalDate.of(2026, 8, 17);
        System.out.println(day + " " + day.getDayOfWeek() + " " + day.plusDays(30));
        System.out.println(Period.between(LocalDate.of(2000, 1, 15), day).getYears() + " years");
        System.out.println(day.getDayOfWeek() == DayOfWeek.MONDAY);

        BigDecimal price = new BigDecimal("19.99");
        BigDecimal total = price.multiply(new BigDecimal("3")).setScale(2, RoundingMode.HALF_UP);
        System.out.println(total + " " + new BigDecimal("0.1").add(new BigDecimal("0.2")));
        System.out.println(BigInteger.TWO.pow(100));

        Random a = new Random(42), b = new Random(42);
        System.out.println(a.nextInt(100) == b.nextInt(100) && a.nextInt(100) == b.nextInt(100));
    }
}
```
```output
2026-08-17 MONDAY 2026-09-16
26 years
true
59.97 0.3
1267650600228229401496703205376
false
```

`java.time` replaced the old `Date` and `Calendar` classes: its types are immutable and named for what they mean (`LocalDate`, `LocalDateTime`, `ZonedDateTime`, `Duration`). `BigDecimal` does exact decimal arithmetic for money. A `Random` with a fixed seed repeats the same numbers, which is useful for tests.

<!-- quiz -->
1. What does `import java.util.List;` do?
   - [ ] Copies the List source
   - [x] Lets you write `List` instead of `java.util.List`
   - [ ] Downloads a library
   > Imports are only about names.
2. Who can use a class declared without any access modifier?
   - [ ] Everyone
   - [x] Only code in the same package
   - [ ] Only subclasses
   > This is package-private.
3. Where do Gradle and Maven get libraries from?
   - [x] Maven Central and other repositories
   - [ ] The JDK
   - [ ] GitHub only
   > Each dependency names group, artifact and version.
4. Which class is right for exact money arithmetic?
   - [ ] `double`
   - [x] `BigDecimal`
   - [ ] `float`
   > Binary floating point cannot represent 0.1 exactly.
<!-- /quiz -->
