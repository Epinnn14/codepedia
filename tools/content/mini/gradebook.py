# Intermediate mini project: a gradebook. Starter and model solution per language.
S = {}

S['python'] = ('''
import sys


class GradeError(Exception):
    """A problem with a command, printed as an "error:" line."""


class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def average10(self):
        """Ten times the average, rounded half up: 85.5 is 855."""
        @TODO@
        return 0

    def line(self):
        @TODO@
        return self.name


class Gradebook:
    def __init__(self):
        self.students = {}

    def add(self, name, text):
        @TODO@
        pass

    def remove(self, name):
        @TODO@
        pass

    def ranking(self):
        @TODO@
        return []


def run(book, words):
    """Carries out one command and returns the lines to print."""
    @TODO@
    return []


def main():
    book = Gradebook()
    for raw in sys.stdin.read().splitlines():
        words = raw.split()
        if not words:
            continue
        try:
            for out in run(book, words):
                print(out)
        except GradeError as e:
            print(f"error: {e}")
    print(f"students {len(book.students)}")


main()
''', '''
import sys


class GradeError(Exception):
    """A problem with a command, printed as an "error:" line."""


class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def average10(self):
        """Ten times the average, rounded half up: 85.5 is 855."""
        n = len(self.scores)
        return (sum(self.scores) * 10 + n // 2) // n

    def line(self):
        a = self.average10()
        return f"{self.name} avg {a // 10}.{a % 10} best {max(self.scores)} n {len(self.scores)}"


class Gradebook:
    def __init__(self):
        self.students = {}

    def add(self, name, text):
        if not text.isdigit() or int(text) > 100:
            raise GradeError(f"bad score {text}")
        self.students.setdefault(name, Student(name)).scores.append(int(text))

    def remove(self, name):
        if name not in self.students:
            raise GradeError(f"no student {name}")
        del self.students[name]

    def ranking(self):
        return sorted(self.students.values(), key=lambda s: (-s.average10(), s.name))


def run(book, words):
    """Carries out one command and returns the lines to print."""
    command, args = words[0], words[1:]
    if command == "add":
        if len(args) != 2:
            raise GradeError("usage: add <name> <score>")
        book.add(*args)
        return []
    if command == "remove":
        if len(args) != 1:
            raise GradeError("usage: remove <name>")
        book.remove(args[0])
        return [f"removed {args[0]}"]
    if command == "top":
        if len(args) != 1:
            raise GradeError("usage: top <k>")
        if not args[0].isdigit() or int(args[0]) < 1:
            raise GradeError(f"bad number {args[0]}")
        names = [s.name for s in book.ranking()[: int(args[0])]]
        return [f"top: {', '.join(names)}"] if names else ["(no students)"]
    if command == "report":
        return [s.line() for s in book.ranking()] or ["(no students)"]
    raise GradeError(f"unknown command {command}")


def main():
    book = Gradebook()
    for raw in sys.stdin.read().splitlines():
        words = raw.split()
        if not words:
            continue
        try:
            for out in run(book, words):
                print(out)
        except GradeError as e:
            print(f"error: {e}")
    print(f"students {len(book.students)}")


main()
''')

S['javascript'] = ('''
class GradeError extends Error {}

class Student {
  constructor(name) {
    this.name = name;
    this.scores = [];
  }

  /** Ten times the average, rounded half up: 85.5 is 855. */
  average10() {
    @TODO@
    return 0;
  }

  line() {
    @TODO@
    return this.name;
  }
}

class Gradebook {
  students = new Map();

  add(name, text) {
    @TODO@
  }

  remove(name) {
    @TODO@
  }

  ranking() {
    @TODO@
    return [];
  }
}

/** Carries out one command and returns the lines to print. */
function run(book, words) {
  @TODO@
  return [];
}

function main() {
  const book = new Gradebook();
  let raw;
  while ((raw = prompt()) !== null) {
    const words = raw.trim().split(/\\s+/).filter(Boolean);
    if (words.length === 0) continue;
    try {
      for (const out of run(book, words)) console.log(out);
    } catch (e) {
      if (!(e instanceof GradeError)) throw e;
      console.log(`error: ${e.message}`);
    }
  }
  console.log(`students ${book.students.size}`);
}

main();
''', '''
class GradeError extends Error {}

class Student {
  constructor(name) {
    this.name = name;
    this.scores = [];
  }

  /** Ten times the average, rounded half up: 85.5 is 855. */
  average10() {
    const n = this.scores.length;
    const sum = this.scores.reduce((a, b) => a + b, 0);
    return Math.floor((sum * 10 + Math.floor(n / 2)) / n);
  }

  line() {
    const a = this.average10();
    return `${this.name} avg ${Math.floor(a / 10)}.${a % 10} best ${Math.max(...this.scores)} n ${this.scores.length}`;
  }
}

class Gradebook {
  students = new Map();

  add(name, text) {
    if (!/^\\d+$/.test(text) || Number(text) > 100) throw new GradeError(`bad score ${text}`);
    if (!this.students.has(name)) this.students.set(name, new Student(name));
    this.students.get(name).scores.push(Number(text));
  }

  remove(name) {
    if (!this.students.delete(name)) throw new GradeError(`no student ${name}`);
  }

  ranking() {
    return [...this.students.values()].sort((a, b) => b.average10() - a.average10() || (a.name < b.name ? -1 : a.name > b.name ? 1 : 0));
  }
}

/** Carries out one command and returns the lines to print. */
function run(book, words) {
  const [command, ...args] = words;
  switch (command) {
    case "add":
      if (args.length !== 2) throw new GradeError("usage: add <name> <score>");
      book.add(args[0], args[1]);
      return [];
    case "remove":
      if (args.length !== 1) throw new GradeError("usage: remove <name>");
      book.remove(args[0]);
      return [`removed ${args[0]}`];
    case "top": {
      if (args.length !== 1) throw new GradeError("usage: top <k>");
      if (!/^\\d+$/.test(args[0]) || Number(args[0]) < 1) throw new GradeError(`bad number ${args[0]}`);
      const names = book.ranking().slice(0, Number(args[0])).map((s) => s.name);
      return names.length ? [`top: ${names.join(", ")}`] : ["(no students)"];
    }
    case "report": {
      const all = book.ranking();
      return all.length ? all.map((s) => s.line()) : ["(no students)"];
    }
    default:
      throw new GradeError(`unknown command ${command}`);
  }
}

function main() {
  const book = new Gradebook();
  let raw;
  while ((raw = prompt()) !== null) {
    const words = raw.trim().split(/\\s+/).filter(Boolean);
    if (words.length === 0) continue;
    try {
      for (const out of run(book, words)) console.log(out);
    } catch (e) {
      if (!(e instanceof GradeError)) throw e;
      console.log(`error: ${e.message}`);
    }
  }
  console.log(`students ${book.students.size}`);
}

main();
''')

S['typescript'] = ('''
class GradeError extends Error {}

class Student {
  readonly scores: number[] = [];

  constructor(readonly name: string) {}

  /** Ten times the average, rounded half up: 85.5 is 855. */
  average10(): number {
    @TODO@
    return 0;
  }

  line(): string {
    @TODO@
    return this.name;
  }
}

class Gradebook {
  readonly students = new Map<string, Student>();

  add(name: string, text: string): void {
    @TODO@
  }

  remove(name: string): void {
    @TODO@
  }

  ranking(): Student[] {
    @TODO@
    return [];
  }
}

/** Carries out one command and returns the lines to print. */
function run(book: Gradebook, words: string[]): string[] {
  @TODO@
  return [];
}

function main(): void {
  const book = new Gradebook();
  let raw: string | null;
  while ((raw = prompt()) !== null) {
    const words = raw.trim().split(/\\s+/).filter(Boolean);
    if (words.length === 0) continue;
    try {
      for (const out of run(book, words)) console.log(out);
    } catch (e) {
      if (!(e instanceof GradeError)) throw e;
      console.log(`error: ${e.message}`);
    }
  }
  console.log(`students ${book.students.size}`);
}

main();
''', '''
class GradeError extends Error {}

class Student {
  readonly scores: number[] = [];

  constructor(readonly name: string) {}

  /** Ten times the average, rounded half up: 85.5 is 855. */
  average10(): number {
    const n = this.scores.length;
    const sum = this.scores.reduce((a, b) => a + b, 0);
    return Math.floor((sum * 10 + Math.floor(n / 2)) / n);
  }

  line(): string {
    const a = this.average10();
    return `${this.name} avg ${Math.floor(a / 10)}.${a % 10} best ${Math.max(...this.scores)} n ${this.scores.length}`;
  }
}

class Gradebook {
  readonly students = new Map<string, Student>();

  add(name: string, text: string): void {
    if (!/^\\d+$/.test(text) || Number(text) > 100) throw new GradeError(`bad score ${text}`);
    let student = this.students.get(name);
    if (!student) {
      student = new Student(name);
      this.students.set(name, student);
    }
    student.scores.push(Number(text));
  }

  remove(name: string): void {
    if (!this.students.delete(name)) throw new GradeError(`no student ${name}`);
  }

  ranking(): Student[] {
    return [...this.students.values()].sort((a, b) => b.average10() - a.average10() || (a.name < b.name ? -1 : a.name > b.name ? 1 : 0));
  }
}

/** Carries out one command and returns the lines to print. */
function run(book: Gradebook, words: string[]): string[] {
  const [command, ...args] = words;
  switch (command) {
    case "add":
      if (args.length !== 2) throw new GradeError("usage: add <name> <score>");
      book.add(args[0], args[1]);
      return [];
    case "remove":
      if (args.length !== 1) throw new GradeError("usage: remove <name>");
      book.remove(args[0]);
      return [`removed ${args[0]}`];
    case "top": {
      if (args.length !== 1) throw new GradeError("usage: top <k>");
      if (!/^\\d+$/.test(args[0]) || Number(args[0]) < 1) throw new GradeError(`bad number ${args[0]}`);
      const names = book.ranking().slice(0, Number(args[0])).map((s) => s.name);
      return names.length ? [`top: ${names.join(", ")}`] : ["(no students)"];
    }
    case "report": {
      const all = book.ranking();
      return all.length ? all.map((s) => s.line()) : ["(no students)"];
    }
    default:
      throw new GradeError(`unknown command ${command}`);
  }
}

function main(): void {
  const book = new Gradebook();
  let raw: string | null;
  while ((raw = prompt()) !== null) {
    const words = raw.trim().split(/\\s+/).filter(Boolean);
    if (words.length === 0) continue;
    try {
      for (const out of run(book, words)) console.log(out);
    } catch (e) {
      if (!(e instanceof GradeError)) throw e;
      console.log(`error: ${e.message}`);
    }
  }
  console.log(`students ${book.students.size}`);
}

main();
''')

S['go'] = ('''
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
	@TODO@
	return 0
}

func (s *Student) Line() string {
	@TODO@
	return s.Name
}

type Gradebook struct {
	students map[string]*Student
}

func (b *Gradebook) Add(name, text string) error {
	@TODO@
	return nil
}

func (b *Gradebook) Remove(name string) error {
	@TODO@
	return nil
}

func (b *Gradebook) Ranking() []*Student {
	@TODO@
	return nil
}

// run carries out one command and returns the lines to print, or an error.
func run(b *Gradebook, words []string) ([]string, error) {
	@TODO@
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
''', '''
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
''')

S['java'] = ('''
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static final class GradeException extends Exception {
        GradeException(String message) { super(message); }
    }

    static final class Student {
        final String name;
        final List<Integer> scores = new ArrayList<>();

        Student(String name) { this.name = name; }

        /** Ten times the average, rounded half up: 85.5 is 855. */
        int average10() {
            @TODO@
            return 0;
        }

        String line() {
            @TODO@
            return name;
        }
    }

    static final class Gradebook {
        final Map<String, Student> students = new HashMap<>();

        void add(String name, String text) throws GradeException {
            @TODO@
        }

        void remove(String name) throws GradeException {
            @TODO@
        }

        List<Student> ranking() {
            @TODO@
            return new ArrayList<>();
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Gradebook book, String[] words) throws GradeException {
        @TODO@
        return List.of();
    }

    public static void main(String[] args) throws IOException {
        Gradebook book = new Gradebook();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(book, line.split("\\\\s+"))) System.out.println(out);
            } catch (GradeException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("students " + book.students.size());
    }
}
''', '''
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class Main {
    static final class GradeException extends Exception {
        GradeException(String message) { super(message); }
    }

    static final class Student {
        final String name;
        final List<Integer> scores = new ArrayList<>();

        Student(String name) { this.name = name; }

        /** Ten times the average, rounded half up: 85.5 is 855. */
        int average10() {
            int sum = 0;
            for (int s : scores) sum += s;
            int n = scores.size();
            return (sum * 10 + n / 2) / n;
        }

        String line() {
            int a = average10();
            return name + " avg " + a / 10 + "." + a % 10 + " best " + Collections.max(scores) + " n " + scores.size();
        }
    }

    static final class Gradebook {
        final Map<String, Student> students = new HashMap<>();

        void add(String name, String text) throws GradeException {
            if (!text.matches("\\\\d+") || text.length() > 3 || Integer.parseInt(text) > 100) {
                throw new GradeException("bad score " + text);
            }
            students.computeIfAbsent(name, Student::new).scores.add(Integer.parseInt(text));
        }

        void remove(String name) throws GradeException {
            if (students.remove(name) == null) throw new GradeException("no student " + name);
        }

        List<Student> ranking() {
            List<Student> all = new ArrayList<>(students.values());
            all.sort(Comparator.comparingInt((Student s) -> -s.average10()).thenComparing(s -> s.name));
            return all;
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Gradebook book, String[] words) throws GradeException {
        String command = words[0];
        int args = words.length - 1;
        switch (command) {
            case "add" -> {
                if (args != 2) throw new GradeException("usage: add <name> <score>");
                book.add(words[1], words[2]);
                return List.of();
            }
            case "remove" -> {
                if (args != 1) throw new GradeException("usage: remove <name>");
                book.remove(words[1]);
                return List.of("removed " + words[1]);
            }
            case "top" -> {
                if (args != 1) throw new GradeException("usage: top <k>");
                if (!words[1].matches("\\\\d+") || words[1].length() > 9 || Integer.parseInt(words[1]) < 1) {
                    throw new GradeException("bad number " + words[1]);
                }
                List<Student> ranked = book.ranking();
                if (ranked.isEmpty()) return List.of("(no students)");
                List<String> names = new ArrayList<>();
                for (Student s : ranked.subList(0, Math.min(Integer.parseInt(words[1]), ranked.size()))) names.add(s.name);
                return List.of("top: " + String.join(", ", names));
            }
            case "report" -> {
                List<Student> ranked = book.ranking();
                if (ranked.isEmpty()) return List.of("(no students)");
                List<String> lines = new ArrayList<>();
                for (Student s : ranked) lines.add(s.line());
                return lines;
            }
            default -> throw new GradeException("unknown command " + command);
        }
    }

    public static void main(String[] args) throws IOException {
        Gradebook book = new Gradebook();
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(book, line.split("\\\\s+"))) System.out.println(out);
            } catch (GradeException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("students " + book.students.size());
    }
}
''')

S['rust'] = ('''
use std::collections::HashMap;
use std::io::{self, BufRead};

struct Student {
    name: String,
    scores: Vec<u32>,
}

impl Student {
    /// Ten times the average, rounded half up: 85.5 is 855.
    fn average10(&self) -> u32 {
        @TODO@
        0
    }

    fn line(&self) -> String {
        @TODO@
        self.name.clone()
    }
}

#[derive(Default)]
struct Gradebook {
    students: HashMap<String, Student>,
}

impl Gradebook {
    fn add(&mut self, name: &str, text: &str) -> Result<(), String> {
        @TODO@
        Ok(())
    }

    fn remove(&mut self, name: &str) -> Result<(), String> {
        @TODO@
        Ok(())
    }

    fn ranking(&self) -> Vec<&Student> {
        @TODO@
        Vec::new()
    }
}

/// Carries out one command and returns the lines to print, or the error message.
fn run(book: &mut Gradebook, words: &[&str]) -> Result<Vec<String>, String> {
    @TODO@
    Ok(Vec::new())
}

fn main() {
    let mut book = Gradebook::default();
    for raw in io::stdin().lock().lines() {
        let raw = raw.unwrap();
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut book, &words) {
            Ok(lines) => lines.iter().for_each(|l| println!("{l}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("students {}", book.students.len());
}
''', '''
use std::collections::HashMap;
use std::io::{self, BufRead};

struct Student {
    name: String,
    scores: Vec<u32>,
}

impl Student {
    /// Ten times the average, rounded half up: 85.5 is 855.
    fn average10(&self) -> u32 {
        let n = self.scores.len() as u32;
        (self.scores.iter().sum::<u32>() * 10 + n / 2) / n
    }

    fn line(&self) -> String {
        let a = self.average10();
        let best = self.scores.iter().max().unwrap();
        format!("{} avg {}.{} best {} n {}", self.name, a / 10, a % 10, best, self.scores.len())
    }
}

#[derive(Default)]
struct Gradebook {
    students: HashMap<String, Student>,
}

fn whole(text: &str) -> Option<u32> {
    if text.is_empty() || !text.chars().all(|c| c.is_ascii_digit()) {
        return None;
    }
    text.parse().ok()
}

impl Gradebook {
    fn add(&mut self, name: &str, text: &str) -> Result<(), String> {
        let score = whole(text).filter(|s| *s <= 100).ok_or(format!("bad score {text}"))?;
        self.students
            .entry(name.to_string())
            .or_insert_with(|| Student { name: name.to_string(), scores: Vec::new() })
            .scores
            .push(score);
        Ok(())
    }

    fn remove(&mut self, name: &str) -> Result<(), String> {
        self.students.remove(name).map(|_| ()).ok_or(format!("no student {name}"))
    }

    fn ranking(&self) -> Vec<&Student> {
        let mut all: Vec<&Student> = self.students.values().collect();
        all.sort_by(|a, b| b.average10().cmp(&a.average10()).then_with(|| a.name.cmp(&b.name)));
        all
    }
}

/// Carries out one command and returns the lines to print, or the error message.
fn run(book: &mut Gradebook, words: &[&str]) -> Result<Vec<String>, String> {
    match (words[0], &words[1..]) {
        ("add", [name, score]) => book.add(name, score).map(|_| Vec::new()),
        ("add", _) => Err("usage: add <name> <score>".to_string()),
        ("remove", [name]) => book.remove(name).map(|_| vec![format!("removed {name}")]),
        ("remove", _) => Err("usage: remove <name>".to_string()),
        ("top", [k]) => {
            let k = whole(k).filter(|k| *k >= 1).ok_or(format!("bad number {k}"))?;
            let names: Vec<&str> = book.ranking().iter().take(k as usize).map(|s| s.name.as_str()).collect();
            Ok(if names.is_empty() { vec!["(no students)".to_string()] } else { vec![format!("top: {}", names.join(", "))] })
        }
        ("top", _) => Err("usage: top <k>".to_string()),
        ("report", _) => {
            let lines: Vec<String> = book.ranking().iter().map(|s| s.line()).collect();
            Ok(if lines.is_empty() { vec!["(no students)".to_string()] } else { lines })
        }
        (command, _) => Err(format!("unknown command {command}")),
    }
}

fn main() {
    let mut book = Gradebook::default();
    for raw in io::stdin().lock().lines() {
        let raw = raw.unwrap();
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut book, &words) {
            Ok(lines) => lines.iter().for_each(|l| println!("{l}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("students {}", book.students.len());
}
''')

S['c'] = ('''
#include <stdio.h>
#include <string.h>

enum { MAX_STUDENTS = 50, MAX_SCORES = 100, NAME_SIZE = 32 };

typedef struct {
    char name[NAME_SIZE];
    int scores[MAX_SCORES];
    int count;
} Student;

typedef struct {
    Student items[MAX_STUDENTS];
    int count;
} Gradebook;

static char message[128]; /* the text of the last error */

/* Ten times the average, rounded half up: 85.5 is 855. */
static int average10(const Student *s) {
    @TODO@
    return 0;
}

/* returns NULL, or an error message */
static const char *book_add(Gradebook *b, const char *name, const char *text) {
    @TODO@
    return NULL;
}

static const char *book_remove(Gradebook *b, const char *name) {
    @TODO@
    return NULL;
}

/* carries out one command, printing its lines; returns NULL or an error message */
static const char *run(Gradebook *b, char **words, int n) {
    @TODO@
    return NULL;
}

int main(void) {
    static Gradebook book;
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *words[8];
        int n = 0;
        for (char *w = strtok(line, " \\t\\r\\n"); w && n < 8; w = strtok(NULL, " \\t\\r\\n")) {
            words[n++] = w;
        }
        if (n == 0) {
            continue;
        }
        const char *err = run(&book, words, n);
        if (err != NULL) {
            printf("error: %s\\n", err);
        }
    }
    printf("students %d\\n", book.count);
    return 0;
}
''', '''
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { MAX_STUDENTS = 50, MAX_SCORES = 100, NAME_SIZE = 32 };

typedef struct {
    char name[NAME_SIZE];
    int scores[MAX_SCORES];
    int count;
} Student;

typedef struct {
    Student items[MAX_STUDENTS];
    int count;
} Gradebook;

static char message[128]; /* the text of the last error */

/* Ten times the average, rounded half up: 85.5 is 855. */
static int average10(const Student *s) {
    int sum = 0;
    for (int i = 0; i < s->count; i++) {
        sum += s->scores[i];
    }
    return (sum * 10 + s->count / 2) / s->count;
}

static int best(const Student *s) {
    int m = s->scores[0];
    for (int i = 1; i < s->count; i++) {
        if (s->scores[i] > m) {
            m = s->scores[i];
        }
    }
    return m;
}

/* the value of a short run of digits, or -1 */
static int whole(const char *text) {
    size_t len = strlen(text);
    if (len == 0 || len > 6) {
        return -1;
    }
    for (size_t i = 0; i < len; i++) {
        if (!isdigit((unsigned char)text[i])) {
            return -1;
        }
    }
    return atoi(text);
}

static int find(const Gradebook *b, const char *name) {
    for (int i = 0; i < b->count; i++) {
        if (strcmp(b->items[i].name, name) == 0) {
            return i;
        }
    }
    return -1;
}

/* returns NULL, or an error message */
static const char *book_add(Gradebook *b, const char *name, const char *text) {
    int score = whole(text);
    if (score < 0 || score > 100) {
        snprintf(message, sizeof message, "bad score %s", text);
        return message;
    }
    int i = find(b, name);
    if (i < 0) {
        if (b->count == MAX_STUDENTS) {
            return "the gradebook is full";
        }
        i = b->count++;
        snprintf(b->items[i].name, NAME_SIZE, "%s", name);
        b->items[i].count = 0;
    }
    Student *s = &b->items[i];
    if (s->count < MAX_SCORES) {
        s->scores[s->count++] = score;
    }
    return NULL;
}

static const char *book_remove(Gradebook *b, const char *name) {
    int i = find(b, name);
    if (i < 0) {
        snprintf(message, sizeof message, "no student %s", name);
        return message;
    }
    memmove(&b->items[i], &b->items[i + 1], (size_t)(b->count - i - 1) * sizeof b->items[0]);
    b->count--;
    return NULL;
}

static int by_rank(const void *x, const void *y) {
    const Student *a = *(const Student *const *)x, *b = *(const Student *const *)y;
    int d = average10(b) - average10(a);
    return d != 0 ? d : strcmp(a->name, b->name);
}

/* fills out with the students in ranking order and returns how many */
static int ranking(Gradebook *b, Student **out) {
    for (int i = 0; i < b->count; i++) {
        out[i] = &b->items[i];
    }
    qsort(out, (size_t)b->count, sizeof out[0], by_rank);
    return b->count;
}

/* carries out one command, printing its lines; returns NULL or an error message */
static const char *run(Gradebook *b, char **words, int n) {
    const char *command = words[0];
    Student *ranked[MAX_STUDENTS];
    if (strcmp(command, "add") == 0) {
        return n == 3 ? book_add(b, words[1], words[2]) : "usage: add <name> <score>";
    }
    if (strcmp(command, "remove") == 0) {
        if (n != 2) {
            return "usage: remove <name>";
        }
        const char *err = book_remove(b, words[1]);
        if (err == NULL) {
            printf("removed %s\\n", words[1]);
        }
        return err;
    }
    if (strcmp(command, "top") == 0) {
        if (n != 2) {
            return "usage: top <k>";
        }
        int k = whole(words[1]);
        if (k < 1) {
            snprintf(message, sizeof message, "bad number %s", words[1]);
            return message;
        }
        int total = ranking(b, ranked);
        if (total == 0) {
            printf("(no students)\\n");
            return NULL;
        }
        printf("top: ");
        for (int i = 0; i < k && i < total; i++) {
            printf("%s%s", i > 0 ? ", " : "", ranked[i]->name);
        }
        printf("\\n");
        return NULL;
    }
    if (strcmp(command, "report") == 0) {
        int total = ranking(b, ranked);
        if (total == 0) {
            printf("(no students)\\n");
        }
        for (int i = 0; i < total; i++) {
            int a = average10(ranked[i]);
            printf("%s avg %d.%d best %d n %d\\n", ranked[i]->name, a / 10, a % 10, best(ranked[i]), ranked[i]->count);
        }
        return NULL;
    }
    snprintf(message, sizeof message, "unknown command %s", command);
    return message;
}

int main(void) {
    static Gradebook book;
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *words[8];
        int n = 0;
        for (char *w = strtok(line, " \\t\\r\\n"); w && n < 8; w = strtok(NULL, " \\t\\r\\n")) {
            words[n++] = w;
        }
        if (n == 0) {
            continue;
        }
        const char *err = run(&book, words, n);
        if (err != NULL) {
            printf("error: %s\\n", err);
        }
    }
    printf("students %d\\n", book.count);
    return 0;
}
''')

S['cpp'] = ('''
#include <iostream>
#include <map>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Student {
    std::string name;
    std::vector<int> scores;

    // Ten times the average, rounded half up: 85.5 is 855.
    int average10() const {
        @TODO@
        return 0;
    }

    std::string line() const {
        @TODO@
        return name;
    }
};

// Exceptions are off in this compiler, so every operation that can fail returns its error message.
using Error = std::optional<std::string>;

class Gradebook {
  public:
    Error add(const std::string &name, const std::string &text) {
        @TODO@
        return std::nullopt;
    }

    Error remove(const std::string &name) {
        @TODO@
        return std::nullopt;
    }

    std::vector<const Student *> ranking() const {
        @TODO@
        return {};
    }

    size_t size() const { return students_.size(); }

  private:
    std::map<std::string, Student> students_;
};

// Carries out one command, printing its lines; returns the error message if it fails.
Error run(Gradebook &book, const std::vector<std::string> &words) {
    @TODO@
    return std::nullopt;
}

int main() {
    Gradebook book;
    for (std::string raw; std::getline(std::cin, raw);) {
        std::istringstream in(raw);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        if (auto err = run(book, words)) {
            std::cout << "error: " << *err << '\\n';
        }
    }
    std::cout << "students " << book.size() << '\\n';
}
''', '''
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Student {
    std::string name;
    std::vector<int> scores;

    // Ten times the average, rounded half up: 85.5 is 855.
    int average10() const {
        int n = static_cast<int>(scores.size());
        return (std::accumulate(scores.begin(), scores.end(), 0) * 10 + n / 2) / n;
    }

    std::string line() const {
        int a = average10();
        return name + " avg " + std::to_string(a / 10) + "." + std::to_string(a % 10) + " best " +
               std::to_string(*std::max_element(scores.begin(), scores.end())) + " n " + std::to_string(scores.size());
    }
};

// Exceptions are off in this compiler, so every operation that can fail returns its error message.
using Error = std::optional<std::string>;

// the value of a short run of digits, or -1
int whole(const std::string &text) {
    if (text.empty() || text.size() > 6 || !std::all_of(text.begin(), text.end(), [](unsigned char c) { return std::isdigit(c); })) {
        return -1;
    }
    return std::stoi(text);
}

class Gradebook {
  public:
    Error add(const std::string &name, const std::string &text) {
        int score = whole(text);
        if (score < 0 || score > 100) {
            return "bad score " + text;
        }
        auto [it, added] = students_.try_emplace(name, Student{name, {}});
        it->second.scores.push_back(score);
        return std::nullopt;
    }

    Error remove(const std::string &name) {
        if (students_.erase(name) == 0) {
            return "no student " + name;
        }
        return std::nullopt;
    }

    std::vector<const Student *> ranking() const {
        std::vector<const Student *> all;
        for (const auto &[name, s] : students_) {
            all.push_back(&s);
        }
        std::stable_sort(all.begin(), all.end(), [](const Student *a, const Student *b) { return a->average10() > b->average10(); });
        return all; // the map is sorted by name, and the stable sort keeps that order for equal averages
    }

    size_t size() const { return students_.size(); }

  private:
    std::map<std::string, Student> students_;
};

// Carries out one command, printing its lines; returns the error message if it fails.
Error run(Gradebook &book, const std::vector<std::string> &words) {
    const std::string &command = words[0];
    size_t args = words.size() - 1;
    if (command == "add") {
        return args == 2 ? book.add(words[1], words[2]) : Error("usage: add <name> <score>");
    }
    if (command == "remove") {
        if (args != 1) {
            return "usage: remove <name>";
        }
        if (auto err = book.remove(words[1])) {
            return err;
        }
        std::cout << "removed " << words[1] << '\\n';
        return std::nullopt;
    }
    if (command == "top") {
        if (args != 1) {
            return "usage: top <k>";
        }
        int k = whole(words[1]);
        if (k < 1) {
            return "bad number " + words[1];
        }
        auto ranked = book.ranking();
        if (ranked.empty()) {
            std::cout << "(no students)\\n";
            return std::nullopt;
        }
        std::cout << "top: ";
        for (size_t i = 0; i < ranked.size() && i < static_cast<size_t>(k); ++i) {
            std::cout << (i > 0 ? ", " : "") << ranked[i]->name;
        }
        std::cout << '\\n';
        return std::nullopt;
    }
    if (command == "report") {
        auto ranked = book.ranking();
        if (ranked.empty()) {
            std::cout << "(no students)\\n";
        }
        for (const Student *s : ranked) {
            std::cout << s->line() << '\\n';
        }
        return std::nullopt;
    }
    return "unknown command " + command;
}

int main() {
    Gradebook book;
    for (std::string raw; std::getline(std::cin, raw);) {
        std::istringstream in(raw);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        if (auto err = run(book, words)) {
            std::cout << "error: " << *err << '\\n';
        }
    }
    std::cout << "students " << book.size() << '\\n';
}
''')

S['csharp'] = ('''
var book = new Gradebook();
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string[] words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
    if (words.Length == 0)
        continue;
    try
    {
        foreach (string line in Commands.Run(book, words))
            Console.WriteLine(line);
    }
    catch (GradeException e)
    {
        Console.WriteLine($"error: {e.Message}");
    }
}
Console.WriteLine($"students {book.Count}");

class GradeException(string message) : Exception(message);

class Student(string name)
{
    public string Name { get; } = name;
    public List<int> Scores { get; } = new();

    // Ten times the average, rounded half up: 85.5 is 855.
    public int Average10()
    {
        @TODO@
        return 0;
    }

    public string Line()
    {
        @TODO@
        return Name;
    }
}

class Gradebook
{
    private readonly Dictionary<string, Student> _students = new();
    public int Count => _students.Count;

    public void Add(string name, string text)
    {
        @TODO@
    }

    public void Remove(string name)
    {
        @TODO@
    }

    public List<Student> Ranking()
    {
        @TODO@
        return new();
    }
}

static class Commands
{
    // Carries out one command and returns the lines to print.
    public static List<string> Run(Gradebook book, string[] words)
    {
        @TODO@
        return new();
    }
}
''', '''
var book = new Gradebook();
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string[] words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
    if (words.Length == 0)
        continue;
    try
    {
        foreach (string line in Commands.Run(book, words))
            Console.WriteLine(line);
    }
    catch (GradeException e)
    {
        Console.WriteLine($"error: {e.Message}");
    }
}
Console.WriteLine($"students {book.Count}");

class GradeException(string message) : Exception(message);

class Student(string name)
{
    public string Name { get; } = name;
    public List<int> Scores { get; } = new();

    // Ten times the average, rounded half up: 85.5 is 855.
    public int Average10() => (Scores.Sum() * 10 + Scores.Count / 2) / Scores.Count;

    public string Line()
    {
        int a = Average10();
        return $"{Name} avg {a / 10}.{a % 10} best {Scores.Max()} n {Scores.Count}";
    }
}

class Gradebook
{
    private readonly Dictionary<string, Student> _students = new();
    public int Count => _students.Count;

    // the value of a short run of digits, or -1
    public static int Whole(string text) =>
        text.Length is > 0 and <= 6 && text.All(char.IsAsciiDigit) ? int.Parse(text) : -1;

    public void Add(string name, string text)
    {
        int score = Whole(text);
        if (score is < 0 or > 100)
            throw new GradeException($"bad score {text}");
        if (!_students.TryGetValue(name, out var student))
            _students[name] = student = new Student(name);
        student.Scores.Add(score);
    }

    public void Remove(string name)
    {
        if (!_students.Remove(name))
            throw new GradeException($"no student {name}");
    }

    public List<Student> Ranking() =>
        _students.Values.OrderByDescending(s => s.Average10()).ThenBy(s => s.Name, StringComparer.Ordinal).ToList();
}

static class Commands
{
    // Carries out one command and returns the lines to print.
    public static List<string> Run(Gradebook book, string[] words)
    {
        string command = words[0];
        int args = words.Length - 1;
        switch (command)
        {
            case "add":
                if (args != 2)
                    throw new GradeException("usage: add <name> <score>");
                book.Add(words[1], words[2]);
                return [];
            case "remove":
                if (args != 1)
                    throw new GradeException("usage: remove <name>");
                book.Remove(words[1]);
                return [$"removed {words[1]}"];
            case "top":
            {
                if (args != 1)
                    throw new GradeException("usage: top <k>");
                int k = Gradebook.Whole(words[1]);
                if (k < 1)
                    throw new GradeException($"bad number {words[1]}");
                var names = book.Ranking().Take(k).Select(s => s.Name).ToList();
                return names.Count == 0 ? ["(no students)"] : [$"top: {string.Join(", ", names)}"];
            }
            case "report":
            {
                var lines = book.Ranking().Select(s => s.Line()).ToList();
                return lines.Count == 0 ? ["(no students)"] : lines;
            }
            default:
                throw new GradeException($"unknown command {command}");
        }
    }
}
''')

S['kotlin'] = ('''
class GradeException(message: String) : Exception(message)

class Student(val name: String) {
    val scores = mutableListOf<Int>()

    /** Ten times the average, rounded half up: 85.5 is 855. */
    fun average10(): Int {
        @TODO@
        return 0
    }

    fun line(): String {
        @TODO@
        return name
    }
}

class Gradebook {
    val students = mutableMapOf<String, Student>()

    fun add(name: String, text: String) {
        @TODO@
    }

    fun remove(name: String) {
        @TODO@
    }

    fun ranking(): List<Student> {
        @TODO@
        return emptyList()
    }
}

/** Carries out one command and returns the lines to print. */
fun run(book: Gradebook, words: List<String>): List<String> {
    @TODO@
    return emptyList()
}

fun main() {
    val book = Gradebook()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(book, words).forEach(::println)
        } catch (e: GradeException) {
            println("error: ${e.message}")
        }
    }
    println("students ${book.students.size}")
}
''', '''
class GradeException(message: String) : Exception(message)

class Student(val name: String) {
    val scores = mutableListOf<Int>()

    /** Ten times the average, rounded half up: 85.5 is 855. */
    fun average10(): Int = (scores.sum() * 10 + scores.size / 2) / scores.size

    fun line(): String {
        val a = average10()
        return "$name avg ${a / 10}.${a % 10} best ${scores.max()} n ${scores.size}"
    }
}

/** The value of a short run of digits, or null. */
fun whole(text: String): Int? = if (text.length in 1..6 && text.all { it.isDigit() }) text.toInt() else null

class Gradebook {
    val students = mutableMapOf<String, Student>()

    fun add(name: String, text: String) {
        val score = whole(text)?.takeIf { it <= 100 } ?: throw GradeException("bad score $text")
        students.getOrPut(name) { Student(name) }.scores += score
    }

    fun remove(name: String) {
        students.remove(name) ?: throw GradeException("no student $name")
    }

    fun ranking(): List<Student> = students.values.sortedWith(compareBy({ -it.average10() }, { it.name }))
}

/** Carries out one command and returns the lines to print. */
fun run(book: Gradebook, words: List<String>): List<String> {
    val command = words[0]
    val args = words.drop(1)
    return when (command) {
        "add" -> {
            if (args.size != 2) throw GradeException("usage: add <name> <score>")
            book.add(args[0], args[1])
            emptyList()
        }
        "remove" -> {
            if (args.size != 1) throw GradeException("usage: remove <name>")
            book.remove(args[0])
            listOf("removed ${args[0]}")
        }
        "top" -> {
            if (args.size != 1) throw GradeException("usage: top <k>")
            val k = whole(args[0])?.takeIf { it >= 1 } ?: throw GradeException("bad number ${args[0]}")
            val names = book.ranking().take(k).map { it.name }
            if (names.isEmpty()) listOf("(no students)") else listOf("top: ${names.joinToString(", ")}")
        }
        "report" -> book.ranking().map { it.line() }.ifEmpty { listOf("(no students)") }
        else -> throw GradeException("unknown command $command")
    }
}

fun main() {
    val book = Gradebook()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(book, words).forEach(::println)
        } catch (e: GradeException) {
            println("error: ${e.message}")
        }
    }
    println("students ${book.students.size}")
}
''')

S['php'] = ('''
<?php
declare(strict_types=1);

final class GradeError extends RuntimeException {}

final class Student
{
    /** @var list<int> */
    public array $scores = [];

    public function __construct(public readonly string $name) {}

    /** Ten times the average, rounded half up: 85.5 is 855. */
    public function average10(): int
    {
        @TODO@
        return 0;
    }

    public function line(): string
    {
        @TODO@
        return $this->name;
    }
}

final class Gradebook
{
    /** @var array<string, Student> */
    public array $students = [];

    public function add(string $name, string $text): void
    {
        @TODO@
    }

    public function remove(string $name): void
    {
        @TODO@
    }

    /** @return list<Student> */
    public function ranking(): array
    {
        @TODO@
        return [];
    }
}

/** Carries out one command and returns the lines to print. */
function run(Gradebook $book, array $words): array
{
    @TODO@
    return [];
}

$book = new Gradebook();
while (($raw = fgets(STDIN)) !== false) {
    $words = preg_split('/\\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if ($words === []) {
        continue;
    }
    try {
        foreach (run($book, $words) as $line) {
            echo $line, "\\n";
        }
    } catch (GradeError $e) {
        echo 'error: ', $e->getMessage(), "\\n";
    }
}
echo 'students ', count($book->students), "\\n";
''', '''
<?php
declare(strict_types=1);

final class GradeError extends RuntimeException {}

final class Student
{
    /** @var list<int> */
    public array $scores = [];

    public function __construct(public readonly string $name) {}

    /** Ten times the average, rounded half up: 85.5 is 855. */
    public function average10(): int
    {
        $n = count($this->scores);
        return intdiv(array_sum($this->scores) * 10 + intdiv($n, 2), $n);
    }

    public function line(): string
    {
        $a = $this->average10();
        return sprintf('%s avg %d.%d best %d n %d', $this->name, intdiv($a, 10), $a % 10, max($this->scores), count($this->scores));
    }
}

/** The value of a short run of digits, or null. */
function whole(string $text): ?int
{
    return strlen($text) <= 6 && ctype_digit($text) ? (int) $text : null;
}

final class Gradebook
{
    /** @var array<string, Student> */
    public array $students = [];

    public function add(string $name, string $text): void
    {
        $score = whole($text);
        if ($score === null || $score > 100) {
            throw new GradeError("bad score $text");
        }
        $this->students[$name] ??= new Student($name);
        $this->students[$name]->scores[] = $score;
    }

    public function remove(string $name): void
    {
        if (!isset($this->students[$name])) {
            throw new GradeError("no student $name");
        }
        unset($this->students[$name]);
    }

    /** @return list<Student> */
    public function ranking(): array
    {
        $all = array_values($this->students);
        usort($all, fn(Student $a, Student $b) => [$b->average10(), $a->name] <=> [$a->average10(), $b->name]);
        return $all;
    }
}

/** Carries out one command and returns the lines to print. */
function run(Gradebook $book, array $words): array
{
    [$command, $args] = [$words[0], array_slice($words, 1)];
    switch ($command) {
        case 'add':
            if (count($args) !== 2) {
                throw new GradeError('usage: add <name> <score>');
            }
            $book->add($args[0], $args[1]);
            return [];
        case 'remove':
            if (count($args) !== 1) {
                throw new GradeError('usage: remove <name>');
            }
            $book->remove($args[0]);
            return ["removed {$args[0]}"];
        case 'top':
            if (count($args) !== 1) {
                throw new GradeError('usage: top <k>');
            }
            $k = whole($args[0]);
            if ($k === null || $k < 1) {
                throw new GradeError("bad number {$args[0]}");
            }
            $names = array_map(fn(Student $s) => $s->name, array_slice($book->ranking(), 0, $k));
            return $names === [] ? ['(no students)'] : ['top: ' . implode(', ', $names)];
        case 'report':
            $lines = array_map(fn(Student $s) => $s->line(), $book->ranking());
            return $lines === [] ? ['(no students)'] : $lines;
        default:
            throw new GradeError("unknown command $command");
    }
}

$book = new Gradebook();
while (($raw = fgets(STDIN)) !== false) {
    $words = preg_split('/\\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if ($words === []) {
        continue;
    }
    try {
        foreach (run($book, $words) as $line) {
            echo $line, "\\n";
        }
    } catch (GradeError $e) {
        echo 'error: ', $e->getMessage(), "\\n";
    }
}
echo 'students ', count($book->students), "\\n";
''')

S['ruby'] = ('''
class GradeError < StandardError; end

class Student
  attr_reader :name, :scores

  def initialize(name)
    @name = name
    @scores = []
  end

  # Ten times the average, rounded half up: 85.5 is 855.
  def average10
    @TODO@
    0
  end

  def line
    @TODO@
    name
  end
end

class Gradebook
  attr_reader :students

  def initialize
    @students = {}
  end

  def add(name, text)
    @TODO@
  end

  def remove(name)
    @TODO@
  end

  def ranking
    @TODO@
    []
  end
end

# Carries out one command and returns the lines to print.
def run(book, words)
  @TODO@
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
''', '''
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
def whole(text) = text.match?(/\\A\\d{1,6}\\z/) ? text.to_i : nil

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
''')
