---
title: Shell scripts and exit codes
minutes: 25
summary: Saving commands in a script, variables and arguments, if and for, making a script runnable, and exit codes with && and || to stop when something fails.
---

## A file of commands

A **shell script** is a text file with commands, run one after another. It turns a routine you type every day into one command:

```bash
#!/usr/bin/env bash
# backup.sh: copy the data folder into a dated backup folder
set -euo pipefail

today=$(date +%Y-%m-%d)
mkdir -p "backup/$today"
cp -r data/* "backup/$today/"
echo "Backed up to backup/$today"
```

- The first line, the **shebang**, says which program runs the file.
- `set -euo pipefail` stops the script at the first error, a safe default.
- `name=value` sets a variable (no spaces around `=`), and `$name` uses it. `$(command)` puts a command's output in place.
- Put variables in double quotes (`"$today"`), so names with spaces do not break.

## Running it

```bash
chmod +x backup.sh    # allow the file to be run as a program (once)
./backup.sh           # run it; ./ means "the one in this folder"
bash backup.sh        # or ask bash to run it
```

## Arguments, if and for

A script receives arguments as `$1`, `$2`, …, and all of them as `"$@"`:

```bash
#!/usr/bin/env bash
# count.sh: how many lines contain a word, in each file given
word=$1
shift                       # drop $1, so "$@" is the files
for file in "$@"; do
  n=$(grep -c "$word" "$file")
  if [ "$n" -gt 0 ]; then
    echo "$file: $n"
  fi
done
```

```bash
./count.sh ERROR logs/*.log
```

## Exit codes: did it work?

Every command ends with an **exit code**: 0 means success, anything else means failure. `$?` holds the last one. This is how scripts and CI decide whether a step failed.

```bash
grep -q TODO app.py; echo $?   # 0 if found, 1 if not
pytest && echo "all tests pass"            # && runs the next command only on success
python3 app.py || echo "the app crashed"   # || runs it only on failure
```

Your own programs report success and failure the same way. In Python, `sys.exit(1)` ends with code 1; an uncaught exception also ends with 1, which is what makes a CI step turn red.

## When to switch to Python

Shell scripts are perfect for gluing commands together. Once a script needs data structures, careful error handling or more than a screen of logic, write it in Python: it is easier to read, test and run on Windows too.

<!-- quiz -->
1. What does `chmod +x deploy.sh` do?
   - [x] Allows the file to be run as a program
   - [ ] Runs the script
   - [ ] Deletes the script
   > After that, ./deploy.sh runs it.
2. In a script called with `./greet.sh Sari Budi`, what is `$2`?
   - [ ] greet.sh
   - [ ] Sari
   - [x] Budi
   > $1 is the first argument, $2 the second.
3. What does exit code 0 mean?
   - [x] The command succeeded
   - [ ] The command printed nothing
   - [ ] The command failed
   > Zero is success; any other number is a kind of failure.
4. In `pytest && ./deploy.sh`, when does deploy.sh run?
   - [x] Only if pytest succeeded
   - [ ] Only if pytest failed
   - [ ] Always
   > && runs the next command only after a success, so failing tests stop the deploy.
<!-- /quiz -->
