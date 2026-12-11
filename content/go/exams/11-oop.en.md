---
title: Exam: Classes, structs and objects
---

<!-- quiz -->
1. Why does `Deposit` use a pointer receiver `(a *Account)`?
   - [ ] Pointers are faster
   - [x] So it changes the caller’s account, not a copy
   - [ ] It is required for methods
   > Value receivers work on copies.
2. How does Go reuse behaviour between types?
   - [ ] Inheritance with extends
   - [x] Embedding and interfaces
   - [ ] Macros
   > Composition over inheritance.
3. What is the convention for a constructor?
   - [x] A function named `NewThing`
   - [ ] A method called `init`
   - [ ] The `constructor` keyword
   > It can validate and return an error.
<!-- /quiz -->

<!-- task -->
## Bank account

Implement `type Account struct` with an unexported balance and methods `Deposit(n int) error`, `Withdraw(n int) error` (errors `amount must be positive` for `n <= 0` and `insufficient funds`) and `Balance() int`. Input: the owner name, then `d n` / `w n` lines. Print `owner: balance` after each, or `error: <message>`.

```go starter
package main

import "fmt"

type Account struct {
	Owner string
	// your code here
}

func (a *Account) Deposit(n int) error  { return nil }
func (a *Account) Withdraw(n int) error { return nil }
func (a *Account) Balance() int         { return 0 }

func main() {
	acc := &Account{}
	fmt.Scan(&acc.Owner)
	for {
		var cmd string
		var n int
		if _, err := fmt.Scan(&cmd, &n); err != nil {
			break
		}
		var err error
		if cmd == "d" {
			err = acc.Deposit(n)
		} else {
			err = acc.Withdraw(n)
		}
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("%s: %d\n", acc.Owner, acc.Balance())
	}
}
```

```go solution
package main

import (
	"errors"
	"fmt"
)

type Account struct {
	Owner   string
	balance int
}

var (
	ErrAmount = errors.New("amount must be positive")
	ErrFunds  = errors.New("insufficient funds")
)

func (a *Account) Deposit(n int) error {
	if n <= 0 {
		return ErrAmount
	}
	a.balance += n
	return nil
}

func (a *Account) Withdraw(n int) error {
	if n <= 0 {
		return ErrAmount
	}
	if n > a.balance {
		return ErrFunds
	}
	a.balance -= n
	return nil
}

func (a *Account) Balance() int { return a.balance }

func main() {
	acc := &Account{}
	fmt.Scan(&acc.Owner)
	for {
		var cmd string
		var n int
		if _, err := fmt.Scan(&cmd, &n); err != nil {
			break
		}
		var err error
		if cmd == "d" {
			err = acc.Deposit(n)
		} else {
			err = acc.Withdraw(n)
		}
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("%s: %d\n", acc.Owner, acc.Balance())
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
**Theory.** Pointer receivers let methods change the account itself. The lower-case `balance` field cannot be touched from other packages, so the methods are the only way in and they enforce the rules.

**Practice.** Sentinel errors (`ErrAmount`, `ErrFunds`) let callers check with `errors.Is`. Validate the amount before the balance so the messages follow the stated order.
<!-- /task -->

<!-- task -->
## Employees and pay

Define `type Payer interface { Pay() int; Name() string }` with types `Salaried{name, monthly}` and `Hourly{name, rate, hours}` where hours over 160 pay 1.5×. Embed a `Person{Name}` struct in both to provide `Name()`. Lines are `s name monthly` or `h name rate hours`; print `name: pay` per line and `total: <sum>`.

```go starter
package main

import "fmt"

type Payer interface {
	Pay() int
	Name() string
}

// your code here

func main() {
	var staff []Payer
	for {
		var kind, name string
		var a int
		if _, err := fmt.Scan(&kind, &name, &a); err != nil {
			break
		}
	}
	fmt.Println("total:", len(staff))
}
```

```go solution
package main

import "fmt"

type Payer interface {
	Pay() int
	Name() string
}

type Person struct{ name string }

func (p Person) Name() string { return p.name }

type Salaried struct {
	Person
	Monthly int
}

func (s Salaried) Pay() int { return s.Monthly }

type Hourly struct {
	Person
	Rate, Hours int
}

func (h Hourly) Pay() int {
	extra := max(0, h.Hours-160)
	return h.Rate*(h.Hours-extra) + h.Rate*extra*3/2
}

func main() {
	var staff []Payer
	for {
		var kind, name string
		var a int
		if _, err := fmt.Scan(&kind, &name, &a); err != nil {
			break
		}
		if kind == "s" {
			staff = append(staff, Salaried{Person{name}, a})
		} else {
			var hours int
			fmt.Scan(&hours)
			staff = append(staff, Hourly{Person{name}, a, hours})
		}
	}
	total := 0
	for _, p := range staff {
		fmt.Printf("%s: %d\n", p.Name(), p.Pay())
		total += p.Pay()
	}
	fmt.Println("total:", total)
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
**Theory.** Both types satisfy `Payer` implicitly: `Pay` is their own and `Name` is promoted from the embedded `Person`. A `[]Payer` holds either kind, and each call runs the right method.

**Practice.** Read the extra `hours` value only for hourly lines. Compute overtime with `max(0, hours-160)` and multiply by `3/2` after the rate so integer division does not lose the half.
<!-- /task -->
