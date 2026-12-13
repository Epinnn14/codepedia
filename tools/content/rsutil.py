"""RS(code): dedent, then rustfmt when the code has fn main (whole program)."""
import subprocess, textwrap

def RS(s):
    if isinstance(s, tuple):
        return tuple(RS(x) for x in s)
    code = textwrap.dedent(s).strip('\n')
    if 'fn main' in code or code.startswith('use ') or code.startswith('//'):
        r = subprocess.run(['/root/.cargo/bin/rustfmt', '--edition', '2021', '--emit', 'stdout', '--quiet'],
                           input=code.replace('@TODO@', '//@TODO@'), capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.rstrip('\n').replace('//@TODO@', '@TODO@')
        raise SystemExit('rustfmt failed:\n' + r.stderr + '\n' + code)
    return code
