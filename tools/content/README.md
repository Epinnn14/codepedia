# Content generators

The lessons, exam pools, reference sheets, project docs and Difference notes in `content/` were written with these Python scripts. The Markdown and JSON in `content/` are what the site reads; the scripts are kept so that a change to many files (a wording fix, a new section) can be made once and regenerated. Editing the Markdown by hand is fine too, but a later run of the script for that file would overwrite the hand edit, so make the change in the script as well.

Run every script from the repository root, for example `python3 tools/content/kotlin/e5.py`.

| Script | Writes |
| --- | --- |
| `<lang>/l1.py` … `l5.py` | lessons `content/<lang>/NN-topic.{en,id}.md` (via `lgen.py`); existing `output` blocks are kept |
| `<lang>/e1.py` … `e5.py`, `py_a.py` … `py_d.py` (Python) | chapter exam pools `content/<lang>/exams/` (via `gen.py`; `ctests.py` reuses C++ test cases) |
| `dsagen.py` | Data structures and algorithms exams `content/python/exams/21…27-*.{en,id}.md`; expected outputs come from running the model solution with `run-python.mjs` |
| `datagen.py` | Python for data exams `content/python/exams/28…33-*.{en,id}.md`; every expected output comes from running the model solution with `run-python.mjs` (needs `npm run python-packages`) |
| `<lang>/ref.py` | `content/<lang>/reference.md` |
| `<lang>/proj.py` | `content/<lang>/project.{en,id}.md` (via `pgen.py`, which also calls `projfn.py`) |
| `projfn.py` | the "How each part works" section of every project doc (`projfn_generic.py`, `projfn_a.py`, `projfn_b.py`) |
| `diffgen.py` | `content/differences.json` (`diff1.py` … `diff3.py`) |
| `ktjobs.py`, `ktbatch.py`, `ktexpand.py` | Kotlin only: collect runs for the online compiler and write the results back, for machines that cannot reach it from `npm run check` |
| `probe.mjs`, `refjobs.mjs`, `review.mjs` | helpers: run reference snippets in a headless browser, list examples with their outputs for review |

After running a script, fill in and check the outputs with `npm run check -- <lang> [topic] --update` and `node scripts/lint-content.mjs`, and read the diff before committing.
