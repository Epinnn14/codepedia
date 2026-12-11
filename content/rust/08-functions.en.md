---
title: Functions
level: beginner
minutes: 25
summary: fn with typed parameters and return values, expressions as results, references as parameters, tuples for several results, closures, and recursion.
---

## Defining functions

`fn name(param: Type) -> ReturnType { … }`. Parameter types are always written; the return type follows `->`. The last expression of the body (without a semicolon) is the result, so most functions need no `return`; use `return` for early exits.

<!-- diagram: call-stack -->

```rust run
fn bmi(weight_kg: f64, height_m: f64) -> f64 {
    weight_kg / (height_m * height_m)
}

fn divmod(a: i32, b: i32) -> (i32, i32) {
    (a / b, a % b)
}

fn main() {
    println!("{:.1}", bmi(60.0, 1.65));
    let (q, r) = divmod(17, 5);
    println!("{q} {r}");
}
```
```output
22.0
3 2
```

Returning a **tuple** is the usual way to give back several values; the caller destructures it. Rust has no default parameter values and no overloading: use different names (`new`, `with_capacity`) or an `Option` parameter.

## Borrowing parameters

A parameter of type `String` or `Vec<T>` takes **ownership**: the caller cannot use the value afterwards (lesson 17). Usually a function only needs to look, so it takes a **reference** `&str` or `&[T]`; to change the caller's data it takes `&mut`.

```rust run
fn total(prices: &[u32]) -> u32 {
    prices.iter().sum()
}

fn add_rice(cart: &mut Vec<String>) {
    cart.push("rice".to_string());
}

fn main() {
    let prices = vec![5000, 12500, 2500];
    println!("{} {}", total(&prices), total(&prices[..2]));
    let mut cart = vec!["tea".to_string()];
    add_rice(&mut cart);
    println!("{cart:?}");
}
```
```output
20000 17500
["tea", "rice"]
```

`&prices[..2]` is a **slice** of the first two elements; a `&[u32]` parameter accepts a whole vector, an array, or any part of one.

## Closures

A **closure** `|x| x * 2` is an anonymous function that can capture variables from its surroundings. Closures are passed to iterator methods constantly (lesson 16). Functions accept them through generic parameters with the `Fn` traits: `impl Fn(i32) -> i32`.

```rust run
fn apply_twice(f: impl Fn(i32) -> i32, x: i32) -> i32 {
    f(f(x))
}

fn make_counter() -> impl FnMut() -> u32 {
    let mut count = 0;
    move || {
        count += 1;
        count
    }
}

fn main() {
    let tax = 11;
    let with_tax = |price: i32| price + price * tax / 100;
    println!("{} {}", with_tax(10_000), apply_twice(|n| n * 3, 2));

    let mut next = make_counter();
    let mut other = make_counter();
    println!("{} {} {} {}", next(), next(), other(), next());
}
```
```output
11100 18
1 2 1 3
```

`move` makes the closure take ownership of `count`, so it lives inside the closure after `make_counter` returns. `FnMut` means calling it may change its captured state.

## Recursion

Functions can call themselves; each call has its own parameters on the stack and a base case ends the recursion. Deep recursion can overflow the stack, so loops are preferred for long sequences.

```rust run
fn factorial(n: u64) -> u64 {
    if n <= 1 {
        1
    } else {
        n * factorial(n - 1)
    }
}

fn digit_sum(n: u64) -> u64 {
    if n < 10 {
        n
    } else {
        n % 10 + digit_sum(n / 10)
    }
}

fn main() {
    println!("{} {} {}", factorial(5), factorial(20), digit_sum(98765));
}
```
```output
120 2432902008176640000 35
```

<!-- quiz -->
1. How does a Rust function usually return its result?
   - [ ] With `return` always
   - [x] As the last expression, without a semicolon
   - [ ] Through a global
   > `return` is for early exits.
2. Which parameter type lets a function read a vector without taking it?
   - [ ] `Vec<u32>`
   - [x] `&[u32]`
   - [ ] `Box<u32>`
   > A slice reference borrows.
3. How do you return two values?
   - [x] A tuple `(a, b)`
   - [ ] Two return statements
   - [ ] It is impossible
   > Destructure with `let (a, b) = f();`.
4. What does `move` do before a closure?
   - [ ] Moves the closure to another thread
   - [x] Makes it take ownership of the captured variables
   - [ ] Nothing
   > Needed when the closure outlives its scope.
<!-- /quiz -->
