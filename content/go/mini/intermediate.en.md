---
title: Mini project: a gradebook
---

A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Gradebook

Keep the scores of a class and answer commands, one per line (empty lines are ignored).

**Commands.**

- `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
- `remove <name>` removes a student and prints `removed <name>`.
- `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
- `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

After the last command print `students <how many>`.

**Ranking.** Highest average first; equal averages in alphabetical order of name.

**Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

**Errors** print one line, and the program carries on with the next command:

- `error: bad score <x>` when the score is not a whole number from 0 to 100,
- `error: no student <name>` when `remove` names an unknown student,
- `error: bad number <k>` when k is not a whole number of at least 1,
- `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
- `error: unknown command <word>` for anything else.

`top` and `report` print `(no students)` when the gradebook is empty.

Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type Student struct {
	Name   string
	Scores []int
}

// Average10 is ten times the average, rounded half up: 85.5 is 855.
func (s *Student) Average10() int {
	// your code here
	return 0
}

func (s *Student) Line() string {
	// your code here
	return s.Name
}

type Gradebook struct {
	students map[string]*Student
}

func (b *Gradebook) Add(name, text string) error {
	// your code here
	return nil
}

func (b *Gradebook) Remove(name string) error {
	// your code here
	return nil
}

func (b *Gradebook) Ranking() []*Student {
	// your code here
	return nil
}

// run carries out one command and returns the lines to print, or an error.
func run(b *Gradebook, words []string) ([]string, error) {
	// your code here
	return nil, nil
}

func main() {
	book := &Gradebook{students: map[string]*Student{}}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		words := strings.Fields(sc.Text())
		if len(words) == 0 {
			continue
		}
		out, err := run(book, words)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		for _, line := range out {
			fmt.Println(line)
		}
	}
	fmt.Println("students", len(book.students))
}
```

```go solution
package main

import (
	"bufio"
	"cmp"
	"fmt"
	"os"
	"slices"
	"strconv"
	"strings"
)

type Student struct {
	Name   string
	Scores []int
}

// Average10 is ten times the average, rounded half up: 85.5 is 855.
func (s *Student) Average10() int {
	sum := 0
	for _, v := range s.Scores {
		sum += v
	}
	n := len(s.Scores)
	return (sum*10 + n/2) / n
}

func (s *Student) Line() string {
	a := s.Average10()
	return fmt.Sprintf("%s avg %d.%d best %d n %d", s.Name, a/10, a%10, slices.Max(s.Scores), len(s.Scores))
}

type Gradebook struct {
	students map[string]*Student
}

func (b *Gradebook) Add(name, text string) error {
	score, err := strconv.Atoi(text)
	if err != nil || score < 0 || score > 100 || strings.HasPrefix(text, "+") {
		return fmt.Errorf("bad score %s", text)
	}
	s, ok := b.students[name]
	if !ok {
		s = &Student{Name: name}
		b.students[name] = s
	}
	s.Scores = append(s.Scores, score)
	return nil
}

func (b *Gradebook) Remove(name string) error {
	if _, ok := b.students[name]; !ok {
		return fmt.Errorf("no student %s", name)
	}
	delete(b.students, name)
	return nil
}

func (b *Gradebook) Ranking() []*Student {
	all := make([]*Student, 0, len(b.students))
	for _, s := range b.students {
		all = append(all, s)
	}
	slices.SortFunc(all, func(x, y *Student) int {
		return cmp.Or(cmp.Compare(y.Average10(), x.Average10()), cmp.Compare(x.Name, y.Name))
	})
	return all
}

// run carries out one command and returns the lines to print, or an error.
func run(b *Gradebook, words []string) ([]string, error) {
	command, args := words[0], words[1:]
	switch command {
	case "add":
		if len(args) != 2 {
			return nil, fmt.Errorf("usage: add <name> <score>")
		}
		return nil, b.Add(args[0], args[1])
	case "remove":
		if len(args) != 1 {
			return nil, fmt.Errorf("usage: remove <name>")
		}
		if err := b.Remove(args[0]); err != nil {
			return nil, err
		}
		return []string{"removed " + args[0]}, nil
	case "top":
		if len(args) != 1 {
			return nil, fmt.Errorf("usage: top <k>")
		}
		k, err := strconv.Atoi(args[0])
		if err != nil || k < 1 || strings.HasPrefix(args[0], "+") {
			return nil, fmt.Errorf("bad number %s", args[0])
		}
		ranked := b.Ranking()
		if len(ranked) == 0 {
			return []string{"(no students)"}, nil
		}
		names := []string{}
		for _, s := range ranked[:min(k, len(ranked))] {
			names = append(names, s.Name)
		}
		return []string{"top: " + strings.Join(names, ", ")}, nil
	case "report":
		ranked := b.Ranking()
		if len(ranked) == 0 {
			return []string{"(no students)"}, nil
		}
		lines := []string{}
		for _, s := range ranked {
			lines = append(lines, s.Line())
		}
		return lines, nil
	}
	return nil, fmt.Errorf("unknown command %s", command)
}

func main() {
	book := &Gradebook{students: map[string]*Student{}}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		words := strings.Fields(sc.Text())
		if len(words) == 0 {
			continue
		}
		out, err := run(book, words)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		for _, line := range out {
			fmt.Println(line)
		}
	}
	fmt.Println("students", len(book.students))
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

**Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
<!-- /task -->
