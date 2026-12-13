import re, json
ROOT = 'content'
TOPICS = [t['slug'] for t in json.load(open(f'{ROOT}/topics.json'))]
def ct(slug, k, lang='cpp', fix=None):
    n = TOPICS.index(slug) + 1
    src = open(f'{ROOT}/{lang}/exams/{n:02d}-{slug}.en.md').read()
    block = re.findall(r'```tests\n(.*?)\n```', src, re.S)[k]
    out = []
    for part in block.split('\n---\n'):
        m = re.match(r'in:\n?(.*?)\n?out:\n?(.*)$', part, re.S)
        i, o = m.group(1), m.group(2)
        i = i + '\n' if i else ''
        o = o + '\n' if o else ''
        if fix: o = fix(o)
        out.append((i, o))
    return out
if __name__ == '__main__':
    print(ct('memory', 1, fix=lambda o: o.replace('owners 3', 'same True')))
    print(ct('intro', 0))
