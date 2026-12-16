import { describe, expect, it } from 'vitest';
import { shellExec, shellStart } from '../src/diagrams/ShellSim';

const run = (cmds: string[]) => {
  let s = shellStart('files', 'en');
  for (const c of cmds) s = shellExec(s, c, 'en');
  return s.lines.filter((x) => x.kind !== 'tip' && x.kind !== 'cmd').map((x) => x.text);
};

describe('practice shell', () => {
  it('moves around and lists', () => {
    expect(run(['pwd', 'cd project', 'pwd', 'ls', 'cd ..', 'pwd'])).toEqual(['/home/sari', '/home/sari/project', 'README.md\napp.py\ndata/', '/home/sari']);
  });
  it('makes files and folders, with errors like bash', () => {
    expect(run(['mkdir docs', 'echo "hi there" > docs/a.txt', 'echo again >> docs/a.txt', 'cat docs/a.txt', 'cat nope.txt', 'rm docs'])).toEqual([
      'hi there\nagain',
      'cat: nope.txt: No such file or directory',
      "rm: cannot remove 'docs': Is a directory",
    ]);
  });
  it('joins tools with pipes', () => {
    expect(run(['cd project/data', 'cut -d, -f2 sales.csv | sort | uniq -c', 'grep -c ERROR server.log', 'head -n 2 sales.csv', 'cat sales.csv | grep Jakarta | wc -l'])).toEqual([
      '      2 Bandung\n      4 Jakarta\n      1 Medan\n      1 Surabaya\n      1 city',
      '2',
      'date,city,product,qty\n2025-07-01,Bandung,coffee,3',
      '4',
    ]);
  });
  it('expands wildcards and says when a command is unknown', () => {
    expect(run(['cd project/data', 'ls *.csv', 'sl'])).toEqual(['sales.csv', 'bash: sl: command not found']);
  });
});
