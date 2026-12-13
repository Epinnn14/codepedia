import json, sys
# ktexpand.py bN.json cN.json rN.json
b = json.load(open(sys.argv[1])); c = json.load(open(sys.argv[2])); out = {}
for k, (code, stdin, exp) in b.items():
    r = c.get(k, 1)
    if r == 1: r = {'o': '' if exp in ('S', None) else exp, 'e': '', 'ok': True}
    elif 'o' not in r: r = {'o': '', 'e': '', 'ok': False, **r}
    out[k] = r
json.dump(out, open(sys.argv[3], 'w'))
for k, r in out.items():
    if k.startswith('ref:'): print(k, repr((r['o'] + r.get('c', '') + r['e'])[:300]))
print(len(out), 'expanded')
