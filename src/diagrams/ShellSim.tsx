import { type FormEvent, useRef, useState } from 'react';

/**
 * A practice terminal with a small simulated shell and file system: moving around (pwd, ls, cd),
 * files (mkdir, touch, cp, mv, rm, cat, echo with > and >>), and text tools joined by pipes
 * (head, tail, wc, grep, sort, uniq, cut). Nothing touches the learner's computer; the messages
 * are the ones a real bash prints.
 */
type Mode = 'files' | 'pipes';
type Node = { kind: 'dir'; children: Record<string, Node> } | { kind: 'file'; text: string };
interface State {
  root: Node & { kind: 'dir' };
  cwd: string[];
  lines: { text: string; kind: 'cmd' | 'out' | 'err' | 'tip' }[];
}

const HOME = ['home', 'sari'];

const SALES = `date,city,product,qty
2025-07-01,Bandung,coffee,3
2025-07-01,Jakarta,tea,5
2025-07-02,Jakarta,coffee,2
2025-07-02,Surabaya,chips,7
2025-07-03,Bandung,tea,1
2025-07-03,Jakarta,coffee,4
2025-07-04,Medan,chips,2
2025-07-04,Jakarta,tea,3
`;
const LOG = `09:00:01 INFO server started
09:00:05 INFO GET /index.html 200
09:01:12 WARN slow response /search 1800ms
09:02:30 ERROR database timeout
09:02:31 INFO GET /index.html 200
09:03:44 ERROR database timeout
09:04:10 INFO GET /about.html 200
09:05:00 WARN disk 85% full
`;

function fresh(): State['root'] {
  const f = (text: string): Node => ({ kind: 'file', text });
  const d = (children: Record<string, Node>): Node & { kind: 'dir' } => ({ kind: 'dir', children });
  return d({
    home: d({
      sari: d({
        'notes.txt': f('buy rice\ncall Budi\npay the bill\n'),
        project: d({
          'README.md': f('# Todo app\nA small to-do list.\n'),
          'app.py': f('print("hello")\n'),
          data: d({ 'sales.csv': f(SALES), 'server.log': f(LOG) }),
        }),
      }),
    }),
    tmp: d({}),
  });
}

const T = {
  en: {
    title: 'Practice terminal (a simulated shell, nothing on your computer changes)',
    input: 'Type a command and press Enter',
    run: 'Run',
    tryThese: 'Try:',
    reset: 'Start over',
    tree: 'Files',
    help: 'This practice shell knows: pwd, ls [-a], cd, mkdir [-p], touch, cat, echo, cp, mv, rm [-r], head, tail, wc [-l], grep [-i] [-c] [-v], sort [-r] [-n], uniq [-c], cut -d, -f, clear, with | pipes, > and >> redirection, and * wildcards.',
    welcomeFiles: 'You are in your home folder. Start with: pwd, then ls',
    welcomePipes: 'Data files are in project/data. Start with: cd project/data',
  },
  id: {
    title: 'Terminal latihan (shell simulasi, tidak ada yang berubah di komputermu)',
    input: 'Ketik perintah lalu tekan Enter',
    run: 'Jalankan',
    tryThese: 'Coba:',
    reset: 'Mulai lagi',
    tree: 'File',
    help: 'Shell latihan ini mengenal: pwd, ls [-a], cd, mkdir [-p], touch, cat, echo, cp, mv, rm [-r], head, tail, wc [-l], grep [-i] [-c] [-v], sort [-r] [-n], uniq [-c], cut -d, -f, clear, dengan pipe |, pengalihan > dan >>, serta wildcard *.',
    welcomeFiles: 'Kamu ada di folder home. Mulai dengan: pwd, lalu ls',
    welcomePipes: 'File data ada di project/data. Mulai dengan: cd project/data',
  },
};

const SUGGEST: Record<Mode, string[]> = {
  files: ['pwd', 'ls', 'cd project', 'ls -a', 'cat README.md', 'mkdir docs', 'echo "hello" > docs/hi.txt', 'cd ..'],
  pipes: ['cd project/data', 'head -n 3 sales.csv', 'grep ERROR server.log', 'grep -c Jakarta sales.csv', 'cut -d, -f2 sales.csv | sort | uniq -c', 'grep WARN server.log > warnings.txt'],
};

function start(mode: Mode, l: 'en' | 'id'): State {
  return { root: fresh(), cwd: [...HOME], lines: [{ text: mode === 'files' ? T[l].welcomeFiles : T[l].welcomePipes, kind: 'tip' }] };
}

const show = (cwd: string[]) => {
  const p = '/' + cwd.join('/');
  return p.startsWith('/home/sari') ? '~' + p.slice('/home/sari'.length) : p;
};

/** a path as a list of parts, from the root */
function resolve(cwd: string[], path: string): string[] {
  const parts = path.startsWith('/') ? [] : path.startsWith('~') ? [...HOME] : [...cwd];
  for (const p of path.replace(/^~\/?/, '').split('/')) {
    if (!p || p === '.') continue;
    if (p === '..') parts.pop();
    else parts.push(p);
  }
  return parts;
}
function get(root: Node, parts: string[]): Node | undefined {
  let n: Node | undefined = root;
  for (const p of parts) {
    if (!n || n.kind !== 'dir') return undefined;
    n = n.children[p];
  }
  return n;
}
const parentOf = (root: Node, parts: string[]) => get(root, parts.slice(0, -1));

/** words with quotes respected, and wildcards expanded against the current folder */
function words(cmd: string, root: Node, cwd: string[]): string[] {
  const out: string[] = [];
  const re = /"([^"]*)"|'([^']*)'|(\S+)/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(cmd))) {
    if (m[3] && m[3].includes('*')) {
      const dir = get(root, cwd);
      const rx = new RegExp('^' + m[3].replace(/[.+?^${}()|[\]\\]/g, '\\$&').replace(/\*/g, '.*') + '$');
      const hits = dir && dir.kind === 'dir' ? Object.keys(dir.children).filter((k) => rx.test(k)).sort() : [];
      out.push(...(hits.length ? hits : [m[3]]));
    } else out.push(m[1] ?? m[2] ?? m[3]);
  }
  return out;
}

function splitPipes(cmd: string): string[] {
  const parts: string[] = [];
  let q = '';
  let cur = '';
  for (const c of cmd) {
    if ((c === '"' || c === "'") && (!q || q === c)) q = q ? '' : c;
    if (c === '|' && !q) {
      parts.push(cur);
      cur = '';
    } else cur += c;
  }
  parts.push(cur);
  return parts.map((p) => p.trim());
}

const lines = (text: string) => {
  const ls = text.replace(/\n$/, '').split('\n');
  return ls.length === 1 && ls[0] === '' ? [] : ls;
};
const joinLines = (ls: string[]) => (ls.length ? ls.join('\n') + '\n' : '');

/** runs one command with the given input; returns its output and errors */
function one(s: State, argv: string[], input: string | null): { out: string; err: string } {
  const [cmd, ...args] = argv;
  const flags = args.filter((a) => /^-[a-zA-Z]+$/.test(a));
  const plain = args.filter((a) => !/^-[a-zA-Z]+$/.test(a));
  const err = (m: string) => ({ out: '', err: m });
  const readFile = (p: string): string | { error: string } => {
    const n = get(s.root, resolve(s.cwd, p));
    if (!n) return { error: `${cmd}: ${p}: No such file or directory` };
    if (n.kind === 'dir') return { error: `${cmd}: ${p}: Is a directory` };
    return n.text;
  };
  /** the text a filter works on: its file argument, or what came through the pipe */
  const source = (fileArgs: string[]): string | { error: string } => {
    if (fileArgs.length) {
      let all = '';
      for (const f of fileArgs) {
        const t = readFile(f);
        if (typeof t !== 'string') return t;
        all += t;
      }
      return all;
    }
    return input ?? '';
  };
  switch (cmd) {
    case 'pwd':
      return { out: '/' + s.cwd.join('/') + '\n', err: '' };
    case 'ls': {
      const target = plain[0] ?? '.';
      const n = get(s.root, resolve(s.cwd, target));
      if (!n) return err(`ls: cannot access '${target}': No such file or directory`);
      if (n.kind === 'file') return { out: target + '\n', err: '' };
      const names = Object.keys(n.children).sort().map((k) => (n.children[k].kind === 'dir' ? k + '/' : k));
      return { out: joinLines(flags.includes('-a') ? ['./', '../', ...names] : names), err: '' };
    }
    case 'cd': {
      const parts = resolve(s.cwd, plain[0] ?? '~');
      const n = get(s.root, parts);
      if (!n) return err(`bash: cd: ${plain[0]}: No such file or directory`);
      if (n.kind !== 'dir') return err(`bash: cd: ${plain[0]}: Not a directory`);
      s.cwd = parts;
      return { out: '', err: '' };
    }
    case 'mkdir': {
      if (!plain.length) return err('mkdir: missing operand');
      for (const p of plain) {
        const parts = resolve(s.cwd, p);
        let n: Node = s.root;
        for (const [i, part] of parts.entries()) {
          if (n.kind !== 'dir') return err(`mkdir: cannot create directory '${p}': Not a directory`);
          if (!n.children[part]) {
            if (i < parts.length - 1 && !flags.includes('-p')) return err(`mkdir: cannot create directory '${p}': No such file or directory`);
            n.children[part] = { kind: 'dir', children: {} };
          } else if (i === parts.length - 1 && !flags.includes('-p')) return err(`mkdir: cannot create directory '${p}': File exists`);
          n = n.children[part];
        }
      }
      return { out: '', err: '' };
    }
    case 'touch': {
      for (const p of plain) {
        const parts = resolve(s.cwd, p);
        const dir = parentOf(s.root, parts);
        if (!dir || dir.kind !== 'dir') return err(`touch: cannot touch '${p}': No such file or directory`);
        dir.children[parts.at(-1)!] ??= { kind: 'file', text: '' };
      }
      return { out: '', err: '' };
    }
    case 'cat': {
      const t = source(plain);
      return typeof t === 'string' ? { out: t, err: '' } : err(t.error);
    }
    case 'echo':
      return { out: plain.join(' ') + '\n', err: '' };
    case 'head':
    case 'tail': {
      const ni = args.indexOf('-n');
      const n = ni >= 0 ? Number(args[ni + 1]) : 10;
      const files = args.filter((a, i) => a !== '-n' && !(ni >= 0 && i === ni + 1) && !/^-[a-zA-Z]+$/.test(a));
      const t = source(files);
      if (typeof t !== 'string') return err(t.error);
      const ls = lines(t);
      return { out: joinLines(cmd === 'head' ? ls.slice(0, n) : ls.slice(-n)), err: '' };
    }
    case 'wc': {
      const t = source(plain);
      if (typeof t !== 'string') return err(t.error);
      const n = lines(t).length;
      const w = t.split(/\s+/).filter(Boolean).length;
      const name = plain[0] ? ` ${plain[0]}` : '';
      return { out: flags.includes('-l') ? `${n}${name}\n` : `${n} ${w} ${t.length}${name}\n`, err: '' };
    }
    case 'grep': {
      const [pattern, ...files] = plain;
      if (pattern === undefined) return err('Usage: grep [OPTION]... PATTERNS [FILE]...');
      const t = source(files);
      if (typeof t !== 'string') return err(t.error.replace(/^grep/, 'grep'));
      const i = flags.some((f) => f.includes('i'));
      const v = flags.some((f) => f.includes('v'));
      let rx: RegExp;
      try {
        rx = new RegExp(pattern, i ? 'i' : '');
      } catch {
        return err(`grep: Invalid regular expression`);
      }
      const hits = lines(t).filter((x) => rx.test(x) !== v);
      return { out: flags.some((f) => f.includes('c')) ? `${hits.length}\n` : joinLines(hits), err: '' };
    }
    case 'sort': {
      const t = source(plain);
      if (typeof t !== 'string') return err(t.error);
      const ls = lines(t);
      const numeric = flags.some((f) => f.includes('n'));
      ls.sort(numeric ? (a, b) => parseFloat(a) - parseFloat(b) : (a, b) => (a < b ? -1 : a > b ? 1 : 0));
      if (flags.some((f) => f.includes('r'))) ls.reverse();
      return { out: joinLines(ls), err: '' };
    }
    case 'uniq': {
      const t = source(plain);
      if (typeof t !== 'string') return err(t.error);
      const out: [string, number][] = [];
      for (const x of lines(t)) {
        if (out.length && out.at(-1)![0] === x) out.at(-1)![1]++;
        else out.push([x, 1]);
      }
      return { out: joinLines(out.map(([x, n]) => (flags.includes('-c') ? `${String(n).padStart(7)} ${x}` : x))), err: '' };
    }
    case 'cut': {
      const d = args.find((a) => a.startsWith('-d'));
      const f = args.find((a) => a.startsWith('-f'));
      if (!d || !f) return err('cut: you must specify a delimiter with -d and a field with -f, e.g. cut -d, -f2');
      const delim = d.slice(2) || ',';
      const field = Number(f.slice(2)) - 1;
      const t = source(plain.filter((a) => a !== d && a !== f));
      if (typeof t !== 'string') return err(t.error);
      return { out: joinLines(lines(t).map((x) => x.split(delim)[field] ?? '')), err: '' };
    }
    case 'cp':
    case 'mv': {
      if (plain.length < 2) return err(`${cmd}: missing file operand`);
      const [from, to] = plain;
      const src = get(s.root, resolve(s.cwd, from));
      if (!src) return err(`${cmd}: cannot stat '${from}': No such file or directory`);
      if (src.kind === 'dir' && cmd === 'cp' && !flags.includes('-r')) return err(`cp: -r not specified; omitting directory '${from}'`);
      let toParts = resolve(s.cwd, to);
      const target = get(s.root, toParts);
      if (target && target.kind === 'dir') toParts = [...toParts, resolve(s.cwd, from).at(-1)!];
      const dir = parentOf(s.root, toParts);
      if (!dir || dir.kind !== 'dir') return err(`${cmd}: cannot create '${to}': No such file or directory`);
      dir.children[toParts.at(-1)!] = structuredClone(src);
      if (cmd === 'mv') {
        const fromParts = resolve(s.cwd, from);
        const fromDir = parentOf(s.root, fromParts);
        if (fromDir && fromDir.kind === 'dir') delete fromDir.children[fromParts.at(-1)!];
      }
      return { out: '', err: '' };
    }
    case 'rm': {
      if (!plain.length) return err('rm: missing operand');
      for (const p of plain) {
        const parts = resolve(s.cwd, p);
        const n = get(s.root, parts);
        if (!n) return err(`rm: cannot remove '${p}': No such file or directory`);
        if (n.kind === 'dir' && !flags.some((f) => f.includes('r'))) return err(`rm: cannot remove '${p}': Is a directory`);
        const dir = parentOf(s.root, parts);
        if (dir && dir.kind === 'dir') delete dir.children[parts.at(-1)!];
        if (s.cwd.join('/').startsWith(parts.join('/'))) s.cwd = parts.slice(0, -1);
      }
      return { out: '', err: '' };
    }
    default:
      return err(`bash: ${cmd}: command not found`);
  }
}

function exec(prev: State, raw: string, l: 'en' | 'id'): State {
  const s: State = structuredClone(prev);
  const cmd = raw.trim();
  if (!cmd) return prev;
  s.lines.push({ text: `${show(s.cwd)}$ ${cmd}`, kind: 'cmd' });
  if (cmd === 'clear') return { ...s, lines: [] };
  if (cmd === 'help') {
    s.lines.push({ text: T[l].help, kind: 'tip' });
    return s;
  }
  // redirection at the end: > file or >> file
  const redirect = cmd.match(/\s(>>?)\s*(\S+)\s*$/);
  const body = redirect ? cmd.slice(0, redirect.index).trim() : cmd;
  let input: string | null = null;
  for (const stage of splitPipes(body)) {
    const argv = words(stage, s.root, s.cwd);
    if (!argv.length) continue;
    const r = one(s, argv, input);
    if (r.err) {
      s.lines.push({ text: r.err, kind: 'err' });
      return s;
    }
    input = r.out;
  }
  if (redirect) {
    const parts = resolve(s.cwd, redirect[2]);
    const dir = parentOf(s.root, parts);
    if (!dir || dir.kind !== 'dir') s.lines.push({ text: `bash: ${redirect[2]}: No such file or directory`, kind: 'err' });
    else {
      const old = dir.children[parts.at(-1)!];
      const before = redirect[1] === '>>' && old && old.kind === 'file' ? old.text : '';
      dir.children[parts.at(-1)!] = { kind: 'file', text: before + (input ?? '') };
    }
  } else if (input) s.lines.push({ text: input.replace(/\n$/, ''), kind: 'out' });
  return s;
}

function Tree({ node, path, cwd, depth = 0 }: { node: Node & { kind: 'dir' }; path: string[]; cwd: string[]; depth?: number }) {
  return (
    <ul className={depth ? undefined : 'shellsim-tree'}>
      {Object.keys(node.children)
        .sort()
        .map((k) => {
          const child = node.children[k];
          const p = [...path, k];
          const here = child.kind === 'dir' && p.join('/') === cwd.join('/');
          return (
            <li key={k} className={here ? 'is-here' : undefined}>
              <span className={child.kind === 'dir' ? 'is-dir' : undefined}>
                {child.kind === 'dir' ? `${k}/` : k}
                {here && <span className="here-mark"> ← pwd</span>}
              </span>
              {child.kind === 'dir' && Object.keys(child.children).length > 0 && <Tree node={child} path={p} cwd={cwd} depth={depth + 1} />}
            </li>
          );
        })}
    </ul>
  );
}

export default function ShellSim({ l, mode }: { l: 'en' | 'id'; mode: Mode }) {
  const [s, setS] = useState<State>(() => start(mode, l));
  const [text, setText] = useState('');
  const [history, setHistory] = useState<string[]>([]);
  const [hi, setHi] = useState(-1);
  const inputRef = useRef<HTMLInputElement>(null);
  const logRef = useRef<HTMLPreElement>(null);
  const t = T[l];
  const submit = (e: FormEvent) => {
    e.preventDefault();
    if (!text.trim()) return;
    setS((p) => exec(p, text, l));
    setHistory((h) => [...h, text]);
    setHi(-1);
    setText('');
    requestAnimationFrame(() => logRef.current?.scrollTo({ top: logRef.current.scrollHeight }));
  };
  const home = get(s.root, HOME) as Node & { kind: 'dir' };
  return (
    <div className="gitsim shellsim" role="group" aria-label={t.title}>
      <p className="gitsim-title">{t.title}</p>
      <div className="shellsim-grid">
        <pre className="gitsim-log" ref={logRef} aria-live="polite">
          {s.lines.map((x, i) => (
            <span key={i} className={`gs-${x.kind}`}>
              {x.text}
              {'\n'}
            </span>
          ))}
        </pre>
        <section className="gitsim-area shellsim-files" aria-label={t.tree}>
          <h4>{t.tree}: ~/</h4>
          <Tree node={home} path={HOME} cwd={s.cwd} />
        </section>
      </div>
      <form className="gitsim-form" onSubmit={submit}>
        <span aria-hidden="true">{show(s.cwd)}$</span>
        <input
          ref={inputRef}
          value={text}
          onChange={(e) => setText(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === 'ArrowUp' && history.length) {
              e.preventDefault();
              const n = hi < 0 ? history.length - 1 : Math.max(0, hi - 1);
              setHi(n);
              setText(history[n]);
            } else if (e.key === 'ArrowDown' && hi >= 0) {
              e.preventDefault();
              const n = hi + 1;
              setHi(n >= history.length ? -1 : n);
              setText(n >= history.length ? '' : history[n]);
            }
          }}
          aria-label={t.input}
          placeholder={t.input}
          spellCheck={false}
          autoCapitalize="off"
          autoComplete="off"
        />
        <button type="submit" className="btn small">
          {t.run}
        </button>
      </form>
      <p className="gitsim-chips">
        <span>{t.tryThese}</span>
        {SUGGEST[mode].map((c) => (
          <button key={c} type="button" className="chip" onClick={() => { setText(c); inputRef.current?.focus(); }}>
            <code>{c}</code>
          </button>
        ))}
        <button type="button" className="chip chip-reset" onClick={() => { setS(start(mode, l)); setHistory([]); setText(''); }}>
          {t.reset}
        </button>
      </p>
    </div>
  );
}

/** for the tests */
export const shellStart = start;
export const shellExec = exec;

export const ShellSimFiles = ({ l }: { l: 'en' | 'id' }) => <ShellSim l={l} mode="files" />;
export const ShellSimPipes = ({ l }: { l: 'en' | 'id' }) => <ShellSim l={l} mode="pipes" />;
