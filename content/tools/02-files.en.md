---
title: Working with files
minutes: 25
summary: Creating folders and files, copying, moving and renaming, deleting for good with rm, looking inside files with cat, head and tail, and choosing many files at once with wildcards.
---

## Creating

```bash
mkdir notes              # a new folder
mkdir -p a/b/c           # -p: also create the folders above it
touch todo.txt           # an empty file (or update the time of an existing one)
echo "buy rice" > todo.txt
```

`echo` prints its text, and `>` sends that output into a file instead of the screen. The next chapter explains `>` properly.

## Copying, moving, renaming

`cp` copies and `mv` moves. Renaming is just moving to a new name in the same folder.

```bash
cp todo.txt todo-backup.txt   # a copy with a new name
cp -r notes notes-old         # -r (recursive): copy a folder with everything inside
mv todo.txt notes/            # move into a folder
mv notes/todo.txt notes/list.txt   # rename
```

If the target is a folder, the file keeps its name and goes inside it; otherwise the target is the new name. Careful: `cp` and `mv` overwrite an existing file of the same name without asking. `mv -i` asks first.

## Deleting is for good

`rm` deletes files and `rm -r` deletes folders with everything inside. **There is no recycle bin**: what `rm` removes is gone.

```bash
rm todo-backup.txt
rm -r notes-old
```

Before `rm -r`, run `ls` on the same path to see exactly what it will remove. Never run `rm -rf` on a path you have not read twice, and never as an administrator unless you are sure.

## Looking inside files

```bash
cat README.md          # the whole file
head -n 5 sales.csv    # the first 5 lines
tail -n 20 server.log  # the last 20 lines
tail -f server.log     # keep showing new lines as they are added (Ctrl+C to stop)
less big.log           # scroll through a long file, q to quit
```

`head` is the quickest way to see what a data file looks like, and `tail -f` is how you watch a server's log live.

## Many files at once: wildcards

The shell expands `*` into every matching name before the command runs: `*` matches any text, `?` exactly one character.

```bash
ls *.csv               # every CSV file here
cp data/*.csv backup/  # copy all of them
rm *.tmp               # delete every .tmp file (check with ls *.tmp first!)
```

Practise here: make a folder, write a file into it, copy and rename it, look inside, and delete it again.

<!-- diagram: shell-sim -->

<!-- quiz -->
1. How do you rename `draft.txt` to `final.txt`?
   - [x] `mv draft.txt final.txt`
   - [ ] `cp draft.txt final.txt`
   - [ ] `rename draft.txt`
   > Moving to a new name in the same folder is renaming; cp would keep the old file too.
2. What happens to a file deleted with `rm`?
   - [ ] It goes to the recycle bin
   - [x] It is gone; there is no undo
   - [ ] It is hidden
   > That is why you check the path with ls before rm, and why Git history is precious.
3. Which command shows the first lines of a large file?
   - [ ] `cat`
   - [x] `head`
   - [ ] `tail`
   > head shows the start (10 lines by default, -n to choose); tail shows the end.
4. What does `ls *.py` list?
   - [ ] A file named *.py
   - [x] Every file in this folder whose name ends in .py
   - [ ] Every Python file on the computer
   > The shell expands the wildcard to the matching names in the current folder.
<!-- /quiz -->
