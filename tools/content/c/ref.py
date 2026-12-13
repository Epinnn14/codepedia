import sys, subprocess, tempfile, textwrap
sys.path.insert(0, 'tools/content')
from cutil import CF
R = {}
def M(body, inc='#include <stdio.h>', top=''):
    body = '\n'.join(('    ' + l) if l else '' for l in textwrap.dedent(body).strip('\n').split('\n'))
    parts = [inc]
    if top: parts.append(textwrap.dedent(top).strip('\n'))
    parts.append('int main(void) {\n' + body + '\n    return 0;\n}')
    return CF('\n\n'.join(parts))

R['hello'] = M('printf("hello what can we build now?\\n");')
R['comment'] = CF(r'''
#include <stdio.h>

/* A block comment can span lines;
   it often documents a function. */
int area(int w, int h) {
    return w * h; // a line comment runs to the end of the line
}

int main(void) {
    printf("%d\n", area(2, 3));
    return 0;
}
''')
R['variable'] = M('''
int count = 3;
count = count + 1;
const char *name = "Sari";
double price = 12500.0;
printf("%d %s %.1f\\n", count, name, price);
''')
R['constant'] = M('''
const double tax_rate = 0.11;
printf("%d %.2f %d\\n", MAX_USERS, tax_rate, DAYS_IN_WEEK);
''', top='''
#define MAX_USERS 100 // preprocessor text replacement
enum { DAYS_IN_WEEK = 7 }; // a typed integer constant
''')
R['types'] = M('''
int age = 25;         // also short, long, long long, unsigned
double price = 4.5;   // also float
bool ok = true;
char initial = 'S';
int64_t big = 8100000000; // exact width from <stdint.h>
printf("%d %.1f %d %c %lld %zu\\n", age, price, ok, initial, (long long)big, sizeof(int));
''', inc='#include <stdbool.h>\n#include <stdint.h>\n#include <stdio.h>')
R['convert'] = M('''
int n = atoi("42");
double x = strtod("3.5", NULL);
char s[16];
snprintf(s, sizeof s, "%d", 99);
int whole = (int)7.9; // a cast truncates
printf("%d %.1f %s! %d %.0f\\n", n + 1, x * 2, s, whole, round(7.9));
''', inc='#include <math.h>\n#include <stdio.h>\n#include <stdlib.h>')
R['arithmetic'] = M('''
printf("%d %d %d\\n", 7 + 2, 7 - 2, 7 * 2);
printf("%d %d %.1f %.0f\\n", 7 / 2, 7 % 2, 7 / 2.0, pow(2, 10));
''', inc='#include <math.h>\n#include <stdio.h>')
R['logic'] = M('''
int a = 5, b = 9;
printf("%d %d %d\\n", a < b, a == b, a != b);
printf("%d %d %d\\n", a > 0 && b > 0, a > 6 || b > 6, !(a > b));
''')
R['format'] = M('''
const char *name = "tea";
double price = 4.5;
int qty = 3;
printf("%-6s|%4d|%8.2f|%03d\\n", name, qty, price * qty, qty);
char line[32];
snprintf(line, sizeof line, "%s x%d", name, qty);
printf("%s %x %e\\n", line, 255, 1234.5);
''')
R['string-ops'] = M('''
char s[] = "Hello, World";
printf("%zu %d %s\\n", strlen(s), strcmp(s, "Hello") > 0, strstr(s, "World"));
char *comma = strchr(s, ',');
printf("comma at %td\\n", comma - s);
for (char *p = s; *p; p++) {
    *p = (char)toupper((unsigned char)*p);
}
printf("%s\\n", s);
''', inc='#include <ctype.h>\n#include <stdio.h>\n#include <string.h>')
R['read-line'] = M('''
char line[100];
if (fgets(line, sizeof line, stdin) != NULL) {
    line[strcspn(line, "\\n")] = '\\0'; // drop the newline
    printf("hello %s\\n", line);
}
int n;
while (scanf("%d", &n) == 1) { // the rest, number by number
    printf("got %d\\n", n);
}
''', inc='#include <stdio.h>\n#include <string.h>')
R['if'] = M('''
int score = 72;
if (score >= 85) {
    printf("A\\n");
} else if (score >= 70) {
    printf("B\\n");
} else {
    printf("C\\n");
}
const char *label = score >= 60 ? "pass" : "fail";
printf("%s\\n", label);
''')
R['match'] = M('''
char command = 's';
switch (command) {
    case 'g':
    case 'r':
        printf("starting\\n");
        break;
    case 's':
        printf("stopping\\n");
        break;
    default:
        printf("unknown %c\\n", command);
}
''')
R['for-range'] = M('''
for (int i = 0; i < 3; i++) {
    printf("%d ", i); // 0 1 2
}
for (int i = 0; i <= 10; i += 5) {
    printf("%d ", i); // 0 5 10
}
for (int i = 3; i >= 1; i--) {
    printf("%d ", i); // 3 2 1
}
printf("\\n");
''')
R['for-each'] = M('''
const char *fruits[] = {"apple", "banana", "cherry"};
size_t n = sizeof fruits / sizeof fruits[0];
for (size_t i = 0; i < n; i++) {
    printf("%zu: %s\\n", i, fruits[i]);
}
''')
R['while'] = M('''
int n = 3;
while (n > 0) {
    printf("%d\\n", n);
    n--;
}
int tries = 0;
do {
    tries++;
} while (tries * tries <= 20);
printf("%d\\n", tries);
''')
R['function'] = CF(r'''
#include <stdio.h>

void greet(const char *name, const char *greeting) {
    printf("%s, %s!\n", greeting, name);
}

void min_max(const int *values, size_t n, int *lo, int *hi) {
    *lo = *hi = values[0];
    for (size_t i = 1; i < n; i++) {
        if (values[i] < *lo) *lo = values[i];
        if (values[i] > *hi) *hi = values[i];
    }
}

int main(void) {
    greet("Sari", "Hi");
    int data[] = {3, 9, 4}, lo, hi;
    min_max(data, 3, &lo, &hi); // two results through pointers
    printf("%d %d\n", lo, hi);
    return 0;
}
''')
R['lambda'] = CF(r'''
#include <stdio.h>
#include <stdlib.h>

/* C has no lambdas: pass a named function through a function pointer */
int square(int x) {
    return x * x;
}

int descending(const void *a, const void *b) {
    return *(const int *)b - *(const int *)a;
}

int main(void) {
    int (*f)(int) = square;
    int nums[] = {3, 1, 2};
    qsort(nums, 3, sizeof nums[0], descending);
    printf("%d %d %d %d\n", f(5), nums[0], nums[1], nums[2]);
    return 0;
}
''')
R['list'] = M('''
int nums[10] = {3, 1, 4}; // fixed capacity
size_t len = 3;
nums[len++] = 1;          // "append"
printf("%d %zu %d\\n", nums[0], len, nums[len - 1]);
int *grow = malloc(len * sizeof *grow); // a heap array can grow
int *bigger = realloc(grow, 2 * len * sizeof *grow);
if (bigger != NULL) {
    grow = bigger;
}
free(grow);
''', inc='#include <stdio.h>\n#include <stdlib.h>')
R['list-ops'] = M('''
int nums[] = {5, 2, 8, 2};
size_t n = sizeof nums / sizeof nums[0];
qsort(nums, n, sizeof nums[0], cmp_int);
int total = 0, max = nums[0];
for (size_t i = 0; i < n; i++) {
    total += nums[i];
    if (nums[i] > max) max = nums[i];
}
printf("%d %d %d %d | %d %d\\n", nums[0], nums[1], nums[2], nums[3], total, max);
''', inc='#include <stdio.h>\n#include <stdlib.h>', top='''
int cmp_int(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}
''')
R['map'] = M('''
Pair ages[10];
size_t n = 0;
ages[n++] = (Pair){"Sari", 25};
ages[n++] = (Pair){"Budi", 30};
for (size_t i = 0; i < n; i++) {
    if (strcmp(ages[i].key, "Sari") == 0) {
        ages[i].value++;
    }
}
for (size_t i = 0; i < n; i++) {
    printf("%s %d\\n", ages[i].key, ages[i].value);
}
''', inc='#include <stdio.h>\n#include <string.h>', top='''
/* no built-in map: an array of pairs, or a hash table for many keys */
typedef struct {
    const char *key;
    int value;
} Pair;
''')
R['set'] = M('''
bool a[10] = {false}, b[10] = {false}; // a set of small integers
a[1] = a[2] = a[3] = true;
b[2] = b[3] = b[4] = true;
for (int i = 0; i < 10; i++) {
    if (a[i] && b[i]) printf("%d ", i); // intersection: 2 3
}
printf("| ");
for (int i = 0; i < 10; i++) {
    if (a[i] || b[i]) printf("%d ", i); // union: 1 2 3 4
}
printf("\\n");
''', inc='#include <stdbool.h>\n#include <stdio.h>')
R['class'] = CF(r'''
#include <stdio.h>

typedef struct {
    char owner[20];
    long balance;
} Account;

void account_deposit(Account *a, long amount) { // a "method"
    a->balance += amount;
}

int main(void) {
    Account acc = {.owner = "Sari"};
    account_deposit(&acc, 50000);
    printf("%s %ld\n", acc.owner, acc.balance);
    return 0;
}
''')
R['interface'] = CF(r'''
#include <stdio.h>

typedef struct Shape Shape;
struct Shape {
    double (*area)(const Shape *); // the "interface": a function pointer
    double size;
};

double circle_area(const Shape *s) {
    return 3.14159 * s->size * s->size;
}

double square_area(const Shape *s) {
    return s->size * s->size;
}

int main(void) {
    Shape shapes[] = {{circle_area, 1.0}, {square_area, 2.0}};
    for (int i = 0; i < 2; i++) {
        printf("area %.2f\n", shapes[i].area(&shapes[i]));
    }
    return 0;
}
''')
R['generic'] = CF(r'''
#include <stdio.h>
#include <string.h>

/* generic over any element type: void pointers plus a comparison */
const void *largest(const void *base, size_t n, size_t size, int (*cmp)(const void *, const void *)) {
    const char *best = base;
    for (size_t i = 1; i < n; i++) {
        const char *item = (const char *)base + i * size;
        if (cmp(item, best) > 0) best = item;
    }
    return best;
}

int cmp_int(const void *a, const void *b) {
    return *(const int *)a - *(const int *)b;
}

int cmp_char(const void *a, const void *b) {
    return *(const char *)a - *(const char *)b;
}

int main(void) {
    int nums[] = {3, 9, 4};
    char letters[] = {'a', 'z', 'm'};
    printf("%d %c\n", *(const int *)largest(nums, 3, sizeof(int), cmp_int),
           *(const char *)largest(letters, 3, 1, cmp_char));
    return 0;
}
''')
R['error'] = CF(r'''
#include <errno.h>
#include <stdio.h>
#include <stdlib.h>

/* errors are return values: 0 for success, and the result goes out through a pointer */
int parse_and_double(const char *text, int *out) {
    char *end;
    errno = 0;
    long n = strtol(text, &end, 10);
    if (end == text || *end != '\0' || errno == ERANGE) {
        return -1;
    }
    *out = (int)(n * 2);
    return 0;
}

int main(void) {
    int v;
    if (parse_and_double("21", &v) == 0) printf("ok %d\n", v);
    if (parse_and_double("abc", &v) != 0) printf("error: not a number\n");
    return 0;
}
''')
R['raise'] = CF(r'''
#include <stdio.h>

typedef enum { OK, ERR_FUNDS } Status;

Status withdraw(long *balance, long amount) {
    if (amount > *balance) {
        return ERR_FUNDS; // report, do not crash
    }
    *balance -= amount;
    return OK;
}

int main(void) {
    long balance = 100;
    Status s = withdraw(&balance, 30);
    printf("%d %ld\n", s, balance);
    s = withdraw(&balance, 300);
    printf("%d %ld\n", s, balance);
    return 0;
}
''')
R['import'] = CF(r'''
#include <math.h>   // system headers in angle brackets
#include <stdio.h>
// #include "money.h"   // your own headers in quotes

static double area(double w, double h) { // static: private to this file
    return w * h;
}

int main(void) {
    printf("%.1f %.1f\n", area(2, 3), sqrt(16));
    return 0;
}
''')
R['file'] = M('''
FILE *f = fopen("notes.txt", "w");
if (f == NULL) {
    perror("notes.txt");
    return 1;
}
fprintf(f, "first\\nsecond\\n");
fclose(f);

char line[100];
f = fopen("notes.txt", "r");
while (fgets(line, sizeof line, f) != NULL) {
    printf("line: %s", line);
}
fclose(f);
''')
R['json'] = CF(r'''
#include <stdio.h>

/* no JSON in the standard library: write it by hand for simple output,
   or use a library such as cJSON or jansson for parsing */
void print_json_string(const char *s) {
    putchar('"');
    for (; *s; s++) {
        if (*s == '"' || *s == '\\') putchar('\\');
        putchar(*s);
    }
    putchar('"');
}

int main(void) {
    printf("{\"name\":");
    print_json_string("Sari");
    printf(",\"tags\":[\"a\",\"b\"],\"active\":true}\n");
    return 0;
}
''')
R['map-filter'] = M('''
int nums[] = {1, 2, 3, 4, 5, 6}, squares[6], evens[6];
size_t k = 0;
int total = 0;
for (size_t i = 0; i < 6; i++) {
    squares[i] = nums[i] * nums[i];     // map
    if (nums[i] % 2 == 0) evens[k++] = nums[i]; // filter
    total += nums[i];                    // reduce
}
printf("%d %d %zu %d %d\\n", squares[2], squares[5], k, evens[0], total);
''')
R['reference'] = M('''
int a[3] = {1, 2, 3};
int *p = a;        // a pointer refers to a's memory
p[0] = 100;        // changes a[0]
int b[3];
memcpy(b, a, sizeof a); // an explicit copy
b[1] = 0;
printf("%d %d | %d %d\\n", a[0], a[1], b[0], b[1]);
''', inc='#include <stdio.h>\n#include <string.h>')
R['concurrent'] = CF(r'''
#include <pthread.h>
#include <stdio.h>

static long counter = 0;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;

void *work(void *arg) {
    (void)arg;
    for (int i = 0; i < 1000; i++) {
        pthread_mutex_lock(&lock);
        counter++;
        pthread_mutex_unlock(&lock);
    }
    return NULL;
}

int main(void) { // build with cc -pthread
    pthread_t t[3];
    for (int i = 0; i < 3; i++) pthread_create(&t[i], NULL, work, NULL);
    for (int i = 0; i < 3; i++) pthread_join(t[i], NULL);
    printf("%ld\n", counter);
    return 0;
}
''')
R['assert'] = CF(r'''
#include <assert.h>
#include <stdio.h>

int add(int a, int b) {
    return a + b;
}

int main(void) {
    assert(add(2, 3) == 5); // stops with a message if false
    assert(add(-1, 1) == 0);
    printf("all checks pass\n");
    return 0;
}
''')
order = ['hello','comment','variable','constant','types','convert','arithmetic','logic','format','string-ops','read-line','if','match','for-range','for-each','while','function','lambda','list','list-ops','map','set','class','interface','generic','error','raise','import','file','json','map-filter','reference','concurrent','assert']
assert set(order) == set(R)
out = ['# C reference', '', 'One short, complete program per concept. The Reference page shows these side by side with other languages.', '']
for k in order:
    out += [f'## {k}', '```c', R[k], '```', '']
text = '\n'.join(out)
assert '—' not in text
open('content/c/reference.md', 'w').write(text)
for k in order:
    d = tempfile.mkdtemp(); open(f'{d}/m.c', 'w').write(R[k])
    r = subprocess.run(['gcc', '-std=c17', '-Wall', '-Wextra', '-o', f'{d}/m', 'm.c', '-lm', '-pthread'], cwd=d, capture_output=True, text=True)
    if r.returncode: print('COMPILE', k, r.stderr[-800:]); continue
    if 'warning' in r.stderr: print('WARN', k, r.stderr[:400])
    p = subprocess.run([f'{d}/m'], cwd=d, input='Sari\n1 2 3\n', capture_output=True, text=True)
    print('==', k, (p.stdout + p.stderr).strip().replace('\n', ' | ')[:170])
