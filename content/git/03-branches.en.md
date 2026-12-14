---
title: Branches and merging
minutes: 30
summary: Working on a new idea on its own branch, switching between branches, merging the work back, and solving a merge conflict calmly.
---

## A branch is a line of work

A **branch** is a name that points at a commit and moves forward each time you commit on it. The branch you start with is `main`. When you begin something new, such as a feature or a bug fix, you make a branch for it. `main` stays working while you experiment, and if the idea fails you simply drop the branch.

```bash
git branch                  # list branches; * marks the one you are on
git switch -c add-search    # create the branch add-search and switch to it
# ...edit, add, commit as usual...
git switch main             # back to main: the files change to main's version
```

**HEAD** is Git's word for "where you are now": the branch whose commits you see in your folder.

## Merging the work back

When the branch is finished, switch to `main` and **merge** the branch into it.

```bash
git switch main
git merge add-search
git branch -d add-search    # the branch is merged, its name can go
```

If `main` has not moved since the branch started, Git simply moves `main` forward to the branch's last commit: a **fast-forward**. If both have new commits, Git makes a **merge commit** with two parents that joins the two lines.

## Try it: branch, commit, merge

This practice terminal starts with two commits on `main`. Create a branch with `git switch -c feature`, make a commit there, switch back to `main`, make a commit on `main` too, then `git merge feature` and watch the merge commit join both lines.

<!-- diagram: git-sim-branch -->

## Merge conflicts

If both branches changed the **same lines** of the same file, Git cannot know which version is right, so it stops and asks you. This is a **merge conflict**; it is normal and not dangerous. Git marks the place in the file:

```bash
git merge add-search
# CONFLICT (content): Merge conflict in main.py
# Automatic merge failed; fix conflicts and then commit the result.
```

```python
<<<<<<< HEAD
TITLE = "My tasks"
=======
TITLE = "Task list"
>>>>>>> add-search
```

Everything between `<<<<<<<` and `=======` is the version on your current branch; between `=======` and `>>>>>>>` is the incoming branch. Edit the file into the version you want, delete the three marker lines, then finish the merge:

```bash
git add main.py
git commit                  # Git suggests the message "Merge branch 'add-search'"
```

If you get lost, `git merge --abort` puts everything back to before the merge. Conflicts stay small when branches are short-lived and merged often.

<!-- quiz -->
1. What is a branch in Git?
   - [x] A name that points at a commit and moves forward as you commit
   - [ ] A full copy of the project folder
   - [ ] A backup on GitHub
   > Branches are cheap: just a pointer, which is why Git encourages one per piece of work.
2. When does `git merge` make a fast-forward instead of a merge commit?
   - [ ] Always
   - [x] When the current branch has no new commits since the other branch started
   - [ ] When there is a conflict
   > Then Git only has to move the branch name forward.
3. What causes a merge conflict?
   - [ ] Two branches with different names
   - [x] Both branches changed the same lines of the same file
   - [ ] Merging too many commits at once
   > Git merges changes in different places on its own; it only asks when it cannot decide.
4. You are in the middle of a messy conflict and want to start over. Which command?
   - [ ] `git commit -m "fix"`
   - [x] `git merge --abort`
   - [ ] `git branch -d main`
   > It restores the state from before the merge started.
<!-- /quiz -->
