"""CF(code): dedent, then clang-format (4-space indent) for C and C++ programs."""
import subprocess, textwrap
STYLE = '{BasedOnStyle: LLVM, IndentWidth: 4, ColumnLimit: 100, AllowShortFunctionsOnASingleLine: Empty, AllowShortIfStatementsOnASingleLine: Never, AllowShortLoopsOnASingleLine: false, AllowShortBlocksOnASingleLine: Never, AllowShortCaseLabelsOnASingleLine: true, AlwaysBreakTemplateDeclarations: Yes, IndentCaseLabels: true, SortIncludes: Never, ReflowComments: false}'
def CF(s, lang='c'):
    if isinstance(s, tuple):
        return tuple(CF(x, lang) for x in s)
    code = textwrap.dedent(s).strip('\n')
    fname = 'main.c' if lang == 'c' else 'main.cpp'
    r = subprocess.run(['clang-format', f'--style={STYLE}', f'--assume-filename={fname}'],
                       input=code.replace('@TODO@', '//@TODO@'), capture_output=True, text=True)
    if r.returncode:
        raise SystemExit('clang-format failed:\n' + r.stderr)
    return r.stdout.rstrip('\n').replace('//@TODO@', '@TODO@')
