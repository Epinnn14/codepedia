# codepedia

An encyclopedia of programming languages that runs in your browser. Twelve languages, the same twenty topics in each, from your first line of code to concurrency, memory and testing. Every example runs on the page with the real compiler or interpreter compiled to WebAssembly, so nothing is sent to a server (Kotlin is the one exception, see below).

The interface and every lesson are written in **English and Indonesian**.

## What is inside

- **Lessons.** Twenty topics per language, in three levels (beginner, intermediate, advanced). Each lesson has runnable examples you can edit, diagrams, and a short quiz.
- **Level exams.** At the end of each level: ten theory questions drawn at random from the level's chapters, then three coding tasks checked against tests in the browser. Passing with 100% opens the next level. Every answer, right or wrong, comes with an explanation.
- **Difference.** One concept, every language: what really differs, a fun fact, a one-line summary per language and a complete example in each.
- **Reference.** 34 everyday concepts (read a line, loop over items, a dictionary, an error, a test…) as short snippets, one language at a time or up to three side by side.
- **Project.** *Task Notes*, the same small to-do program in every language, with an explanation of how each part works, what the language brings to it, and a map from each part of the code back to the lesson that teaches it.
- **IDE.** Write and run code in any of the twelve languages, with program input, settings (font size, tab width, layout, wrapping) and share links that carry the code inside the URL. The starting template prints `hello what can we build now?`.
- **Search** (press `/` or `Ctrl+K`), progress tracking, light and dark themes, and a layout that works on phones.

## Languages and engines

| Language | Runs on | First download |
| --- | --- | --- |
| Python | CPython 3.14 (Pyodide) | about 13 MB |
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

Programs run with a 30-second time limit and a Stop button. Python in the browser cannot start threads, so the concurrency lesson runs `asyncio` examples and shows thread and process code to run on your own computer.

## Status

All twelve languages are complete in English and Indonesian: 20 lessons, the pool of exam questions and coding tasks behind the three level exams, the reference sheet and the Task Notes project.

## Use it

- **Online:** the GitHub Pages site of this repository.
- **Offline:** download `codepedia-<version>-offline.zip` from the latest release, unzip it, and run `python serve.py` (or `python3 serve.py`) inside the folder. It opens `http://localhost:8000`. A small server is needed because the compilers require two HTTP headers that a page opened straight from disk cannot have.

## Develop

Requires Node.js 24.18 or newer in the 24 line (the WebAssembly compilers ask for it). `.nvmrc` pins it for nvm and CI.

```text
npm install
npm run dev        # http://localhost:5173, copies the runtimes into public/rt first
npm run build      # checks the lessons, type-checks, builds into dist/
npm test           # unit tests (Vitest)
npm run check      # runs every lesson example and compares it with the expected output
npm run e2e        # browser checks with Playwright against the build (add -- --online for Kotlin)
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

## Project layout

```text
content/            lessons, reference sheets and projects, per language
scripts/            content checks, example runner, e2e checks, runtime copying, serve.py
src/runtimes/       one runner per language (workers for Python, JS, TS, Ruby, PHP)
src/diagrams/       SVG diagrams with English and Indonesian labels
src/pages/          home, language, lesson, level exam, difference (Compare.tsx), reference, project, IDE
src/components/     editor (CodeMirror 6), runnable example, quiz, output, header
public/sw.js        isolation headers and offline cache
```

## Licences

codepedia's code and lessons are released under the MIT licence (see `LICENSE`). The runtimes it ships keep their own licences: Pyodide (MPL-2.0), TypeScript (Apache-2.0), WASM-OJ browser runner (MIT) and its toolchains (licences of Go, Rust, LLVM/Clang and TeaVM, listed in each package's THIRD_PARTY_NOTICES.md), WasmSharp (Apache-2.0), ruby.wasm (MIT), php-wasm from WordPress Playground (GPL-2.0-or-later), CodeMirror (MIT), IBM Plex fonts (OFL-1.1).
