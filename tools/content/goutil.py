"""G(code): dedent, 4-space indents -> tabs, then gofmt when the code is a whole file."""
import subprocess, textwrap

def _tabs(s):
    out = []
    for line in textwrap.dedent(s).strip('\n').split('\n'):
        n = len(line) - len(line.lstrip(' '))
        out.append('\t' * (n // 4) + ' ' * (n % 4) + line.lstrip(' '))
    return '\n'.join(out)

def G(s):
    if isinstance(s, tuple):
        return tuple(G(x) for x in s)
    code = _tabs(s)
    if code.startswith('package '):
        r = subprocess.run(['/usr/local/go/bin/gofmt'], input=code.replace('@TODO@', '//@TODO@'), capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout.rstrip('\n').replace('//@TODO@', '@TODO@')
        raise SystemExit('gofmt failed:\n' + r.stderr + '\n' + code)
    return code
