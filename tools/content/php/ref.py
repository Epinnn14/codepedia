import json, textwrap
R = {}
def C(s): return textwrap.dedent(s).strip('\n')

R['hello'] = C('''
<?php
echo "hello what can we build now?\\n";
''')
R['comment'] = C('''
<?php
// A line comment; # also works.
/* A block comment can span lines. */

/** Doc comments describe functions for editors and tools. */
function area(int $w, int $h): int
{
    return $w * $h;
}

echo area(2, 3), "\\n";
''')
R['variable'] = C('''
<?php
$count = 3;
$count += 1;
$name = "Sari";
$price = 12500.0; // a float
echo "$count $name $price\\n";
''')
R['constant'] = C('''
<?php
const MAX_USERS = 100;
define('TAX_RATE', 0.11);

final class Limits
{
    public const MAX_ITEMS = 50;
}

echo MAX_USERS, " ", TAX_RATE, " ", Limits::MAX_ITEMS, "\\n";
''')
R['types'] = C('''
<?php
$age = 25;          // int (64-bit)
$ratio = 4.5;       // float
$ok = true;         // bool
$name = "Sari";     // string
$nothing = null;    // null
$tags = ["a", "b"]; // array
var_dump($age, $ratio, $ok, $name, $nothing);
echo get_debug_type($tags), "\\n";
''')
R['convert'] = C('''
<?php
$n = (int) "42";
$x = (float) "3.5";
$s = (string) 99;
$whole = (int) 7.9; // truncates
$checked = filter_var("4x", FILTER_VALIDATE_INT); // false instead of 4
var_dump($n + 1, $x * 2, $s . "!", $whole, round(7.9), $checked);
''')
R['arithmetic'] = C('''
<?php
echo 7 + 2, " ", 7 - 2, " ", 7 * 2, "\\n";
echo 7 / 2, " ", intdiv(7, 2), " ", 7 % 2, " ", 2 ** 10, "\\n";
''')
R['logic'] = C('''
<?php
$age = 20;
$member = false;
var_dump($age >= 18 && !$member, $age < 13 || $member, 5 === "5", 5 == "5");
$name = null;
echo $name ?? "guest", "\\n";
''')
R['format'] = C('''
<?php
$name = "Sari";
$score = 92.456;
printf("%s scored %.1f\\n", $name, $score);
printf("[%-6s] [%5d] [%03d] [%s]\\n", $name, 42, 7, number_format(1234567));
''')
R['string-ops'] = C('''
<?php
$t = trim("  Hello, World  ");
echo strtoupper($t), " ", strlen($t), " ", var_export(str_contains($t, "World"), true), " ", str_replace("World", "PHP", $t), "\\n";
echo substr($t, 0, 5), " ", implode("-", explode(", ", $t)), " ", strpos($t, "W"), "\\n";
''')
R['read-line'] = C('''
<?php
$name = readline("Your name: ");
echo "Hi, $name!\\n";
''')
R['if'] = C('''
<?php
$temp = 31;
if ($temp > 30) {
    echo "hot\\n";
} elseif ($temp > 20) {
    echo "warm\\n";
} else {
    echo "cool\\n";
}
''')
R['match'] = C('''
<?php
function describe(mixed $v): string
{
    return match (true) {
        $v === 0 => "zero",
        is_int($v) && $v < 0 => "negative",
        is_int($v) => "positive",
        $v === "" => "empty text",
        is_string($v) => "text $v",
        default => "something else",
    };
}

foreach ([0, -4, 9, "", "hi", 2.5] as $v) {
    echo describe($v), "\\n";
}
''')
R['for-range'] = C('''
<?php
for ($i = 0; $i < 5; $i++) {
    echo "$i ";
}
echo "\\n";
foreach (range(10, 1, 3) as $i) {
    echo "$i ";
}
echo "\\n";
''')
R['for-each'] = C('''
<?php
$fruits = ["apple", "mango", "salak"];
foreach ($fruits as $fruit) {
    echo "$fruit\\n";
}
foreach ($fruits as $i => $fruit) {
    echo "$i: $fruit\\n";
}
''')
R['while'] = C('''
<?php
$n = 3;
while ($n > 0) {
    echo "$n\\n";
    $n--;
}
echo "liftoff\\n";
''')
R['function'] = C('''
<?php
function greet(string $name, string $greeting = "Hello"): string
{
    return "$greeting, $name!";
}

function minMax(array $xs): array
{
    return [min($xs), max($xs)];
}

echo greet("Sari"), "\\n";
echo greet("Budi", greeting: "Hi"), "\\n";
[$lo, $hi] = minMax([3, 9, 4]);
echo "$lo $hi\\n";
''')
R['lambda'] = C('''
<?php
$square = fn(int $x): int => $x * $x;
$add = fn($a, $b) => $a + $b;
$factor = 3;
$times = fn($x) => $x * $factor; // captures $factor
$counter = function () use (&$factor) { return ++$factor; };
echo $square(5), " ", $add(2, 3), " ", $times(4), " ", $counter(), "\\n";
''')
R['list'] = C('''
<?php
$nums = [3, 1, 2];
$nums[] = 5;
array_unshift($nums, 9);
echo implode(",", $nums), " ", count($nums), " ", $nums[0], " ", $nums[count($nums) - 1], "\\n";
''')
R['list-ops'] = C('''
<?php
$nums = [5, 3, 8, 1];
sort($nums);
echo implode(",", $nums), "\\n";
$nums = array_reverse($nums);
echo implode(",", $nums), " ", var_export(in_array(3, $nums, true), true), " ", array_search(8, $nums), "\\n";
array_splice($nums, array_search(3, $nums), 1);
echo implode(",", array_slice($nums, 0, 2)), " ", array_sum($nums), "\\n";
''')
R['map'] = C('''
<?php
$ages = ['Sari' => 21, 'Budi' => 25];
$ages['Cici'] = 19;
$ages['Sari']++;
var_dump($ages['Sari'], isset($ages['Dedi']), $ages['Dedi'] ?? -1);
ksort($ages);
foreach ($ages as $name => $age) {
    echo "$name $age\\n";
}
''')
R['set'] = C('''
<?php
$a = array_fill_keys([1, 2, 3, 3], true); // keys are the members
$b = array_fill_keys([2, 3, 4], true);
var_dump(count($a), isset($a[2]));
$both = array_keys(array_intersect_key($a, $b));
$all = array_keys($a + $b);
sort($all);
echo implode(",", $both), " ", implode(",", $all), "\\n";
''')
R['class'] = C('''
<?php
final class Account
{
    private int $balance = 0;

    public function __construct(public readonly string $owner) {}

    public function deposit(int $amount): void
    {
        $this->balance += $amount;
    }

    public function __toString(): string
    {
        return "{$this->owner}: {$this->balance}";
    }
}

$account = new Account("Sari");
$account->deposit(100);
echo $account, "\\n";
''')
R['interface'] = C('''
<?php
interface Shape
{
    public function name(): string;
    public function area(): float;
}

final class Circle implements Shape
{
    public function __construct(private float $r) {}
    public function name(): string { return "circle"; }
    public function area(): float { return M_PI * $this->r ** 2; }
}

final class Square implements Shape
{
    public function __construct(private float $side) {}
    public function name(): string { return "square"; }
    public function area(): float { return $this->side ** 2; }
}

foreach ([new Circle(1), new Square(2)] as $s) {
    printf("%s %.2f\\n", $s->name(), $s->area());
}
''')
R['generic'] = C('''
<?php
/**
 * PHP has no generics; PHPStan and Psalm check these annotations.
 * @template T
 * @param list<T> $items
 * @return T|null
 */
function largest(array $items): mixed
{
    return $items === [] ? null : max($items);
}

echo largest([3, 9, 4]), " ", largest([1.5, 0.5]), " ", largest(["pear", "apple"]), "\\n";
''')
R['error'] = C('''
<?php
try {
    $n = intdiv(10, 0);
} catch (DivisionByZeroError $e) {
    echo "cannot divide: ", $e->getMessage(), "\\n";
} finally {
    echo "always runs\\n";
}
''')
R['raise'] = C('''
<?php
final class InsufficientFunds extends DomainException
{
    public function __construct(public readonly int $balance)
    {
        parent::__construct("insufficient funds");
    }
}

function withdraw(int $balance, int $amount): int
{
    if ($amount <= 0) {
        throw new InvalidArgumentException("amount must be positive");
    }
    if ($amount > $balance) {
        throw new InsufficientFunds($balance);
    }
    return $balance - $amount;
}

try {
    withdraw(50, 80);
} catch (InsufficientFunds $e) {
    echo $e->getMessage(), " ({$e->balance})\\n";
}
''')
R['import'] = C('''
<?php
// Composer installs packages and writes an autoloader:
//   composer require guzzlehttp/guzzle
// require __DIR__ . '/vendor/autoload.php';

namespace App\\Util {
    function shout(string $s): string
    {
        return strtoupper($s) . "!";
    }
}

namespace {
    use function App\\Util\\shout;

    echo shout("built"), "\\n";
}
''')
R['file'] = C('''
<?php
file_put_contents("notes.txt", "first\\n");
file_put_contents("notes.txt", "second\\n", FILE_APPEND);
$h = fopen("notes.txt", "r");
while (($line = fgets($h)) !== false) {
    echo "> ", $line;
}
fclose($h);
echo count(file("notes.txt")), "\\n";
''')
R['json'] = C('''
<?php
$user = ["name" => "Sari", "age" => 21, "roles" => ["admin"]];
$json = json_encode($user);
echo $json, "\\n";
$back = json_decode($json, true, flags: JSON_THROW_ON_ERROR);
echo $back["name"], " ", count($back["roles"]), "\\n";
''')
R['map-filter'] = C('''
<?php
$nums = [1, 2, 3, 4, 5, 6];
$evens = array_filter($nums, fn($n) => $n % 2 === 0);
$squares = array_map(fn($n) => $n * $n, $evens);
echo implode(" ", $squares), "\\n"; // 4 16 36
echo array_sum($nums), " ", array_reduce($nums, fn($c, $n) => $c * $n, 1), "\\n";
''')
R['reference'] = C('''
<?php
$a = [1, 2, 3];
$b = $a;     // arrays are copied
$b[0] = 100;
$r = &$a;    // a reference: another name for $a
$r[1] = 200;
echo implode(",", $a), " | ", implode(",", $b), "\\n";

$o1 = new ArrayObject([1]);
$o2 = $o1;   // objects share one instance
$o2[] = 2;
echo count($o1), " ", var_export($o1 === $o2, true), "\\n";
''')
R['concurrent'] = C('''
<?php
// One PHP process runs one request; many processes run side by side.
// Inside a process, generators (and Fibers) interleave work cooperatively.
function task(string $name, int $steps): Generator
{
    for ($i = 1; $i <= $steps; $i++) {
        yield "$name $i";
    }
}

$tasks = [task("a", 2), task("b", 3)];
while ($tasks) {
    foreach ($tasks as $k => $t) {
        if (!$t->valid()) {
            unset($tasks[$k]);
            continue;
        }
        echo $t->current(), "\\n";
        $t->next();
    }
}
''')
R['assert'] = C('''
<?php
function add(int $a, int $b): int
{
    return $a + $b;
}

assert(add(2, 3) === 5); // checked when zend.assertions is on
if (add(-1, 1) !== 0) {
    throw new LogicException("add is broken");
}
echo "all checks pass\\n";
// PHPUnit: $this->assertSame(5, add(2, 3));
''')

order = ['hello','comment','variable','constant','types','convert','arithmetic','logic','format','string-ops','read-line','if','match','for-range','for-each','while','function','lambda','list','list-ops','map','set','class','interface','generic','error','raise','import','file','json','map-filter','reference','concurrent','assert']
assert set(order) == set(R)
out = ['# PHP reference', '', 'One short, complete program per concept. The Reference page shows these side by side with other languages.', '']
for k in order:
    out += [f'## {k}', '```php', R[k], '```', '']
text = '\n'.join(out)
assert '—' not in text
open('content/php/reference.md', 'w').write(text)
json.dump([[k, 'php', R[k], 'Sari\n'] for k in order], open('/tmp/phpref.json', 'w'))
import subprocess, tempfile, os
for k in order:
    d = tempfile.mkdtemp(); p = os.path.join(d, 'm.php'); open(p, 'w').write(R[k])
    r = subprocess.run(['php', p], cwd=d, input='Sari\n', capture_output=True, text=True)
    print('==', k, (r.stdout + r.stderr).strip().replace('\n', ' | ')[:200])
