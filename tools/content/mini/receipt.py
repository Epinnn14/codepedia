# Beginner mini project: a shopping receipt. Starter and model solution per language.
S = {}  # lang -> (starter, solution)

S['python'] = ('''
import sys


def parse_line(line):
    """Returns (item, qty, price), or None when the line is not a valid item."""
    @TODO@
    return None


def discount(subtotal):
    @TODO@
    return 0


def main():
    lines = sys.stdin.read().splitlines()
    print(lines[0].strip().upper())
    for raw in lines[1:]:
        line = raw.strip()
        @TODO@
    print("----------")


main()
''', '''
import sys


def parse_line(line):
    """Returns (item, qty, price), or None when the line is not a valid item."""
    parts = line.split()
    if len(parts) != 3 or not parts[1].isdigit() or not parts[2].isdigit():
        return None
    qty, price = int(parts[1]), int(parts[2])
    if qty < 1:
        return None
    return parts[0], qty, price


def discount(subtotal):
    return subtotal // 10 if subtotal >= 100000 else 0


def main():
    lines = sys.stdin.read().splitlines()
    print(lines[0].strip().upper())
    items = units = subtotal = 0
    biggest = None  # (item, total) of the most expensive line so far
    for raw in lines[1:]:
        line = raw.strip()
        if not line:
            continue
        parsed = parse_line(line)
        if parsed is None:
            print(f"skipped: {line}")
            continue
        item, qty, price = parsed
        total = qty * price
        print(f"{item} x{qty} @ {price} = {total}")
        items += 1
        units += qty
        subtotal += total
        if biggest is None or total > biggest[1]:
            biggest = (item, total)
    off = discount(subtotal)
    print("----------")
    print(f"items {items}, units {units}")
    print(f"subtotal {subtotal}")
    print(f"discount {off}")
    print(f"total {subtotal - off}")
    print(f"biggest {biggest[0]} {biggest[1]}" if biggest else "biggest -")


main()
''')

S['javascript'] = ('''
function parseLine(line) {
  @TODO@
  return null;
}

function discount(subtotal) {
  @TODO@
  return 0;
}

function main() {
  console.log((prompt() ?? "").trim().toUpperCase());
  let raw;
  while ((raw = prompt()) !== null) {
    const line = raw.trim();
    @TODO@
  }
  console.log("----------");
}

main();
''', '''
/** Returns { item, qty, price }, or null when the line is not a valid item. */
function parseLine(line) {
  const parts = line.split(/\\s+/);
  if (parts.length !== 3 || !/^\\d+$/.test(parts[1]) || !/^\\d+$/.test(parts[2])) return null;
  const qty = Number(parts[1]);
  const price = Number(parts[2]);
  return qty >= 1 ? { item: parts[0], qty, price } : null;
}

function discount(subtotal) {
  return subtotal >= 100000 ? Math.floor(subtotal / 10) : 0;
}

function main() {
  console.log((prompt() ?? "").trim().toUpperCase());
  let items = 0, units = 0, subtotal = 0;
  let biggest = null;
  let raw;
  while ((raw = prompt()) !== null) {
    const line = raw.trim();
    if (!line) continue;
    const p = parseLine(line);
    if (p === null) {
      console.log(`skipped: ${line}`);
      continue;
    }
    const total = p.qty * p.price;
    console.log(`${p.item} x${p.qty} @ ${p.price} = ${total}`);
    items++;
    units += p.qty;
    subtotal += total;
    if (biggest === null || total > biggest.total) biggest = { item: p.item, total };
  }
  const off = discount(subtotal);
  console.log("----------");
  console.log(`items ${items}, units ${units}`);
  console.log(`subtotal ${subtotal}`);
  console.log(`discount ${off}`);
  console.log(`total ${subtotal - off}`);
  console.log(biggest ? `biggest ${biggest.item} ${biggest.total}` : "biggest -");
}

main();
''')

S['typescript'] = ('''
interface Line {
  item: string;
  qty: number;
  price: number;
}

function parseLine(line: string): Line | null {
  @TODO@
  return null;
}

function discount(subtotal: number): number {
  @TODO@
  return 0;
}

function main(): void {
  console.log((prompt() ?? "").trim().toUpperCase());
  let raw: string | null;
  while ((raw = prompt()) !== null) {
    const line = raw.trim();
    @TODO@
  }
  console.log("----------");
}

main();
''', '''
interface Line {
  item: string;
  qty: number;
  price: number;
}

/** The parsed line, or null when it is not a valid item. */
function parseLine(line: string): Line | null {
  const parts = line.split(/\\s+/);
  if (parts.length !== 3 || !/^\\d+$/.test(parts[1]) || !/^\\d+$/.test(parts[2])) return null;
  const qty = Number(parts[1]);
  const price = Number(parts[2]);
  return qty >= 1 ? { item: parts[0], qty, price } : null;
}

function discount(subtotal: number): number {
  return subtotal >= 100000 ? Math.floor(subtotal / 10) : 0;
}

function main(): void {
  console.log((prompt() ?? "").trim().toUpperCase());
  let items = 0;
  let units = 0;
  let subtotal = 0;
  let biggest: { item: string; total: number } | null = null;
  let raw: string | null;
  while ((raw = prompt()) !== null) {
    const line = raw.trim();
    if (!line) continue;
    const p = parseLine(line);
    if (p === null) {
      console.log(`skipped: ${line}`);
      continue;
    }
    const total = p.qty * p.price;
    console.log(`${p.item} x${p.qty} @ ${p.price} = ${total}`);
    items++;
    units += p.qty;
    subtotal += total;
    if (biggest === null || total > biggest.total) biggest = { item: p.item, total };
  }
  const off = discount(subtotal);
  console.log("----------");
  console.log(`items ${items}, units ${units}`);
  console.log(`subtotal ${subtotal}`);
  console.log(`discount ${off}`);
  console.log(`total ${subtotal - off}`);
  console.log(biggest ? `biggest ${biggest.item} ${biggest.total}` : "biggest -");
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

// parseLine returns the item, quantity and price, and false when the line is not a valid item.
func parseLine(line string) (string, int, int, bool) {
	@TODO@
	return "", 0, 0, false
}

func discount(subtotal int) int {
	@TODO@
	return 0
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	fmt.Println(strings.ToUpper(strings.TrimSpace(sc.Text())))
	for sc.Scan() {
		line := strings.TrimSpace(sc.Text())
		@TODO@
		_ = line
	}
	fmt.Println("----------")
}
''', '''
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

// parseLine returns the item, quantity and price, and false when the line is not a valid item.
func parseLine(line string) (string, int, int, bool) {
	parts := strings.Fields(line)
	if len(parts) != 3 || !digits(parts[1]) || !digits(parts[2]) {
		return "", 0, 0, false
	}
	qty, _ := strconv.Atoi(parts[1])
	price, _ := strconv.Atoi(parts[2])
	if qty < 1 {
		return "", 0, 0, false
	}
	return parts[0], qty, price, true
}

func digits(s string) bool {
	for _, r := range s {
		if r < '0' || r > '9' {
			return false
		}
	}
	return s != ""
}

func discount(subtotal int) int {
	if subtotal >= 100000 {
		return subtotal / 10
	}
	return 0
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	fmt.Println(strings.ToUpper(strings.TrimSpace(sc.Text())))
	items, units, subtotal := 0, 0, 0
	biggestItem, biggestTotal := "", -1
	for sc.Scan() {
		line := strings.TrimSpace(sc.Text())
		if line == "" {
			continue
		}
		item, qty, price, ok := parseLine(line)
		if !ok {
			fmt.Println("skipped:", line)
			continue
		}
		total := qty * price
		fmt.Printf("%s x%d @ %d = %d\\n", item, qty, price, total)
		items++
		units += qty
		subtotal += total
		if total > biggestTotal {
			biggestItem, biggestTotal = item, total
		}
	}
	off := discount(subtotal)
	fmt.Println("----------")
	fmt.Printf("items %d, units %d\\n", items, units)
	fmt.Println("subtotal", subtotal)
	fmt.Println("discount", off)
	fmt.Println("total", subtotal-off)
	if items == 0 {
		fmt.Println("biggest -")
	} else {
		fmt.Println("biggest", biggestItem, biggestTotal)
	}
}
''')

S['java'] = ('''
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class Main {
    /** One valid line of the receipt. */
    record Line(String item, int qty, int price) {}

    /** The parsed line, or null when it is not a valid item. */
    static Line parseLine(String line) {
        @TODO@
        return null;
    }

    static int discount(int subtotal) {
        @TODO@
        return 0;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        System.out.println(in.readLine().trim().toUpperCase());
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.trim();
            @TODO@
        }
        System.out.println("----------");
    }
}
''', '''
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;

public class Main {
    /** One valid line of the receipt. */
    record Line(String item, int qty, int price) {}

    /** The parsed line, or null when it is not a valid item. */
    static Line parseLine(String line) {
        String[] parts = line.split("\\\\s+");
        if (parts.length != 3 || !parts[1].matches("\\\\d+") || !parts[2].matches("\\\\d+")) return null;
        int qty = Integer.parseInt(parts[1]);
        int price = Integer.parseInt(parts[2]);
        return qty >= 1 ? new Line(parts[0], qty, price) : null;
    }

    static int discount(int subtotal) {
        return subtotal >= 100000 ? subtotal / 10 : 0;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in));
        System.out.println(in.readLine().trim().toUpperCase());
        int items = 0, units = 0, subtotal = 0;
        String biggestItem = null;
        int biggestTotal = -1;
        String raw;
        while ((raw = in.readLine()) != null) {
            String line = raw.trim();
            if (line.isEmpty()) continue;
            Line p = parseLine(line);
            if (p == null) {
                System.out.println("skipped: " + line);
                continue;
            }
            int total = p.qty() * p.price();
            System.out.println(p.item() + " x" + p.qty() + " @ " + p.price() + " = " + total);
            items++;
            units += p.qty();
            subtotal += total;
            if (total > biggestTotal) {
                biggestItem = p.item();
                biggestTotal = total;
            }
        }
        int off = discount(subtotal);
        System.out.println("----------");
        System.out.println("items " + items + ", units " + units);
        System.out.println("subtotal " + subtotal);
        System.out.println("discount " + off);
        System.out.println("total " + (subtotal - off));
        System.out.println(biggestItem == null ? "biggest -" : "biggest " + biggestItem + " " + biggestTotal);
    }
}
''')

S['rust'] = ('''
use std::io::{self, BufRead};

/// One valid line of the receipt.
struct Line {
    item: String,
    qty: u64,
    price: u64,
}

/// The parsed line, or None when it is not a valid item.
fn parse_line(line: &str) -> Option<Line> {
    @TODO@
    None
}

fn discount(subtotal: u64) -> u64 {
    @TODO@
    0
}

fn main() {
    let mut lines = io::stdin().lock().lines().map(|l| l.unwrap());
    let store = lines.next().unwrap_or_default();
    println!("{}", store.trim().to_uppercase());
    for raw in lines {
        let line = raw.trim();
        @TODO@
    }
    println!("----------");
}
''', '''
use std::io::{self, BufRead};

/// One valid line of the receipt.
struct Line {
    item: String,
    qty: u64,
    price: u64,
}

/// The parsed line, or None when it is not a valid item.
fn parse_line(line: &str) -> Option<Line> {
    let parts: Vec<&str> = line.split_whitespace().collect();
    if parts.len() != 3 || !digits(parts[1]) || !digits(parts[2]) {
        return None;
    }
    let qty: u64 = parts[1].parse().ok()?;
    let price: u64 = parts[2].parse().ok()?;
    if qty < 1 {
        return None;
    }
    Some(Line { item: parts[0].to_string(), qty, price })
}

fn digits(s: &str) -> bool {
    !s.is_empty() && s.chars().all(|c| c.is_ascii_digit())
}

fn discount(subtotal: u64) -> u64 {
    if subtotal >= 100_000 { subtotal / 10 } else { 0 }
}

fn main() {
    let mut lines = io::stdin().lock().lines().map(|l| l.unwrap());
    let store = lines.next().unwrap_or_default();
    println!("{}", store.trim().to_uppercase());
    let (mut items, mut units, mut subtotal) = (0u64, 0u64, 0u64);
    let mut biggest: Option<(String, u64)> = None;
    for raw in lines {
        let line = raw.trim();
        if line.is_empty() {
            continue;
        }
        let Some(p) = parse_line(line) else {
            println!("skipped: {line}");
            continue;
        };
        let total = p.qty * p.price;
        println!("{} x{} @ {} = {}", p.item, p.qty, p.price, total);
        items += 1;
        units += p.qty;
        subtotal += total;
        if biggest.as_ref().map_or(true, |(_, best)| total > *best) {
            biggest = Some((p.item, total));
        }
    }
    let off = discount(subtotal);
    println!("----------");
    println!("items {items}, units {units}");
    println!("subtotal {subtotal}");
    println!("discount {off}");
    println!("total {}", subtotal - off);
    match biggest {
        Some((item, total)) => println!("biggest {item} {total}"),
        None => println!("biggest -"),
    }
}
''')

S['c'] = ('''
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>

/* Fills item, qty and price and returns true when the line is a valid item. */
static bool parse_line(const char *line, char *item, long *qty, long *price) {
    @TODO@
    return false;
}

static long discount(long subtotal) {
    @TODO@
    return 0;
}

int main(void) {
    char line[256];
    if (fgets(line, sizeof line, stdin) == NULL) {
        return 0;
    }
    line[strcspn(line, "\\r\\n")] = '\\0';
    for (char *c = line; *c; c++) {
        *c = (char)toupper((unsigned char)*c);
    }
    printf("%s\\n", line);
    while (fgets(line, sizeof line, stdin) != NULL) {
        line[strcspn(line, "\\r\\n")] = '\\0';
        @TODO@
    }
    printf("----------\\n");
    return 0;
}
''', '''
#include <ctype.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static bool all_digits(const char *s) {
    if (*s == '\\0') {
        return false;
    }
    for (; *s; s++) {
        if (!isdigit((unsigned char)*s)) {
            return false;
        }
    }
    return true;
}

/* Fills item, qty and price and returns true when the line is a valid item. */
static bool parse_line(const char *line, char *item, long *qty, long *price) {
    char a[64], b[64], c[64], extra[2];
    if (sscanf(line, "%63s %63s %63s %1s", a, b, c, extra) != 3) {
        return false;
    }
    if (!all_digits(b) || !all_digits(c)) {
        return false;
    }
    *qty = atol(b);
    *price = atol(c);
    if (*qty < 1) {
        return false;
    }
    strcpy(item, a);
    return true;
}

static long discount(long subtotal) {
    return subtotal >= 100000 ? subtotal / 10 : 0;
}

/* trims spaces at both ends, in place */
static char *trim(char *s) {
    while (isspace((unsigned char)*s)) {
        s++;
    }
    char *end = s + strlen(s);
    while (end > s && isspace((unsigned char)end[-1])) {
        *--end = '\\0';
    }
    return s;
}

int main(void) {
    char buf[256];
    if (fgets(buf, sizeof buf, stdin) == NULL) {
        return 0;
    }
    char *store = trim(buf);
    for (char *c = store; *c; c++) {
        *c = (char)toupper((unsigned char)*c);
    }
    printf("%s\\n", store);
    long items = 0, units = 0, subtotal = 0, biggest_total = -1;
    char biggest_item[64] = "";
    while (fgets(buf, sizeof buf, stdin) != NULL) {
        char *line = trim(buf);
        if (*line == '\\0') {
            continue;
        }
        char item[64];
        long qty, price;
        if (!parse_line(line, item, &qty, &price)) {
            printf("skipped: %s\\n", line);
            continue;
        }
        long total = qty * price;
        printf("%s x%ld @ %ld = %ld\\n", item, qty, price, total);
        items++;
        units += qty;
        subtotal += total;
        if (total > biggest_total) {
            biggest_total = total;
            strcpy(biggest_item, item);
        }
    }
    long off = discount(subtotal);
    printf("----------\\n");
    printf("items %ld, units %ld\\n", items, units);
    printf("subtotal %ld\\n", subtotal);
    printf("discount %ld\\n", off);
    printf("total %ld\\n", subtotal - off);
    if (items == 0) {
        printf("biggest -\\n");
    } else {
        printf("biggest %s %ld\\n", biggest_item, biggest_total);
    }
    return 0;
}
''')

S['cpp'] = ('''
#include <algorithm>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>

struct Line {
    std::string item;
    long qty = 0;
    long price = 0;
};

// The parsed line, or nothing when it is not a valid item.
std::optional<Line> parse_line(const std::string &line) {
    @TODO@
    return std::nullopt;
}

long discount(long subtotal) {
    @TODO@
    return 0;
}

std::string trim(const std::string &s) {
    auto b = s.find_first_not_of(" \\t\\r");
    auto e = s.find_last_not_of(" \\t\\r");
    return b == std::string::npos ? "" : s.substr(b, e - b + 1);
}

int main() {
    std::string raw;
    std::getline(std::cin, raw);
    std::string store = trim(raw);
    std::transform(store.begin(), store.end(), store.begin(), [](unsigned char c) { return std::toupper(c); });
    std::cout << store << '\\n';
    while (std::getline(std::cin, raw)) {
        std::string line = trim(raw);
        @TODO@
    }
    std::cout << "----------\\n";
}
''', '''
#include <algorithm>
#include <iostream>
#include <optional>
#include <sstream>
#include <string>
#include <vector>

struct Line {
    std::string item;
    long qty = 0;
    long price = 0;
};

bool all_digits(const std::string &s) {
    return !s.empty() && std::all_of(s.begin(), s.end(), [](unsigned char c) { return std::isdigit(c); });
}

// The parsed line, or nothing when it is not a valid item.
std::optional<Line> parse_line(const std::string &line) {
    std::istringstream in(line);
    std::vector<std::string> parts;
    for (std::string w; in >> w;) {
        parts.push_back(w);
    }
    if (parts.size() != 3 || !all_digits(parts[1]) || !all_digits(parts[2])) {
        return std::nullopt;
    }
    Line l{parts[0], std::stol(parts[1]), std::stol(parts[2])};
    if (l.qty < 1) {
        return std::nullopt;
    }
    return l;
}

long discount(long subtotal) {
    return subtotal >= 100000 ? subtotal / 10 : 0;
}

std::string trim(const std::string &s) {
    auto b = s.find_first_not_of(" \\t\\r");
    auto e = s.find_last_not_of(" \\t\\r");
    return b == std::string::npos ? "" : s.substr(b, e - b + 1);
}

int main() {
    std::string raw;
    std::getline(std::cin, raw);
    std::string store = trim(raw);
    std::transform(store.begin(), store.end(), store.begin(), [](unsigned char c) { return std::toupper(c); });
    std::cout << store << '\\n';
    long items = 0, units = 0, subtotal = 0;
    std::optional<std::pair<std::string, long>> biggest;
    while (std::getline(std::cin, raw)) {
        std::string line = trim(raw);
        if (line.empty()) {
            continue;
        }
        auto p = parse_line(line);
        if (!p) {
            std::cout << "skipped: " << line << '\\n';
            continue;
        }
        long total = p->qty * p->price;
        std::cout << p->item << " x" << p->qty << " @ " << p->price << " = " << total << '\\n';
        items++;
        units += p->qty;
        subtotal += total;
        if (!biggest || total > biggest->second) {
            biggest = {p->item, total};
        }
    }
    long off = discount(subtotal);
    std::cout << "----------\\n";
    std::cout << "items " << items << ", units " << units << '\\n';
    std::cout << "subtotal " << subtotal << '\\n';
    std::cout << "discount " << off << '\\n';
    std::cout << "total " << subtotal - off << '\\n';
    if (biggest) {
        std::cout << "biggest " << biggest->first << ' ' << biggest->second << '\\n';
    } else {
        std::cout << "biggest -\\n";
    }
}
''')

S['csharp'] = ('''
// The parsed line, or null when it is not a valid item.
static (string Item, int Qty, int Price)? ParseLine(string line)
{
    @TODO@
    return null;
}

static int Discount(int subtotal)
{
    @TODO@
    return 0;
}

Console.WriteLine((Console.ReadLine() ?? "").Trim().ToUpperInvariant());
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string line = raw.Trim();
    @TODO@
}
Console.WriteLine("----------");
''', '''
// The parsed line, or null when it is not a valid item.
static (string Item, int Qty, int Price)? ParseLine(string line)
{
    string[] parts = line.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
    if (parts.Length != 3 || !parts[1].All(char.IsAsciiDigit) || !parts[2].All(char.IsAsciiDigit))
        return null;
    int qty = int.Parse(parts[1]);
    int price = int.Parse(parts[2]);
    return qty >= 1 ? (parts[0], qty, price) : null;
}

static int Discount(int subtotal) => subtotal >= 100000 ? subtotal / 10 : 0;

Console.WriteLine((Console.ReadLine() ?? "").Trim().ToUpperInvariant());
int items = 0, units = 0, subtotal = 0;
(string Item, int Total)? biggest = null;
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string line = raw.Trim();
    if (line.Length == 0)
        continue;
    if (ParseLine(line) is not { } p)
    {
        Console.WriteLine($"skipped: {line}");
        continue;
    }
    var (item, qty, price) = p;
    int total = qty * price;
    Console.WriteLine($"{item} x{qty} @ {price} = {total}");
    items++;
    units += qty;
    subtotal += total;
    if (biggest is null || total > biggest.Value.Total)
        biggest = (item, total);
}
int off = Discount(subtotal);
Console.WriteLine("----------");
Console.WriteLine($"items {items}, units {units}");
Console.WriteLine($"subtotal {subtotal}");
Console.WriteLine($"discount {off}");
Console.WriteLine($"total {subtotal - off}");
Console.WriteLine(biggest is { } b ? $"biggest {b.Item} {b.Total}" : "biggest -");
''')

S['kotlin'] = ('''
/** One valid line of the receipt. */
data class Line(val item: String, val qty: Int, val price: Int)

/** The parsed line, or null when it is not a valid item. */
fun parseLine(line: String): Line? {
    @TODO@
    return null
}

fun discount(subtotal: Int): Int {
    @TODO@
    return 0
}

fun main() {
    println(readln().trim().uppercase())
    for (raw in generateSequence(::readlnOrNull)) {
        val line = raw.trim()
        @TODO@
    }
    println("----------")
}
''', '''
/** One valid line of the receipt. */
data class Line(val item: String, val qty: Int, val price: Int)

val DIGITS = Regex("""\\d+""")

/** The parsed line, or null when it is not a valid item. */
fun parseLine(line: String): Line? {
    val parts = line.split(Regex("""\\s+"""))
    if (parts.size != 3 || !DIGITS.matches(parts[1]) || !DIGITS.matches(parts[2])) return null
    val qty = parts[1].toInt()
    return if (qty >= 1) Line(parts[0], qty, parts[2].toInt()) else null
}

fun discount(subtotal: Int): Int = if (subtotal >= 100_000) subtotal / 10 else 0

fun main() {
    println(readln().trim().uppercase())
    var items = 0
    var units = 0
    var subtotal = 0
    var biggest: Pair<String, Int>? = null
    for (raw in generateSequence(::readlnOrNull)) {
        val line = raw.trim()
        if (line.isEmpty()) continue
        val p = parseLine(line)
        if (p == null) {
            println("skipped: $line")
            continue
        }
        val total = p.qty * p.price
        println("${p.item} x${p.qty} @ ${p.price} = $total")
        items++
        units += p.qty
        subtotal += total
        if (biggest == null || total > biggest.second) biggest = p.item to total
    }
    val off = discount(subtotal)
    println("----------")
    println("items $items, units $units")
    println("subtotal $subtotal")
    println("discount $off")
    println("total ${subtotal - off}")
    println(biggest?.let { "biggest ${it.first} ${it.second}" } ?: "biggest -")
}
''')

S['php'] = ('''
<?php
declare(strict_types=1);

/** The parsed line as [item, qty, price], or null when it is not a valid item. */
function parseLine(string $line): ?array
{
    @TODO@
    return null;
}

function discount(int $subtotal): int
{
    @TODO@
    return 0;
}

echo strtoupper(trim((string) fgets(STDIN))), "\\n";
while (($raw = fgets(STDIN)) !== false) {
    $line = trim($raw);
    @TODO@
}
echo "----------\\n";
''', '''
<?php
declare(strict_types=1);

/** The parsed line as [item, qty, price], or null when it is not a valid item. */
function parseLine(string $line): ?array
{
    $parts = preg_split('/\\s+/', $line);
    if (count($parts) !== 3 || !ctype_digit($parts[1]) || !ctype_digit($parts[2])) {
        return null;
    }
    $qty = (int) $parts[1];
    return $qty >= 1 ? [$parts[0], $qty, (int) $parts[2]] : null;
}

function discount(int $subtotal): int
{
    return $subtotal >= 100000 ? intdiv($subtotal, 10) : 0;
}

echo strtoupper(trim((string) fgets(STDIN))), "\\n";
$items = $units = $subtotal = 0;
$biggest = null;
while (($raw = fgets(STDIN)) !== false) {
    $line = trim($raw);
    if ($line === '') {
        continue;
    }
    $parsed = parseLine($line);
    if ($parsed === null) {
        echo "skipped: $line\\n";
        continue;
    }
    [$item, $qty, $price] = $parsed;
    $total = $qty * $price;
    echo "$item x$qty @ $price = $total\\n";
    $items++;
    $units += $qty;
    $subtotal += $total;
    if ($biggest === null || $total > $biggest[1]) {
        $biggest = [$item, $total];
    }
}
$off = discount($subtotal);
echo "----------\\n";
echo "items $items, units $units\\n";
echo "subtotal $subtotal\\n";
echo "discount $off\\n";
echo "total " . ($subtotal - $off) . "\\n";
echo $biggest === null ? "biggest -\\n" : "biggest {$biggest[0]} {$biggest[1]}\\n";
''')

S['ruby'] = ('''
# The parsed line as [item, qty, price], or nil when it is not a valid item.
def parse_line(line)
  @TODO@
  nil
end

def discount(subtotal)
  @TODO@
  0
end

puts gets.to_s.strip.upcase
$stdin.each_line do |raw|
  line = raw.strip
  @TODO@
end
puts "----------"
''', '''
# The parsed line as [item, qty, price], or nil when it is not a valid item.
def parse_line(line)
  item, qty, price, *extra = line.split
  return nil unless extra.empty? && qty&.match?(/\\A\\d+\\z/) && price&.match?(/\\A\\d+\\z/)
  return nil if qty.to_i < 1

  [item, qty.to_i, price.to_i]
end

def discount(subtotal) = subtotal >= 100_000 ? subtotal / 10 : 0

puts gets.to_s.strip.upcase
items = units = subtotal = 0
biggest = nil
$stdin.each_line do |raw|
  line = raw.strip
  next if line.empty?

  parsed = parse_line(line)
  if parsed.nil?
    puts "skipped: #{line}"
    next
  end
  item, qty, price = parsed
  total = qty * price
  puts "#{item} x#{qty} @ #{price} = #{total}"
  items += 1
  units += qty
  subtotal += total
  biggest = [item, total] if biggest.nil? || total > biggest[1]
end
off = discount(subtotal)
puts "----------"
puts "items #{items}, units #{units}"
puts "subtotal #{subtotal}"
puts "discount #{off}"
puts "total #{subtotal - off}"
puts biggest ? "biggest #{biggest[0]} #{biggest[1]}" : "biggest -"
''')
