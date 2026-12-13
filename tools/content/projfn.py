"""Adds "How each part works" to every project.{en,id}.md (idempotent: replaces the section if present).
Run after pgen.py regenerates a project doc."""
import sys, re
sys.path.insert(0, 'tools/content')
from projfn_generic import UNITS
import projfn_b
P = projfn_b.P
ROOT = 'content'
NAMES = {'python': 'Python', 'javascript': 'JavaScript', 'typescript': 'TypeScript', 'go': 'Go', 'java': 'Java', 'rust': 'Rust', 'c': 'C', 'cpp': 'C++', 'csharp': 'C#', 'kotlin': 'Kotlin', 'php': 'PHP', 'ruby': 'Ruby'}
ORDER = ['add', 'get', 'line', 'sorted', 'find', 'stats', 'json', 'run', 'main']
U = {k: (t, g) for k, t, g in UNITS}
HEAD = {'en': '## How each part works', 'id': '## Cara kerja setiap bagian'}
NEXT = {'en': '## Where each lesson appears', 'id': '## Tempat setiap pelajaran muncul'}
INTRO = {
 'en': 'The program has the same nine parts in every language. For each part: what it does and how its logic works, then what {lang} brings to it. The whole program is at the bottom of this page, so you can read the code next to the explanation.',
 'id': 'Program ini punya sembilan bagian yang sama di setiap bahasa. Untuk setiap bagian: apa yang dilakukannya dan bagaimana logikanya bekerja, lalu apa yang dibawa {lang} ke bagian itu. Program lengkapnya ada di bagian bawah halaman ini, jadi kamu bisa membaca kodenya di samping penjelasannya.',
}
IN = {'en': 'In {lang}', 'id': 'Di {lang}'}
def insert(lang):
    parts = P[lang]
    assert set(parts) == set(ORDER), lang
    for i, loc in enumerate(('en', 'id')):
        path = f'{ROOT}/{lang}/project.{loc}.md'
        src = open(path).read()
        out = [HEAD[loc], '', INTRO[loc].format(lang=NAMES[lang]), '']
        for n, k in enumerate(ORDER, 1):
            title, generic = U[k]
            name, en, idn = parts[k]
            out += [f'### {n}. {title[i]}: `{name}`', '', generic[i], '', f'**{IN[loc].format(lang=NAMES[lang])}:** ' + (en, idn)[i], '']
        block = '\n'.join(out)
        assert '—' not in block, (lang, loc)
        src = re.sub(re.escape(HEAD[loc]) + r'\n[\s\S]*?(?=' + re.escape(NEXT[loc]) + ')', '', src)
        assert src.count(NEXT[loc]) == 1, (lang, loc)
        src = src.replace(NEXT[loc], block + '\n' + NEXT[loc])
        open(path, 'w').write(src)
if __name__ == '__main__':
    for lang in P:
        insert(lang)
    print('ok', len(P))
