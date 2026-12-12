---
title: Exam: Strings and text
---

<!-- quiz -->
1. Can you change a character with `s[0] = 'X';`?
   - [x] No, strings are immutable
   - [ ] Yes
   - [ ] Only for ASCII
   > Build a new string or use StringBuilder.
2. What does `"a,b,,c".Split(',', StringSplitOptions.RemoveEmptyEntries)` return?
   - [x] ["a", "b", "c"]
   - [ ] ["a", "b", "", "c"]
   - [ ] ["a,b,,c"]
   > Without the option the empty item stays.
3. Why use StringBuilder in a loop?
   - [x] Each + builds a new string; StringBuilder appends in place
   - [ ] It is required for interpolation
   - [ ] It sorts text
   > Call ToString() at the end.
<!-- /quiz -->

<!-- task -->
## Initials and title case

Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.

```csharp starter
string name = Console.ReadLine() ?? "";
string[] words = name.Split(' ', StringSplitOptions.RemoveEmptyEntries);
// your code here
```

```csharp solution
string name = Console.ReadLine() ?? "";
string[] words = name.Split(' ', StringSplitOptions.RemoveEmptyEntries);
var titled = new List<string>();
var initials = new StringBuilder();
foreach (string w in words)
{
    titled.Add(char.ToUpper(w[0]) + w[1..].ToLower());
    initials.Append(char.ToUpper(w[0])).Append('.');
}
Console.WriteLine(string.Join(" ", titled));
Console.WriteLine(initials);
```

```tests
in:
budi santoso
out:
Budi Santoso
B.S.
---
in:
  siti   NURHALIZA  binti  ahmad
out:
Siti Nurhaliza Binti Ahmad
S.N.B.A.
---
in:
x
out:
X
X.
```

<!-- explain -->
**Theory.** `Split` with `RemoveEmptyEntries` drops the empty pieces that runs of spaces would create. Strings are immutable, so each word is rebuilt: `w[1..]` is a range that takes everything after the first character, and `char.ToUpper` works on one character.

**Practice.** `string.Join(" ", …)` puts exactly one space between words, and `StringBuilder` collects the initials without creating a new string for every letter.
<!-- /task -->

<!-- task -->
## Palindrome check

Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.

```csharp starter
string? line;
while ((line = Console.ReadLine()) != null)
{
    // your code here
}
```

```csharp solution
string? line;
while ((line = Console.ReadLine()) != null)
{
    var kept = new StringBuilder();
    foreach (char c in line)
        if (char.IsLetterOrDigit(c))
            kept.Append(char.ToLower(c));
    string s = kept.ToString();
    bool same = true;
    for (int i = 0, j = s.Length - 1; i < j; i++, j--)
        if (s[i] != s[j])
            same = false;
    Console.WriteLine(same ? "yes" : "no");
}
```

```tests
in:
Kasur ini rusak
hello
out:
yes
no
---
in:
A man, a plan, a canal: Panama!
out:
yes
---
in:
12321
123
No lemon, no melon
out:
yes
no
yes
```

<!-- explain -->
**Theory.** `char.IsLetterOrDigit` keeps only the characters that matter and `char.ToLower` removes the case difference. Two indexes walking towards each other compare the first and last characters, then the next pair, and stop in the middle.

**Practice.** A `for` loop may declare and step two variables at once: `for (int i = 0, j = s.Length - 1; i < j; i++, j--)`.
<!-- /task -->
