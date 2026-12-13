import json, sys
sys.path.insert(0, 'tools/content')
import diff1, diff2, diff3
D = diff1.D
NOTES_ID = {
 '(none: function pointer)': '(tidak ada: pakai function pointer)',
 '(none in the standard library)': '(tidak ada di pustaka standar)',
 '(array keys, array_unique)': '(key array, array_unique)',
 '(duck typing)': '(duck typing)',
 '(not needed)': '(tidak diperlukan)',
 '(void * or _Generic)': '(void * atau _Generic)',
 '(docblock @template)': '(docblock @template)',
 '(library: Jackson, Gson)': '(pustaka: Jackson, Gson)',
 '(library: cJSON)': '(pustaka: cJSON)',
 '(library: nlohmann/json)': '(pustaka: nlohmann/json)',
 '(a for loop)': '(loop for biasa)',
 '(separate processes; Fiber)': '(proses terpisah; Fiber)',
}
import re
for c in D.values():
    for lang, v in c['table'].items():
        if re.match(r'^\(.*\)$', v):
            c['table'][lang] = {'en': v[1:-1], 'id': NOTES_ID[v][1:-1]}
concepts = [c['id'] for c in json.load(open('content/concepts.json'))]
assert set(D) == set(concepts), set(concepts) ^ set(D)
txt = json.dumps({k: D[k] for k in concepts}, ensure_ascii=False, indent=1)
assert '—' not in txt
open('content/differences.json', 'w').write(txt + '\n')
print(len(D), 'concepts')
