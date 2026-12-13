"""Authoring helper: one Python definition -> content/<lang>/exams/NN-slug.{en,id}.md.
Code, tests and structure are written once; prose has an (en, id) pair."""
import json, os, re, textwrap

ROOT = 'content'
TOPICS = [t['slug'] for t in json.load(open(f'{ROOT}/topics.json'))]
FENCE = {'python': 'python', 'javascript': 'javascript', 'typescript': 'typescript', 'go': 'go', 'java': 'java', 'rust': 'rust',
         'c': 'c', 'cpp': 'cpp', 'csharp': 'csharp', 'kotlin': 'kotlin', 'php': 'php', 'ruby': 'ruby'}
TODO = {'en': 'your code here', 'id': 'tulis kodemu di sini'}
COMMENT = {'python': '#', 'ruby': '#', 'php': '//', 'javascript': '//', 'typescript': '//', 'go': '//', 'java': '//',
           'rust': '//', 'c': '//', 'cpp': '//', 'csharp': '//', 'kotlin': '//'}

def d(s):
    return textwrap.dedent(s).strip('\n')

class Q:
    def __init__(self, prompt, options, correct, explain):
        self.prompt, self.options, self.correct, self.explain = prompt, options, correct, explain

class T:
    def __init__(self, title, statement, starter, solution, tests, explain):
        self.title, self.statement, self.starter, self.solution, self.tests, self.explain = title, statement, starter, solution, tests, explain

def pick(v, loc):
    if isinstance(v, tuple):
        return v[0] if loc == 'en' else v[1]
    return v

def lesson_title(lang, slug, loc):
    n = TOPICS.index(slug) + 1
    src = open(f'{ROOT}/{lang}/{n:02d}-{slug}.{loc}.md').read()
    return re.search(r'^title: (.+)$', src, re.M).group(1)

def exam(lang, slug, qs, tasks, intro=None):
    n = TOPICS.index(slug) + 1
    os.makedirs(f'{ROOT}/{lang}/exams', exist_ok=True)
    for loc in ('en', 'id'):
        out = ['---', f"title: {'Exam' if loc == 'en' else 'Ujian'}: {lesson_title(lang, slug, loc)}", '---', '']
        if intro:
            out += [d(pick(intro, loc)), '']
        out.append('<!-- quiz -->')
        for i, q in enumerate(qs, 1):
            out.append(f'{i}. {pick(q.prompt, loc)}')
            for k, o in enumerate(q.options):
                out.append(f"   - [{'x' if k == q.correct else ' '}] {pick(o, loc)}")
            out.append(f'   > {pick(q.explain, loc)}')
        out += ['<!-- /quiz -->', '']
        for t in tasks:
            c = COMMENT[lang]
            starter = d(t.starter).replace('@TODO@', f'{c} {TODO[loc]}')
            if lang == 'python':
                compile(starter, 'starter', 'exec')  # a starter must at least be valid Python
            out += ['<!-- task -->', f'## {pick(t.title, loc)}', '', d(pick(t.statement, loc)), '',
                    f'```{FENCE[lang]} starter', starter, '```', '',
                    f'```{FENCE[lang]} solution', d(t.solution), '```', '', '```tests']
            for k, (i_, o_) in enumerate(t.tests):
                assert '---' not in (i_ + o_).split('\n'), 'a test line cannot be ---'
                if k:
                    out.append('---')
                out.append('in:')
                if i_:
                    out.append(i_.rstrip('\n'))
                out.append('out:')
                out.append(o_.rstrip('\n'))
            out += ['```', '', '<!-- explain -->', d(pick(t.explain, loc)), '<!-- /task -->', '']
        open(f'{ROOT}/{lang}/exams/{n:02d}-{slug}.{loc}.md', 'w').write('\n'.join(out))
