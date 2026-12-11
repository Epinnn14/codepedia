---
title: Classes, structs and objects
level: intermediate
minutes: 30
summary: Structs and struct literals, methods with value and pointer receivers, constructor functions, unexported fields, embedding instead of inheritance, and the Stringer interface.
---

## Structs

Go has no classes. A `struct` groups named fields; methods are attached to types separately. Struct literals can name fields (`User{Name: "Ana"}`), and fields left out get their zero values. Structs are values: assigning one copies all its fields.

<!-- diagram: class-instances -->

```go run
package main

import "fmt"

type Point struct {
	X, Y float64
}

type User struct {
	Name  string
	Email string
	Age   int
}

func main() {
	p := Point{3, 4}
	q := p // a copy
	q.X = 10
	fmt.Println(p, q)

	u := User{Name: "Ana", Age: 31}
	fmt.Printf("%+v\n", u)
	u.Email = "ana@example.com"
	fmt.Println(u.Name, u.Email != "")
}
```
```output
{3 4} {10 4}
{Name:Ana Email: Age:31}
Ana true
```

## Methods and receivers

A method is a function with a **receiver**: `func (p Point) Dist() float64`. With a value receiver the method gets a copy; with a **pointer receiver** (`func (a *Account) Deposit(n int)`) it can change the original. Go takes the address for you when you call a pointer method on a variable. Rule of thumb: if any method needs a pointer receiver, give all methods of that type pointer receivers.

```go run
package main

import (
	"errors"
	"fmt"
	"math"
)

type Point struct{ X, Y float64 }

func (p Point) Dist() float64 { return math.Hypot(p.X, p.Y) }

type Account struct {
	owner   string
	balance int
}

func NewAccount(owner string, balance int) (*Account, error) {
	if balance < 0 {
		return nil, errors.New("balance cannot be negative")
	}
	return &Account{owner: owner, balance: balance}, nil
}

func (a *Account) Deposit(amount int) { a.balance += amount }
func (a *Account) Balance() int       { return a.balance }

func main() {
	fmt.Println(Point{3, 4}.Dist())
	acc, err := NewAccount("Nina", 50000)
	if err != nil {
		fmt.Println(err)
		return
	}
	acc.Deposit(25000)
	fmt.Println(acc.owner, acc.Balance())
	_, err = NewAccount("Budi", -1)
	fmt.Println(err)
}
```
```output
5
Nina 75000
balance cannot be negative
```

- **Constructor functions** named `NewThing` are the convention when creating a value needs validation or setup; they often return a pointer.
- Lower-case fields (`balance`) are **unexported**: other packages cannot touch them, so the methods guard the rules. Within the same package (as here) they are still visible.

## Embedding instead of inheritance

There is no `extends`. A struct can **embed** another type; the embedded type's fields and methods are **promoted** and can be used as if they were declared on the outer struct. It is composition, not inheritance: the outer type *has* the inner one.

```go run
package main

import "fmt"

type Contact struct {
	Email string
}

func (c Contact) Notify(msg string) string {
	return "mail to " + c.Email + ": " + msg
}

type Customer struct {
	Name    string
	Contact // embedded
}

type Supplier struct {
	Company string
	Contact
}

func main() {
	c := Customer{Name: "Ana", Contact: Contact{Email: "ana@example.com"}}
	s := Supplier{"PT Maju", Contact{"sales@maju.id"}}
	fmt.Println(c.Email)
	fmt.Println(c.Notify("order shipped"))
	fmt.Println(s.Notify("new order"))
}
```
```output
ana@example.com
mail to ana@example.com: order shipped
mail to sales@maju.id: new order
```

## Printing your types: Stringer

If a type has a method `String() string`, `fmt` uses it whenever the value is printed. This is Go's `toString`; it works because of an interface (`fmt.Stringer`), which is the next lesson.

```go run
package main

import "fmt"

type Temperature float64

func (t Temperature) String() string {
	return fmt.Sprintf("%.1f°C", float64(t))
}

type Money int

func (m Money) String() string {
	return fmt.Sprintf("Rp%d", int(m))
}

func main() {
	temps := []Temperature{30, 37.04}
	fmt.Println(temps, Money(15000))
	fmt.Printf("%v and %d\n", Money(500), Money(500))
}
```
```output
[30.0°C 37.0°C] Rp15000
Rp500 and 500
```

Methods can be declared on any type you define, not just structs: here on a `float64` and an `int`. `%d` still prints the raw number.

<!-- quiz -->
1. What does `q := p` do when `p` is a struct?
   - [ ] Both names share one struct
   - [x] Copies all fields
   - [ ] A compile error
   > Structs are values.
2. When does a method need a pointer receiver?
   - [x] When it changes the receiver
   - [ ] Never
   - [ ] Only for exported methods
   > A value receiver works on a copy.
3. How does Go reuse another type’s fields and methods?
   - [ ] `extends`
   - [x] Embedding the type in a struct
   - [ ] Copying the code
   > Embedded members are promoted.
4. What makes `fmt.Println(x)` use your own text for `x`?
   - [x] A `String() string` method
   - [ ] A `print` tag
   - [ ] Exported fields
   > That satisfies `fmt.Stringer`.
<!-- /quiz -->
