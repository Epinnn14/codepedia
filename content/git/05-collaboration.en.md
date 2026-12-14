---
title: Working together on GitHub
minutes: 30
summary: Issues to plan work, branches and pull requests to review it, forks for projects you cannot push to, protecting the main branch, and tags for releases.
---

## Issues: a to-do list everyone can see

An **issue** describes one thing to do: a bug, an idea, a question. Good issues say what happens, what should happen, and how to reproduce it. Each one gets a number, such as #12, and a commit message that says `Fix the empty cart total (closes #12)` closes the issue automatically when it reaches `main`.

## Pull requests: proposing a change

Teams rarely commit straight to `main`. Instead each piece of work goes on its own branch, and a **pull request** (PR) asks to merge that branch into `main`. On the PR page others can read the changes line by line, comment, suggest edits and approve. Automatic tests run on it too, as the next chapter shows.

<!-- diagram: pull-request -->

```bash
git switch -c fix-empty-cart
# ...edit, add, commit...
git push -u origin fix-empty-cart
gh pr create --fill          # or open the link Git prints and click "Create pull request"
```

When the PR is approved and the checks pass, someone clicks **Merge pull request** on GitHub. Afterwards everyone updates their local `main`:

```bash
git switch main
git pull
git branch -d fix-empty-cart
```

## Reviewing well

A review is a conversation about the code, not about the person. Useful reviews ask questions ("What happens if the list is empty?"), point to specific lines, and separate must-fix problems from small suggestions. As the author, keep PRs small and describe what you changed and how you tested it: a 50-line PR gets a careful review, a 2 000-line PR gets a quick "looks good".

## Forks: contributing to someone else's project

You cannot push to a project you do not belong to. A **fork** is your own copy of it on GitHub. You clone your fork, push a branch to it, and open a pull request from your fork to the original project.

```bash
gh repo fork owner/project --clone
cd project
git switch -c improve-readme
# ...commit...
git push -u origin improve-readme
gh pr create
```

## Protecting the main branch

In **Settings → Rules → Rulesets** a repository owner can protect `main`: block force pushes and deletion, require a pull request before merging, or require the tests to pass. Even for a project you work on alone, blocking force pushes protects the history from a mistyped command.

## Tags and releases

A **tag** is a permanent name for one commit, usually a version number. On GitHub a tag can become a **release** with notes and downloadable files.

```bash
git tag -a v1.0.0 -m "First public version"
git push origin v1.0.0
```

Versions often follow **semantic versioning**: `MAJOR.MINOR.PATCH`, where a fix raises PATCH (1.0.1), a new feature raises MINOR (1.1.0), and a change that breaks existing use raises MAJOR (2.0.0).

<!-- quiz -->
1. What is a pull request?
   - [ ] A command that downloads commits
   - [x] A request to merge one branch into another, where the changes can be reviewed and tested first
   - [ ] A message to the repository owner
   > It is where review and automatic checks happen before code reaches main.
2. You want to fix a typo in an open source project you are not a member of. What do you do?
   - [x] Fork it, push a branch to your fork, and open a pull request to the original
   - [ ] Push straight to its main branch
   - [ ] Email the whole file to the owner
   > A fork gives you a copy you are allowed to push to.
3. Which commit message closes issue #12 when it is merged into main?
   - [ ] `issue 12`
   - [x] `Fix the empty cart total (closes #12)`
   - [ ] `#12 done?`
   > Keywords such as closes, fixes and resolves followed by the number link and close the issue.
4. A release goes from 1.4.2 to the next version after only a bug fix. Which number?
   - [x] 1.4.3
   - [ ] 1.5.0
   - [ ] 2.0.0
   > A fix that changes no behaviour people rely on raises the PATCH number.
<!-- /quiz -->
