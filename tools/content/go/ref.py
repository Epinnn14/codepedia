import sys; sys.path.insert(0, 'tools/content')
from goutil import G
R = {}
R['hello'] = '''
package main

import "fmt"

func main() {
    fmt.Println("hello what can we build now?")
}
'''
R['comment'] = '''
package main

// Area returns the area of a rectangle; a comment above a declaration documents it.
func Area(w, h float64) float64 {
    return w * h // a comment can follow code
}

/* a block comment
   can span lines */
func main() {
    _ = Area(2, 3)
}
'''
R['variable'] = '''
package main

import "fmt"

func main() {
    count := 3 // short declaration, type inferred
    count = count + 1
    var name string = "Sari"
    var total int // zero value: 0
    fmt.Println(count, name, total)
}
'''
R['constant'] = '''
package main

import "fmt"

const MaxUsers = 100

const (
    Small = iota // 0
    Medium       // 1
    Large        // 2
)

func main() {
    fmt.Println(MaxUsers, Small, Large)
}
'''
R['types'] = '''
package main

import "fmt"

func main() {
    age := 25          // int
    price := 4.5       // float64
    name := "Sari"     // string
    ok := true         // bool
    initial := 'S'     // rune (int32)
    var b byte = 255   // uint8
    var p *int         // nil pointer
    fmt.Printf("%T %T %T %T %T %T %v\\n", age, price, name, ok, initial, b, p)
}
'''
R['convert'] = '''
package main

import (
    "fmt"
    "strconv"
)

func main() {
    n, err := strconv.Atoi("42")
    x, _ := strconv.ParseFloat("3.5", 64)
    s := strconv.Itoa(99)
    f := 7.9
    fmt.Println(n+1, err, x*2, s+"!", int(f), float64(7)/2)
}
'''
R['arithmetic'] = '''
package main

import (
    "fmt"
    "math"
)

func main() {
    fmt.Println(7+2, 7-2, 7*2)
    fmt.Println(7/2, 7%2, 7.0/2, math.Pow(2, 10))
}
'''
R['logic'] = '''
package main

import "fmt"

func main() {
    a, b := 5, 9
    fmt.Println(a < b, a == b, a != b)
    fmt.Println(a > 0 && b > 0, a > 6 || b > 6, !(a > 0))
}
'''
R['format'] = '''
package main

import "fmt"

func main() {
    name, price := "tea", 4500.5
    fmt.Printf("%-8s|%10.2f|\\n", name, price)
    fmt.Printf("%.1f%% %05d %q %v %+v\\n", 25.7, 42, name, []int{1}, struct{ A int }{1})
}
'''
R['string-ops'] = '''
package main

import (
    "fmt"
    "strings"
)

func main() {
    t := strings.TrimSpace("  Hello, World  ")
    fmt.Println(strings.ToLower(t), strings.ToUpper(t), len(t))
    fmt.Println(strings.Split(t, ", "), strings.Join([]string{"a", "b"}, "-"))
    fmt.Println(strings.ReplaceAll(t, "World", "Go"), strings.Contains(t, "World"), t[:5])
}
'''
R['read-line'] = '''
package main

import (
    "bufio"
    "fmt"
    "os"
)

func main() {
    sc := bufio.NewScanner(os.Stdin)
    fmt.Print("Name: ")
    sc.Scan()
    name := sc.Text()
    var age int
    fmt.Print("Age: ")
    fmt.Scan(&age)
    fmt.Printf("Hi %s, next year you will be %d\\n", name, age+1)
}
'''
R['if'] = '''
package main

import "fmt"

func main() {
    score := 72
    grade := "C"
    if score >= 80 {
        grade = "A"
    } else if score >= 70 {
        grade = "B"
    }
    fmt.Println(grade)
}
'''
R['match'] = '''
package main

import "fmt"

func main() {
    command := "stop"
    switch command {
    case "start", "go":
        fmt.Println("starting")
    case "stop":
        fmt.Println("stopping") // no break needed
    default:
        fmt.Println("unknown")
    }
}
'''
R['for-range'] = '''
package main

import "fmt"

func main() {
    for i := 1; i <= 5; i++ {
        fmt.Print(i, " ")
    }
    fmt.Println()
    for i := range 3 { // 0, 1, 2
        fmt.Print(i, " ")
    }
    fmt.Println()
}
'''
R['for-each'] = '''
package main

import "fmt"

func main() {
    fruits := []string{"mango", "salak", "durian"}
    for i, fruit := range fruits {
        fmt.Println(i+1, fruit)
    }
}
'''
R['while'] = '''
package main

import "fmt"

func main() {
    n := 1
    for n < 100 { // Go's while loop
        n *= 2
    }
    fmt.Println(n)
}
'''
R['function'] = '''
package main

import "fmt"

func greet(name, greeting string) string {
    return greeting + ", " + name + "!"
}

func divmod(a, b int) (int, int) { // several results
    return a / b, a % b
}

func main() {
    fmt.Println(greet("Sari", "Hello"))
    fmt.Println(divmod(17, 5))
}
'''
R['lambda'] = '''
package main

import (
    "fmt"
    "slices"
)

func main() {
    square := func(x int) int { return x * x }
    words := []string{"kiwi", "fig", "banana"}
    slices.SortFunc(words, func(a, b string) int { return len(a) - len(b) })
    fmt.Println(square(7), words)
}
'''
R['list'] = '''
package main

import (
    "fmt"
    "slices"
)

func main() {
    items := []int{3, 1, 2}
    items = append(items, 5)
    items = slices.Insert(items, 0, 9)
    items = slices.Delete(items, 2, 3) // remove index 2
    fmt.Println(items, items[0], items[len(items)-1], len(items))
}
'''
R['list-ops'] = '''
package main

import (
    "fmt"
    "slices"
)

func main() {
    nums := []int{5, 2, 8, 1}
    sorted := slices.Sorted(slices.Values(nums))
    fmt.Println(sorted, slices.Max(nums), slices.Contains(nums, 8))
    fmt.Println(nums[1:3], len(nums), slices.Index(nums, 8))
}
'''
R['map'] = '''
package main

import "fmt"

func main() {
    stock := map[string]int{"rice": 25, "salt": 4}
    stock["coffee"] = 7
    stock["salt"]--
    qty, ok := stock["tea"] // 0, false
    fmt.Println(qty, ok, len(stock))
    delete(stock, "rice")
    fmt.Println(stock)
}
'''
R['set'] = '''
package main

import "fmt"

func main() {
    colors := map[string]struct{}{"red": {}, "green": {}}
    colors["blue"] = struct{}{}
    _, hasRed := colors["red"]
    fmt.Println(hasRed, len(colors))
}
'''
R['class'] = '''
package main

import "fmt"

type Account struct {
    Owner   string
    balance int // unexported
}

func (a *Account) Deposit(amount int) { a.balance += amount }
func (a *Account) Balance() int       { return a.balance }

func main() {
    a := &Account{Owner: "Nina", balance: 50000}
    a.Deposit(25000)
    fmt.Println(a.Owner, a.Balance())
}
'''
R['interface'] = '''
package main

import "fmt"

type Shape interface {
    Area() float64
}

type Square struct{ Side float64 }

func (s Square) Area() float64 { return s.Side * s.Side } // satisfies Shape implicitly

func total(shapes []Shape) float64 {
    sum := 0.0
    for _, s := range shapes {
        sum += s.Area()
    }
    return sum
}

func main() {
    fmt.Println(total([]Shape{Square{2}, Square{3}}))
}
'''
R['generic'] = '''
package main

import (
    "cmp"
    "fmt"
)

func First[T any](items []T) (T, bool) {
    var zero T
    if len(items) == 0 {
        return zero, false
    }
    return items[0], true
}

func Max[T cmp.Ordered](a, b T) T {
    if a > b {
        return a
    }
    return b
}

func main() {
    fmt.Println(First([]int{3, 4}))
    fmt.Println(Max("kiwi", "apple"), Max(2.5, 1.5))
}
'''
R['error'] = '''
package main

import (
    "fmt"
    "strconv"
)

func main() {
    n, err := strconv.Atoi("abc")
    if err != nil {
        fmt.Println("not a number:", err)
        return
    }
    fmt.Println("got", n)
}
'''
R['raise'] = '''
package main

import (
    "errors"
    "fmt"
)

var ErrOutOfStock = errors.New("out of stock")

func take(stock, n int) (int, error) {
    if n > stock {
        return stock, fmt.Errorf("take %d: %w", n, ErrOutOfStock)
    }
    return stock - n, nil
}

func main() {
    _, err := take(2, 5)
    fmt.Println(err, errors.Is(err, ErrOutOfStock))
}
'''
R['import'] = '''
package main

import (
    "fmt"
    "math"
    "strings"

    "github.com/google/uuid" // added with: go get github.com/google/uuid
)

func main() {
    fmt.Println(math.Sqrt(16), strings.Repeat("ab", 2), uuid.NewString())
}
'''
R['file'] = '''
package main

import (
    "bufio"
    "fmt"
    "log"
    "os"
)

func main() {
    if err := os.WriteFile("notes.txt", []byte("first line\\nsecond line\\n"), 0o644); err != nil {
        log.Fatal(err)
    }
    f, err := os.Open("notes.txt")
    if err != nil {
        log.Fatal(err)
    }
    defer f.Close()
    sc := bufio.NewScanner(f)
    for sc.Scan() {
        fmt.Println(sc.Text())
    }
}
'''
R['json'] = '''
package main

import (
    "encoding/json"
    "fmt"
)

type Profile struct {
    Name   string   `json:"name"`
    Tags   []string `json:"tags"`
    Active bool     `json:"active"`
}

func main() {
    text, _ := json.Marshal(Profile{"Sari", []string{"a", "b"}, true})
    fmt.Println(string(text))
    var p Profile
    err := json.Unmarshal(text, &p)
    fmt.Println(p.Tags, err)
}
'''
R['map-filter'] = '''
package main

import "fmt"

func main() {
    nums := []int{1, 2, 3, 4, 5, 6}
    var squares []int
    for _, n := range nums {
        if n%2 == 0 {
            squares = append(squares, n*n)
        }
    }
    sum := 0
    for _, n := range nums {
        sum += n * n
    }
    fmt.Println(squares, sum)
}
'''
R['reference'] = '''
package main

import (
    "fmt"
    "slices"
)

func main() {
    a := []int{1, 2, 3}
    b := a               // shares the same array
    c := slices.Clone(a) // independent copy
    a[0] = 9
    p := &a[1] // a pointer to one element
    *p = 8
    fmt.Println(b, c)
}
'''
R['concurrent'] = '''
package main

import (
    "fmt"
    "sync"
    "time"
)

func main() {
    results := make(chan string, 2)
    var wg sync.WaitGroup
    for _, job := range []struct {
        name string
        ms   int
    }{{"a", 200}, {"b", 100}} {
        wg.Go(func() {
            time.Sleep(time.Duration(job.ms) * time.Millisecond)
            results <- job.name + " done"
        })
    }
    wg.Wait()
    close(results)
    for r := range results {
        fmt.Println(r)
    }
}
'''
R['assert'] = '''
package main

import "fmt"

func add(a, b int) int { return a + b }

func main() {
    // Go has no assert; tests use the testing package (t.Errorf).
    if got := add(2, 3); got != 5 {
        panic(fmt.Sprintf("add(2, 3) = %d, want 5", got))
    }
    fmt.Println("all checks pass")
}
'''
order = ['hello','comment','variable','constant','types','convert','arithmetic','logic','format','string-ops','read-line','if','match','for-range','for-each','while','function','lambda','list','list-ops','map','set','class','interface','generic','error','raise','import','file','json','map-filter','reference','concurrent','assert']
out = ['# Go reference', '', 'One short, complete program per concept. The Reference page shows these side by side with other languages.', '']
for k in order:
    out += [f'## {k}', '```go', G(R[k]), '```', '']
open('content/go/reference.md', 'w').write('\n'.join(out))
# check with the local toolchain
import subprocess, os, tempfile
for k in order:
    if k in ('import', 'file', 'read-line'): continue
    d = tempfile.mkdtemp(); open(f'{d}/main.go','w').write(G(R[k]))
    r = subprocess.run(['/usr/local/go/bin/go','run','main.go'], cwd=d, capture_output=True, text=True, env={**os.environ, 'GOFLAGS':'-mod=mod', 'GO111MODULE':'off'})
    print(f'== {k}', (r.stdout + r.stderr).strip().replace('\n', ' | ')[:200])
