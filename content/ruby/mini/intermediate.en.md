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

```ruby starter
class GradeError < StandardError; end

class Student
  attr_reader :name, :scores

  def initialize(name)
    @name = name
    @scores = []
  end

  # Ten times the average, rounded half up: 85.5 is 855.
  def average10
    # your code here
    0
  end

  def line
    # your code here
    name
  end
end

class Gradebook
  attr_reader :students

  def initialize
    @students = {}
  end

  def add(name, text)
    # your code here
  end

  def remove(name)
    # your code here
  end

  def ranking
    # your code here
    []
  end
end

# Carries out one command and returns the lines to print.
def run(book, words)
  # your code here
  []
end

book = Gradebook.new
$stdin.each_line do |raw|
  words = raw.split
  next if words.empty?

  begin
    run(book, words).each { |line| puts line }
  rescue GradeError => e
    puts "error: #{e.message}"
  end
end
puts "students #{book.students.size}"
```

```ruby solution
class GradeError < StandardError; end

class Student
  attr_reader :name, :scores

  def initialize(name)
    @name = name
    @scores = []
  end

  # Ten times the average, rounded half up: 85.5 is 855.
  def average10 = (scores.sum * 10 + scores.size / 2) / scores.size

  def line
    a = average10
    "#{name} avg #{a / 10}.#{a % 10} best #{scores.max} n #{scores.size}"
  end
end

# The value of a short run of digits, or nil.
def whole(text) = text.match?(/\A\d{1,6}\z/) ? text.to_i : nil

class Gradebook
  attr_reader :students

  def initialize
    @students = {}
  end

  def add(name, text)
    score = whole(text)
    raise GradeError, "bad score #{text}" if score.nil? || score > 100

    (students[name] ||= Student.new(name)).scores << score
  end

  def remove(name)
    students.delete(name) || raise(GradeError, "no student #{name}")
  end

  def ranking = students.values.sort_by { |s| [-s.average10, s.name] }
end

# Carries out one command and returns the lines to print.
def run(book, words)
  command, *args = words
  case command
  when "add"
    raise GradeError, "usage: add <name> <score>" unless args.size == 2

    book.add(*args)
    []
  when "remove"
    raise GradeError, "usage: remove <name>" unless args.size == 1

    book.remove(args[0])
    ["removed #{args[0]}"]
  when "top"
    raise GradeError, "usage: top <k>" unless args.size == 1

    k = whole(args[0])
    raise GradeError, "bad number #{args[0]}" if k.nil? || k < 1

    names = book.ranking.first(k).map(&:name)
    names.empty? ? ["(no students)"] : ["top: #{names.join(', ')}"]
  when "report"
    lines = book.ranking.map(&:line)
    lines.empty? ? ["(no students)"] : lines
  else
    raise GradeError, "unknown command #{command}"
  end
end

book = Gradebook.new
$stdin.each_line do |raw|
  words = raw.split
  next if words.empty?

  begin
    run(book, words).each { |line| puts line }
  rescue GradeError => e
    puts "error: #{e.message}"
  end
end
puts "students #{book.students.size}"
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
