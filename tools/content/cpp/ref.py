import sys, subprocess, tempfile, textwrap
sys.path.insert(0, 'tools/content')
from cutil import CF
R = {}
def X(s): return CF(s, 'cpp')
def M(body, inc='#include <iostream>', top=''):
    body = '\n'.join(('    ' + l) if l else '' for l in textwrap.dedent(body).strip('\n').split('\n'))
    parts = [inc]
    if top: parts.append(textwrap.dedent(top).strip('\n'))
    parts.append('int main() {\n' + body + '\n}')
    return X('\n\n'.join(parts))

R['hello'] = M('std::cout << "hello what can we build now?\\n";')
R['comment'] = X(r'''
#include <iostream>

/* A block comment can span lines;
   it often documents a function. */
int area(int w, int h) {
    return w * h; // a line comment runs to the end of the line
}

int main() {
    std::cout << area(2, 3) << '\n';
}
''')
R['variable'] = M('''
int count = 3;
count += 1;
std::string name = "Sari";
auto price = 12500.0; // deduced as double
std::cout << count << ' ' << name << ' ' << price << '\\n';
''', inc='#include <iostream>\n#include <string>')
R['constant'] = M('''
const int limit = 5; // cannot change
std::cout << MAX_USERS << ' ' << TAX_RATE << ' ' << limit << '\\n';
''', top='''
constexpr int MAX_USERS = 100; // known at compile time
constexpr double TAX_RATE = 0.11;
''')
R['types'] = M('''
int age = 25;              // also long, long long, unsigned
double price = 4.5;        // also float
bool ok = true;
char initial = 'S';
std::string name = "Sari";
std::int64_t big = 8'100'000'000;
std::cout << age << ' ' << price << ' ' << ok << ' ' << initial << ' ' << name << ' ' << big << '\\n';
''', inc='#include <cstdint>\n#include <iostream>\n#include <string>')
R['convert'] = M('''
int n = std::stoi("42");          // std::from_chars avoids exceptions
double x = std::stod("3.5");
std::string s = std::to_string(99);
int whole = static_cast<int>(7.9);  // truncates
std::cout << n + 1 << ' ' << x * 2 << ' ' << s << "! " << whole << ' ' << std::round(7.9) << '\\n';
''', inc='#include <cmath>\n#include <iostream>\n#include <string>')
R['arithmetic'] = M('''
std::cout << 7 + 2 << ' ' << 7 - 2 << ' ' << 7 * 2 << '\\n';
std::cout << 7 / 2 << ' ' << 7 % 2 << ' ' << 7 / 2.0 << ' ' << std::pow(2, 10) << '\\n';
''', inc='#include <cmath>\n#include <iostream>')
R['logic'] = M('''
int a = 5, b = 9;
std::cout << std::boolalpha << (a < b) << ' ' << (a == b) << ' ' << (a != b) << '\\n';
std::cout << (a > 0 && b > 0) << ' ' << (a > 6 || b > 6) << ' ' << !(a > b) << '\\n';
''')
R['format'] = M('''
std::string name = "tea";
double price = 4.5;
int qty = 3;
std::cout << std::format("{:<6}|{:>4}|{:8.2f}|{:03}\\n", name, qty, price * qty, qty);
std::string line = std::format("{} x{}", name, qty);
std::cout << line << ' ' << std::format("{:x}", 255) << '\\n';
''', inc='#include <format>\n#include <iostream>\n#include <string>')
R['string-ops'] = M('''
std::string s = "Hello, World";
std::cout << s.size() << ' ' << s.substr(7) << ' ' << s.find("World") << '\\n';
std::cout << s.starts_with("Hell") << ' ' << (s.find("xyz") == std::string::npos) << '\\n';
std::string upper = s;
for (char& c : upper) {
    c = static_cast<char>(std::toupper(static_cast<unsigned char>(c)));
}
std::cout << upper << ' ' << (s + "!") << '\\n';
''', inc='#include <cctype>\n#include <iostream>\n#include <string>')
R['read-line'] = M('''
std::string line;
if (std::getline(std::cin, line)) {
    std::cout << "hello " << line << '\\n';
}
int n;
while (std::cin >> n) { // the rest, number by number
    std::cout << "got " << n << '\\n';
}
''', inc='#include <iostream>\n#include <string>')
R['if'] = M('''
int score = 72;
if (score >= 85) {
    std::cout << "A\\n";
} else if (score >= 70) {
    std::cout << "B\\n";
} else {
    std::cout << "C\\n";
}
std::string label = score >= 60 ? "pass" : "fail";
std::cout << label << '\\n';
''', inc='#include <iostream>\n#include <string>')
R['match'] = M('''
Command c = Command::Stop;
switch (c) {
    case Command::Start: std::cout << "starting\\n"; break;
    case Command::Stop: std::cout << "stopping\\n"; break;
    case Command::Pause: std::cout << "pausing\\n"; break;
}
''', top='enum class Command { Start, Stop, Pause };')
R['for-range'] = M('''
for (int i = 0; i < 3; ++i) {
    std::cout << i << ' '; // 0 1 2
}
for (int i = 0; i <= 10; i += 5) {
    std::cout << i << ' '; // 0 5 10
}
for (int i : std::views::iota(1, 4) | std::views::reverse) {
    std::cout << i << ' '; // 3 2 1
}
std::cout << '\\n';
''', inc='#include <iostream>\n#include <ranges>')
R['for-each'] = M('''
std::vector<std::string> fruits = {"apple", "banana", "cherry"};
for (const auto& fruit : fruits) {
    std::cout << fruit << '\\n';
}
for (std::size_t i = 0; i < fruits.size(); ++i) {
    std::cout << i << ": " << fruits[i] << '\\n';
}
''', inc='#include <iostream>\n#include <string>\n#include <vector>')
R['while'] = M('''
int n = 3;
while (n > 0) {
    std::cout << n << '\\n';
    --n;
}
int tries = 0;
do {
    ++tries;
} while (tries * tries <= 20);
std::cout << tries << '\\n';
''')
R['function'] = X(r'''
#include <algorithm>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

std::string greet(const std::string& name, const std::string& greeting = "Hello") {
    return greeting + ", " + name + "!";
}

std::pair<int, int> min_max(const std::vector<int>& v) {
    auto [lo, hi] = std::ranges::minmax(v);
    return {lo, hi};
}

int main() {
    std::cout << greet("Sari", "Hi") << ' ' << greet("Budi") << '\n';
    auto [lo, hi] = min_max({3, 9, 4});
    std::cout << lo << ' ' << hi << '\n';
}
''')
R['lambda'] = M('''
auto square = [](int x) { return x * x; };
int offset = 10;
auto shift = [offset](int x) { return x + offset; }; // captures offset
std::vector<int> nums = {3, 1, 2};
std::ranges::sort(nums, [](int a, int b) { return a > b; });
std::cout << square(5) << ' ' << shift(1) << ' ' << nums[0] << nums[1] << nums[2] << '\\n';
''', inc='#include <algorithm>\n#include <iostream>\n#include <vector>')
R['list'] = M('''
std::vector<int> nums = {3, 1, 4};
nums.push_back(1);
std::cout << nums[0] << ' ' << nums.size() << ' ' << nums.back() << '\\n';
nums.erase(nums.begin()); // remove the first
nums.insert(nums.begin(), 9);
std::cout << nums.front() << ' ' << nums.at(1) << '\\n';
''', inc='#include <iostream>\n#include <vector>')
R['list-ops'] = M('''
std::vector<int> nums = {5, 2, 8, 2};
std::ranges::sort(nums);
std::cout << nums[0] << nums[1] << nums[2] << nums[3] << ' ';
std::cout << std::accumulate(nums.begin(), nums.end(), 0) << ' ' << *std::ranges::max_element(nums) << ' '
          << std::ranges::count(nums, 2) << ' ' << (std::ranges::find(nums, 8) != nums.end()) << '\\n';
''', inc='#include <algorithm>\n#include <iostream>\n#include <numeric>\n#include <vector>')
R['map'] = M('''
std::map<std::string, int> ages = {{"Sari", 25}, {"Budi", 30}};
ages["Sari"] += 1;
std::cout << ages.at("Sari") << ' ' << ages.contains("Ana") << '\\n';
for (const auto& [name, age] : ages) { // sorted by key
    std::cout << name << ' ' << age << '\\n';
}
''', inc='#include <iostream>\n#include <map>\n#include <string>')
R['set'] = M('''
std::set<int> a = {1, 2, 3}, b = {2, 3, 4};
std::vector<int> both, all;
std::ranges::set_intersection(a, b, std::back_inserter(both));
std::ranges::set_union(a, b, std::back_inserter(all));
std::cout << both.size() << ' ' << all.size() << ' ' << a.contains(1) << '\\n';
''', inc='#include <algorithm>\n#include <iostream>\n#include <iterator>\n#include <set>\n#include <vector>')
R['class'] = X(r'''
#include <iostream>
#include <string>
#include <utility>

class Account {
public:
    explicit Account(std::string owner) : owner_(std::move(owner)) {}
    void deposit(long amount) {
        balance_ += amount;
    }
    long balance() const {
        return balance_;
    }
    const std::string& owner() const {
        return owner_;
    }

private:
    std::string owner_;
    long balance_ = 0;
};

int main() {
    Account acc("Sari");
    acc.deposit(50000);
    std::cout << acc.owner() << ' ' << acc.balance() << '\n';
}
''')
R['interface'] = X(r'''
#include <iostream>
#include <memory>
#include <vector>

class Shape {
public:
    virtual ~Shape() = default;
    virtual double area() const = 0; // pure virtual: the interface
};

class Circle : public Shape {
public:
    explicit Circle(double r) : r_(r) {}
    double area() const override {
        return 3.14159 * r_ * r_;
    }

private:
    double r_;
};

class Square : public Shape {
public:
    explicit Square(double s) : s_(s) {}
    double area() const override {
        return s_ * s_;
    }

private:
    double s_;
};

int main() {
    std::vector<std::unique_ptr<Shape>> shapes;
    shapes.push_back(std::make_unique<Circle>(1.0));
    shapes.push_back(std::make_unique<Square>(2.0));
    for (const auto& s : shapes) {
        std::cout << s->area() << '\n';
    }
}
''')
R['generic'] = X(r'''
#include <concepts>
#include <iostream>
#include <string>
#include <vector>

template <std::totally_ordered T>
T largest(const std::vector<T>& items) {
    T best = items[0];
    for (const T& item : items) {
        if (best < item) {
            best = item;
        }
    }
    return best;
}

int main() {
    std::cout << largest(std::vector<int>{3, 9, 4}) << ' ' << largest(std::vector<std::string>{"a", "z", "m"}) << '\n';
}
''')
R['error'] = X(r'''
#include <charconv>
#include <iostream>
#include <optional>
#include <string_view>

// with exceptions: try { std::stoi(text); } catch (const std::exception& e) { … }
std::optional<int> parse_int(std::string_view text) {
    int value = 0;
    auto [end, error] = std::from_chars(text.data(), text.data() + text.size(), value);
    if (error != std::errc() || end != text.data() + text.size()) {
        return std::nullopt;
    }
    return value;
}

int main() {
    if (auto n = parse_int("21")) std::cout << "ok " << *n * 2 << '\n';
    if (!parse_int("abc")) std::cout << "error: not a number\n";
}
''')
R['raise'] = X(r'''
#include <iostream>
#include <stdexcept>

// throw std::invalid_argument("…") where exceptions are enabled;
// without them, return an error value the caller must check:
enum class Status { Ok, InsufficientFunds };

[[nodiscard]] Status withdraw(long& balance, long amount) {
    if (amount > balance) {
        return Status::InsufficientFunds;
    }
    balance -= amount;
    return Status::Ok;
}

int main() {
    long balance = 100;
    std::cout << (withdraw(balance, 30) == Status::Ok) << ' ' << balance << '\n';
    std::cout << (withdraw(balance, 300) == Status::Ok) << ' ' << balance << '\n';
}
''')
R['import'] = X(r'''
#include <cmath>    // standard headers
#include <iostream>
// #include "money.hpp"   // your own headers in quotes

namespace geometry {
double area(double w, double h) {
    return w * h;
}
} // namespace geometry

int main() {
    std::cout << geometry::area(2, 3) << ' ' << std::sqrt(16.0) << '\n';
}
''')
R['file'] = M('''
{
    std::ofstream out("notes.txt");
    out << "first\\nsecond\\n";
} // closed here
std::ifstream in("notes.txt");
std::string line;
while (std::getline(in, line)) {
    std::cout << "line: " << line << '\\n';
}
''', inc='#include <fstream>\n#include <iostream>\n#include <string>')
R['json'] = X(r'''
// No JSON in the standard library; nlohmann/json is the common choice:
#include <iostream>
#include <nlohmann/json.hpp>

int main() {
    nlohmann::json data = {{"name", "Sari"}, {"tags", {"a", "b"}}, {"active", true}};
    std::string text = data.dump();
    std::cout << text << '\n';
    auto back = nlohmann::json::parse(text);
    std::cout << back["tags"][0] << '\n';
}
''')
R['map-filter'] = M('''
std::vector<int> nums = {1, 2, 3, 4, 5, 6};
for (int x : nums | std::views::filter([](int n) { return n % 2 == 0; }) | std::views::transform([](int n) { return n * n; })) {
    std::cout << x << ' '; // 4 16 36
}
std::cout << std::accumulate(nums.begin(), nums.end(), 0) << '\\n';
''', inc='#include <iostream>\n#include <numeric>\n#include <ranges>\n#include <vector>')
R['reference'] = M('''
std::vector<int> a = {1, 2, 3};
std::vector<int> b = a;  // a full copy
std::vector<int>& r = a; // another name for a
r[0] = 100;
auto p = std::make_unique<int>(5); // one owner, freed automatically
std::cout << a[0] << ' ' << b[0] << ' ' << *p << '\\n';
''', inc='#include <iostream>\n#include <memory>\n#include <vector>')
R['concurrent'] = X(r'''
#include <iostream>
#include <mutex>
#include <thread>
#include <vector>

int main() {
    long counter = 0;
    std::mutex m;
    {
        std::vector<std::jthread> workers;
        for (int i = 0; i < 3; ++i) {
            workers.emplace_back([&] {
                for (int k = 0; k < 1000; ++k) {
                    std::lock_guard lock(m);
                    ++counter;
                }
            });
        }
    } // jthreads join here
    std::cout << counter << '\n';
}
''')
R['assert'] = X(r'''
#include <cassert>
#include <iostream>

constexpr int add(int a, int b) {
    return a + b;
}

static_assert(add(2, 3) == 5); // checked by the compiler

int main() {
    assert(add(-1, 1) == 0); // checked at run time
    std::cout << "all checks pass\n";
}
''')
order = ['hello','comment','variable','constant','types','convert','arithmetic','logic','format','string-ops','read-line','if','match','for-range','for-each','while','function','lambda','list','list-ops','map','set','class','interface','generic','error','raise','import','file','json','map-filter','reference','concurrent','assert']
assert set(order) == set(R)
out = ['# C++ reference', '', 'One short, complete program per concept. The Reference page shows these side by side with other languages.', '']
for k in order:
    out += [f'## {k}', '```cpp', R[k], '```', '']
text = '\n'.join(out)
assert '—' not in text
open('content/cpp/reference.md', 'w').write(text)
for k in order:
    if k == 'json': continue
    d = tempfile.mkdtemp(); open(f'{d}/m.cpp', 'w').write(R[k])
    r = subprocess.run(['g++', '-std=c++20', '-Wall', '-Wextra', '-o', f'{d}/m', 'm.cpp', '-pthread'], cwd=d, capture_output=True, text=True)
    if r.returncode: print('COMPILE', k, r.stderr[-800:]); continue
    if 'warning' in r.stderr: print('WARN', k, r.stderr[:400])
    p = subprocess.run([f'{d}/m'], cwd=d, input='Sari\n1 2 3\n', capture_output=True, text=True)
    print('==', k, (p.stdout + p.stderr).strip().replace('\n', ' | ')[:170])
