"""Collect Kotlin runs: python3 ktjobs.py jobs <slugs|all>  -> prints compact JSON of unique jobs
python3 ktjobs.py apply results.json -> writes lesson outputs, reports exam/project mismatches"""
import sys, re, json, os, glob, hashlib
ROOT = 'content/kotlin'
def h(*parts): return hashlib.sha1('\x00'.join(parts).encode()).hexdigest()[:10]
def unesc(s): return s.encode().decode('unicode_escape') if s else ''
def lesson_runs(path):
    src = open(path).read()
    for m in re.finditer(r'^```kotlin run([^\n]*)\n(.*?)\n```\n```output\n(.*?)```', src, re.S | re.M):
        sm = re.search(r'stdin="((?:[^"\\]|\\.)*)"', m.group(1))
        stdin = json.loads('"' + sm.group(1) + '"') if sm else ''
        yield m.group(2), stdin, m.group(3)
def exam_tasks(path):
    src = open(path).read()
    for t in re.findall(r'<!-- task -->(.*?)<!-- /task -->', src, re.S):
        title = re.search(r'^## (.+)$', t, re.M).group(1)
        starter = re.search(r'```kotlin starter\n(.*?)\n```', t, re.S).group(1)
        sol = re.search(r'```kotlin solution\n(.*?)\n```', t, re.S).group(1)
        tests = []
        for part in re.search(r'```tests\n(.*?)\n```', t, re.S).group(1).split('\n---\n'):
            m = re.match(r'in:\n?(.*?)\n?out:\n?(.*)$', part, re.S)
            i, o = m.group(1), m.group(2)
            tests.append((i + '\n' if i else '', o + '\n' if o else ''))
        yield title, starter, sol, tests
def files(sel):
    fs = sorted(glob.glob(f'{ROOT}/*.md')) + sorted(glob.glob(f'{ROOT}/exams/*.md'))
    if sel != 'all':
        keys = sel.split(',')
        fs = [f for f in fs if any(f'-{k}.' in os.path.basename(f) or os.path.basename(f).startswith(k + '.') for k in keys)]
    return fs
if sys.argv[1] == 'jobs':
    jobs = {}
    for f in files(sys.argv[2]):
        if '/exams/' in f:
            if not f.endswith('.en.md'): continue
            for title, starter, sol, tests in exam_tasks(f):
                for i, _ in tests: jobs[h(sol, i)] = [sol, i]
                jobs[h(starter, tests[0][0])] = [starter, tests[0][0]]
        else:
            for code, stdin, _ in lesson_runs(f): jobs[h(code, stdin)] = [code, stdin]
    if len(sys.argv) > 3 and sys.argv[3] == 'project':
        p = f'{ROOT}/project'
        code = open(f'{p}/Main.kt').read(); stdin = open(f'{p}/input.txt').read()
        jobs[h(code, stdin)] = [code, stdin]
    print(json.dumps(jobs, separators=(',', ':'), ensure_ascii=False))
else:
    res = {}
    for path in sys.argv[2:]: res.update(json.load(open(path)))
    def shown(r):
        s = r['o'] + (r['c'] + '\n' if r.get('c') else r['e'])
        return s if s.endswith('\n') or not s else s + '\n'
    bad = 0; upd = 0
    for f in files('all'):
        if '/exams/' in f:
            if not f.endswith('.en.md'): continue
            for title, starter, sol, tests in exam_tasks(f):
                for k, (i, o) in enumerate(tests, 1):
                    r = res.get(h(sol, i))
                    if r is None: continue
                    if not r['ok'] or r['o'].rstrip() != o.rstrip():
                        bad += 1; print(f'FAIL {os.path.basename(f)} "{title}" test {k}\n  want {o!r}\n  got  {shown(r)!r}')
                r = res.get(h(starter, tests[0][0]))
                if r and r.get('c'): bad += 1; print(f'STARTER {os.path.basename(f)} "{title}": {r["c"]}')
        else:
            src = open(f).read(); new = src
            for code, stdin, out in lesson_runs(f):
                r = res.get(h(code, stdin))
                if r is None: continue
                got = shown(r)
                if got != out:
                    block = code + '\n```\n```output\n' + out + '```'
                    if new.count(block) == 1:
                        new = new.replace(block, code + '\n```\n```output\n' + got + '```'); upd += 1
                    else: print('NOT UNIQUE', f)
            if new != src: open(f, 'w').write(new)
    p = f'{ROOT}/project'
    if os.path.exists(f'{p}/Main.kt'):
        r = res.get(h(open(f'{p}/Main.kt').read(), open(f'{p}/input.txt').read()))
        if r:
            ok = shown(r) == open(f'{p}/output.txt').read()
            print('PROJECT', 'same' if ok else 'DIFFERS:\n' + shown(r)[:3000])
    print(f'updated {upd} outputs, {bad} exam problems')
