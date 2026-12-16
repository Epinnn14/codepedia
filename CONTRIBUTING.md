# Working on codepedia

The technical side: how the languages run, how to build and test the site, and how lessons are written. For what codepedia is, see the [README](README.md).

## Languages and engines

| Language | Runs on | First download |
| --- | --- | --- |
| Python | CPython 3.14 (Pyodide) | about 13 MB, plus about 17 MB for NumPy, pandas and matplotlib on first use |
| JavaScript | your browser's own engine | none |
| TypeScript | TypeScript 5.9 type checker + your browser | about 9 MB |
| Go | Go 1.26 compiler (WebAssembly) | about 40 MB |
| Java | javac + TeaVM | about 32 MB |
| Rust | rustc 1.91 (WebAssembly) | about 84 MB |
| C, C++ | Clang 22 + libc++ (WebAssembly) | about 54 MB |
| C# | Roslyn + .NET (WebAssembly) | about 41 MB |
| PHP | PHP 8.4 (WebAssembly) | about 20 MB |
| Ruby | Ruby 3.4 (ruby.wasm) | about 30 MB |
| Kotlin | JetBrains' compiler service (online) | none |

A compiler is downloaded the first time you run code in its language and then kept by the browser, so later runs start quickly and work offline. Kotlin has no compiler that runs inside a browser yet, so Kotlin code goes to the service behind play.kotlinlang.org and needs an internet connection. That service takes no program input, so codepedia passes the input box to `System.in` itself; `readln()` and `Scanner` work as usual.

The Python for data chapters (topics with `"level": "data", "langs": ["python"]` in `content/topics.json`) load NumPy, pandas and matplotlib when a program imports them. `scripts/python-packages.mjs` takes those wheels from the Pyodide release into `.cache/` (the CI caches it), and matplotlib figures are returned as PNG images under the output. Their exams are written by `tools/content/datagen.py`, which runs every model solution in Pyodide to get the expected output.

Programs run with a 30-second time limit and a Stop button. Python in the browser cannot start threads, so the concurrency lesson runs `asyncio` examples and shows thread and process code to run on your own computer.

## Develop

Requires Node.js 24.18 or newer in the 24 line (the WebAssembly compilers ask for it). `.nvmrc` pins it for nvm and CI.

```text
npm install
npm run python-packages   # once: NumPy, pandas and matplotlib wheels for the Python for data chapters
npm run dev        # http://localhost:5173, copies the runtimes into public/rt first
npm run build      # checks the lessons, type-checks, builds into dist/
npm test           # unit tests (Vitest)
npm run check      # runs every lesson example, exam task and mini project (npm run check -- python mini)
npm run e2e        # browser checks with Playwright and axe against the build (add -- --online for Kotlin)
npm run size       # the first download stays within its budget (gzip), after a build
```

The pages need cross-origin isolation. The dev and preview servers send the headers; on hosts that cannot (GitHub Pages, a plain file server) the service worker in `public/sw.js` adds them and reloads the page once.

## Writing a lesson

Lessons live in `content/<language>/NN-topic.en.md` and `NN-topic.id.md`. The topic list is `content/topics.json`; the reference concepts are `content/concepts.json`.

````markdown
---
title: Loops
level: beginner
minutes: 25
summary: One sentence for the lesson list and search.
---

## A heading

Text in Markdown.

```python run stdin="3\n"
n = int(input("How many? "))
print("ok" * n)
```
```output
How many? 3
okokok
```

<!-- diagram: call-stack -->

<!-- quiz -->
1. A question?
   - [ ] a wrong answer
   - [x] the right answer
   - [ ] another wrong answer
   > Why the right answer is right.
<!-- /quiz -->
````

- A code block marked `run` becomes an editable, runnable example. The `output` block after it is what the program prints (standard output, then errors). `npm run check -- python loops --update` fills it in from a real run; read the result before keeping it.
- Diagrams are React components in `src/diagrams/`, registered in `index.tsx` and `names.json`.
- `npm run build` refuses lessons with a missing translation, a wrong topic number, a runnable block without output, an unknown diagram, a quiz without exactly one right answer per question, or an em dash.

## Content generators

The Python scripts that wrote the lessons, exam pools, reference sheets, project docs and Difference notes live in [`tools/content`](tools/content/README.md). Run them from the repository root.

## Project layout

```text
content/            lessons, reference sheets and projects, per language
tools/content/      the scripts that generate the content
scripts/            content checks, example runner, e2e checks, runtime copying, serve.py
src/runtimes/       one runner per language (workers for Python, JS, TS, Ruby, PHP)
src/diagrams/       SVG diagrams with English and Indonesian labels
content/<lang>/mini/  the three mini projects (one task in the exam format)
content/<lang>/bugs.json  one planted bug per chapter for "Fix the bug" (tools/content/buggen.mjs)
src/pages/          home, language, lesson, practice, mini project, level exam, difference (Compare.tsx), reference, project, IDE
src/components/     editor (CodeMirror 6), runnable example, quiz, output, header
public/sw.js        isolation headers and offline cache
```

Only Home and the language pages are in the first bundle. Every other page, the editor and the runtimes load the first time they are needed (`React.lazy` in `src/App.tsx`), and the lesson text used by search lives in `src/generated/search-text.json`, which loads when search opens.

Accessibility is checked in `npm run e2e`: axe runs on the main pages in light and dark mode and fails on any serious or critical finding. Code blocks wider than their box get a tab stop (`src/lib/scroll-focus.ts`) so they can be scrolled from the keyboard.

`tools/content/buggen.mjs` plants one bug per chapter: it changes one operator or number in an exam's model solution and keeps the first change that still compiles but fails a test, so every bug is checked to be findable. `npm run check` verifies them again; the content check in `npm run build` makes sure each one changes exactly one line. Kotlin bugs are checked with `--dump` and a browser, since JetBrains' server is not reachable from every machine.

The **Step through** view (`src/components/Stepper.tsx`) asks the Python worker for a trace instead of a plain run (`RunOptions.trace`). The worker runs the program under `sys.settrace` with the tracer in `src/runtimes/trace.py`, which records, before every line of `main.py`, the call stack with each frame's variables as short `repr` strings and how much had been printed. Lists, dicts and objects get a number per object (`id()`), so two names for the same list show the same number. A trace stops after 500 steps.

The Python-only tracks (`level: dsa` for data structures and algorithms, `level: data` for Python for data) have no level exam and are always open (`TRACKS` and `sectionBefore` in `src/content.ts`). Only Intermediate and Advanced are locked, each until the level exam before it is passed in that language.

The **CS tracks** are listed in `content/tracks.json` (id, colour, titles, chapter groups, links to the free OSSU courses); each track's chapters live in `content/<track>/NN-slug.{en,id}.md`. They are shared by every language, listed in `content-index.json` under `tracks`, and shown by `src/pages/Track.tsx` at `#/tracks`, `#/<track>` and `#/<track>/<slug>`, open to everyone. Runnable blocks in a track are `sql run` or `python run`; `npm run check -- tracks` (or `-- sql`) runs them and `--update` writes their outputs. SQL runs in SQLite (sql.js) on a fresh copy of the sample shop in `src/runtimes/sql-sample.sql`; `src/runtimes/sql-run.ts` formats the results and is shared by the page's worker and the checks. The practice terminals simulate a small part of Git (`src/diagrams/GitSim.tsx`) and of a bash shell with a file system (`src/diagrams/ShellSim.tsx`, tested in `tests/shellsim.test.ts`) in the page. The maths and security tracks use plain Python examples; the browser's Python has no OpenSSL, so `hashlib.pbkdf2_hmac` is missing there and the password chapter writes the stretching loop out with `hmac`.

Chapter progress (`src/lib/chapter.ts`, `codepedia:chapters`) records the sections scrolled past, the quiz answers and whether an example ran; `ChapterProgress` marks the chapter read (`codepedia:read`, with the day in `codepedia:doneAt`) when every section is read and the quiz is answered. `content/related.json` lists the supporting reading under each chapter; a chapter of a locked level opens read-only with `?read=1`.

Syntax grammars load per language (`src/editor-langs.ts`); components that highlight code call `useLanguages()` so they render again once a grammar arrives.

Kotlin runs on JetBrains' server, so CI skips it; `.github/workflows/kotlin-weekly.yml` checks every Kotlin example once a week.

## Deployment

Every push to `main` builds the site and publishes it to GitHub Pages ([Deploy to GitHub Pages](.github/workflows/pages.yml)); the live site is [epinnn14.github.io/codepedia](https://epinnn14.github.io/codepedia/). [CI](.github/workflows/ci.yml) builds, runs the unit and browser tests, and runs every lesson example, exam solution and project in all twelve languages, one job per language. Pushing a tag such as `v1.0.0` runs [Release](.github/workflows/release.yml), which publishes the offline zip on the Releases page.
