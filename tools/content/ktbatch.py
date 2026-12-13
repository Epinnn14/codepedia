import json, subprocess, sys, glob
sys.argv = ['x']; 
import importlib.util
spec = importlib.util.spec_from_file_location('kj', 'tools/content/ktjobs.py')
src = open('tools/content/ktjobs.py').read().split("if sys.argv[1] == 'jobs':")[0]
ns = {}; exec(src, ns)
jobs = {}
for f in ns['files']('all'):
    if '/exams/' in f:
        if not f.endswith('.en.md'): continue
        for title, starter, sol, tests in ns['exam_tasks'](f):
            for i, o in tests: jobs[ns['h'](sol, i)] = [sol, i, o]
            jobs[ns['h'](starter, tests[0][0])] = [starter, tests[0][0], 'S']
    else:
        for code, stdin, _ in ns['lesson_runs'](f): jobs[ns['h'](code, stdin)] = [code, stdin, None]
p = ns['ROOT'] + '/project'
code = open(f'{p}/Main.kt').read(); stdin = open(f'{p}/input.txt').read()
jobs[ns['h'](code, stdin)] = [code, stdin, open(f'{p}/output.txt').read()]
done = {}
for f in glob.glob('/tmp/kt/r*.json'): done.update(json.load(open(f)))
todo = {k: v for k, v in jobs.items() if k not in done}
for k, v in json.load(open('/tmp/kt/refjobs.json')).items(): todo['ref:' + k] = v + [None]
items = list(todo.items()); B = int(sys.argv[1]) if len(sys.argv) > 1 else 40
import os
for f in glob.glob('/tmp/kt/b*.json'): os.remove(f)
for i in range(0, len(items), B):
    json.dump(dict(items[i:i+B]), open(f'/tmp/kt/b{i//B}.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(todo), [len(json.dumps(dict(items[i:i+B]), ensure_ascii=False)) for i in range(0, len(items), B)])
