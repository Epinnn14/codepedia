"""Authoring helper for lessons: one definition -> content/<lang>/NN-slug.{en,id}.md.
Runnable outputs are filled by `npm run check -- <lang> <slug> --update` (they start as PENDING
or keep a previous verified output for identical code)."""
import json, os, re
from gen import Q, T, d, pick, FENCE, ROOT, TOPICS, exam

LEVELS = {t['slug']: t['level'] for t in json.load(open(f'{ROOT}/topics.json'))}

class M:
    def __init__(self, en, id_=None):
        self.en, self.id = en, id_ if id_ is not None else en
class R:
    def __init__(self, code, stdin='', title=None):
        self.code, self.stdin, self.title = code, stdin, title
class S:
    def __init__(self, code, lang=None):
        self.code, self.lang = code, lang
class D:
    def __init__(self, name):
        self.name = name

def _old_outputs(path):
    """code -> output from an existing lesson file, so verified outputs survive a regeneration"""
    if not os.path.exists(path):
        return {}
    src = open(path).read()
    out = {}
    for m in re.finditer(r'^```\S+ run[^\n]*\n(.*?)\n```\n```output\n(.*?)```', src, re.S | re.M):
        out[m.group(1)] = m.group(2)
    return out

def lesson(lang, slug, title, summary, minutes, blocks, quiz):
    n = TOPICS.index(slug) + 1
    for loc in ('en', 'id'):
        path = f'{ROOT}/{lang}/{n:02d}-{slug}.{loc}.md'
        old = _old_outputs(path)
        out = ['---', f'title: {pick(title, loc)}', f'level: {LEVELS[slug]}', f'minutes: {minutes}', f'summary: {pick(summary, loc)}', '---', '']
        for b in blocks:
            if isinstance(b, M):
                out += [d(b.en if loc == 'en' else b.id), '']
            elif isinstance(b, R):
                code = d(pick(b.code, loc))
                attrs = ''
                if b.stdin:
                    attrs += ' stdin="' + b.stdin.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'
                if b.title:
                    attrs += f' title="{pick(b.title, loc)}"'
                output = old.get(code, 'PENDING\n')
                out += [f'```{FENCE[lang]} run{attrs}', code, '```', '```output\n' + output + '```', '']
            elif isinstance(b, S):
                out += [f'```{b.lang or FENCE[lang]}', d(pick(b.code, loc)), '```', '']
            elif isinstance(b, D):
                out += [f'<!-- diagram: {b.name} -->', '']
        out.append('<!-- quiz -->')
        for i, q in enumerate(quiz, 1):
            out.append(f'{i}. {pick(q.prompt, loc)}')
            for k, o in enumerate(q.options):
                out.append(f"   - [{'x' if k == q.correct else ' '}] {pick(o, loc)}")
            out.append(f'   > {pick(q.explain, loc)}')
        out += ['<!-- /quiz -->', '']
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w').write('\n'.join(out))
