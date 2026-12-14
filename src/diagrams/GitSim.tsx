import { type FormEvent, useMemo, useRef, useState } from 'react';

/**
 * A practice terminal with a tiny simulation of Git: edit, add, commit, status, log, branch, switch
 * and merge, drawn as the three places (basic) or as a commit graph (branch). Nothing touches the
 * learner's computer; Git's own messages stay in English, as they are in a real terminal.
 */
type Mode = 'basic' | 'branch';
interface Commit {
  id: string;
  msg: string;
  parents: string[];
  lane: number;
  n: number;
}
interface State {
  commits: Commit[];
  branches: Record<string, string | null>;
  lanes: Record<string, number>;
  head: string;
  tracked: string[];
  modified: string[];
  staged: string[];
  lines: { text: string; kind: 'cmd' | 'out' | 'err' | 'tip' }[];
}

const T = {
  en: {
    title: 'Practice terminal (a simulation of Git, nothing on your computer changes)',
    input: 'Type a command and press Enter',
    run: 'Run',
    tryThese: 'Try:',
    reset: 'Start over',
    working: 'Working folder',
    staging: 'Staging area',
    history: 'History',
    empty: 'empty',
    graph: 'Commit graph',
    unknown: 'This practice terminal knows: edit FILE, git status, git add, git commit -m "...", git log, git branch, git switch, git checkout, git merge, clear, help.',
    edited: (f: string) => `(you changed ${f} in your editor)`,
    welcomeBasic: 'Start with: edit main.py',
    welcomeBranch: 'Two commits are already on main. Start with: git switch -c feature',
    noChange: 'Here every commit includes a pretend change, so you can commit without editing first.',
  },
  id: {
    title: 'Terminal latihan (simulasi Git, tidak ada yang berubah di komputermu)',
    input: 'Ketik perintah lalu tekan Enter',
    run: 'Jalankan',
    tryThese: 'Coba:',
    reset: 'Mulai lagi',
    working: 'Folder kerja',
    staging: 'Staging area',
    history: 'Riwayat',
    empty: 'kosong',
    graph: 'Grafik commit',
    unknown: 'Terminal latihan ini mengenal: edit FILE, git status, git add, git commit -m "...", git log, git branch, git switch, git checkout, git merge, clear, help.',
    edited: (f: string) => `(kamu mengubah ${f} di editor)`,
    welcomeBasic: 'Mulai dengan: edit main.py',
    welcomeBranch: 'Sudah ada dua commit di main. Mulai dengan: git switch -c feature',
    noChange: 'Di sini setiap commit sudah berisi perubahan pura-pura, jadi kamu bisa commit tanpa mengedit dulu.',
  },
};

const SUGGEST: Record<Mode, string[]> = {
  basic: ['edit main.py', 'git status', 'git add main.py', 'git commit -m "Add main.py"', 'git log --oneline'],
  branch: ['git switch -c feature', 'git commit -m "Add search"', 'git switch main', 'git commit -m "Fix title"', 'git merge feature', 'git log --oneline --graph'],
};

let seed = 7;
const hash = (n: number, msg: string) => {
  let h = 2166136261 ^ (n * 2654435761) ^ seed;
  for (const c of msg) h = Math.imul(h ^ c.charCodeAt(0), 16777619);
  return (h >>> 0).toString(16).padStart(8, '0').slice(0, 7);
};

function start(mode: Mode, l: 'en' | 'id'): State {
  const s: State = { commits: [], branches: { main: null }, lanes: { main: 0 }, head: 'main', tracked: [], modified: [], staged: [], lines: [] };
  if (mode === 'branch') {
    commit(s, 'Create the project');
    commit(s, 'Add a task list');
    s.tracked = ['main.py'];
    s.lines.push({ text: T[l].welcomeBranch, kind: 'tip' }, { text: T[l].noChange, kind: 'tip' });
  } else s.lines.push({ text: T[l].welcomeBasic, kind: 'tip' });
  return s;
}

function commit(s: State, msg: string, extraParent?: string) {
  const parent = s.branches[s.head];
  const n = s.commits.length;
  if (s.lanes[s.head] === undefined) s.lanes[s.head] = Math.max(...Object.values(s.lanes)) + 1;
  const c: Commit = { id: hash(n, msg), msg, parents: [parent, extraParent].filter((x): x is string => !!x), lane: s.lanes[s.head], n };
  s.commits.push(c);
  s.branches[s.head] = c.id;
  return c;
}

const byId = (s: State, id: string | null) => s.commits.find((c) => c.id === id);
/** every commit reachable from id, newest first */
function ancestors(s: State, id: string | null): Commit[] {
  const seen = new Set<string>();
  const stack = id ? [id] : [];
  while (stack.length) {
    const x = stack.pop()!;
    if (seen.has(x)) continue;
    seen.add(x);
    stack.push(...(byId(s, x)?.parents ?? []));
  }
  return s.commits.filter((c) => seen.has(c.id)).sort((a, b) => b.n - a.n);
}

function exec(prev: State, raw: string, mode: Mode, l: 'en' | 'id'): State {
  const s: State = structuredClone(prev);
  const out = (text: string, kind: 'out' | 'err' | 'tip' = 'out') => s.lines.push({ text, kind });
  const cmd = raw.trim().replace(/\s+/g, ' ');
  if (!cmd) return prev;
  s.lines.push({ text: `$ ${cmd}`, kind: 'cmd' });
  const msgMatch = cmd.match(/-a?m ["'](.+)["']$/);
  const words = cmd.split(' ');
  if (cmd === 'clear') return { ...s, lines: [] };
  if (cmd === 'help') {
    out(T[l].unknown, 'tip');
  } else if (words[0] === 'edit' && words[1]) {
    const f = words[1];
    if (!s.modified.includes(f)) s.modified.push(f);
    s.staged = s.staged.filter((x) => x !== f);
    out(T[l].edited(f), 'tip');
  } else if (cmd === 'git status') {
    out(`On branch ${s.head}`);
    const untracked = s.modified.filter((f) => !s.tracked.includes(f));
    const changed = s.modified.filter((f) => s.tracked.includes(f));
    if (s.staged.length) out(`Changes to be committed:\n${s.staged.map((f) => `\t${s.tracked.includes(f) ? 'modified' : 'new file'}:   ${f}`).join('\n')}`);
    if (changed.length) out(`Changes not staged for commit:\n${changed.map((f) => `\tmodified:   ${f}`).join('\n')}`);
    if (untracked.length) out(`Untracked files:\n${untracked.map((f) => `\t${f}`).join('\n')}`);
    if (!s.staged.length && !s.modified.length) out('nothing to commit, working tree clean');
  } else if (words[0] === 'git' && words[1] === 'add' && words[2]) {
    const files = words[2] === '.' || words[2] === '-A' ? [...s.modified] : words.slice(2);
    for (const f of files) {
      if (!s.modified.includes(f)) {
        out(`fatal: pathspec '${f}' did not match any files`, 'err');
        continue;
      }
      s.modified = s.modified.filter((x) => x !== f);
      if (!s.staged.includes(f)) s.staged.push(f);
    }
  } else if (words[0] === 'git' && words[1] === 'commit') {
    if (!msgMatch) out('error: add a message, for example: git commit -m "Add main.py"', 'err');
    else if (mode === 'basic' && !s.staged.length) out(s.modified.length ? 'no changes added to commit (use "git add" first)' : 'nothing to commit, working tree clean', 'err');
    else {
      const files = s.staged.length;
      s.tracked = [...new Set([...s.tracked, ...s.staged])];
      s.staged = [];
      const c = commit(s, msgMatch[1]);
      out(`[${s.head} ${c.id}] ${c.msg}${mode === 'basic' ? `\n ${files} file${files === 1 ? '' : 's'} changed` : ''}`);
    }
  } else if (words[0] === 'git' && words[1] === 'log') {
    const list = ancestors(s, s.branches[s.head]);
    if (!list.length) out(`fatal: your current branch '${s.head}' does not have any commits yet`, 'err');
    else {
      const tips = (id: string) => Object.entries(s.branches).filter(([, v]) => v === id).map(([b]) => (b === s.head ? `HEAD -> ${b}` : b));
      out(list.map((c) => `${words.includes('--graph') ? (c.parents.length > 1 ? '*   ' : '* ') : ''}${c.id}${tips(c.id).length ? ` (${tips(c.id).join(', ')})` : ''} ${c.msg}`).join('\n'));
    }
  } else if (cmd === 'git branch') {
    out(Object.keys(s.branches).map((b) => `${b === s.head ? '*' : ' '} ${b}`).join('\n'));
  } else if (words[0] === 'git' && words[1] === 'branch' && words[2] && !words[2].startsWith('-')) {
    if (s.branches[words[2]] !== undefined) out(`fatal: a branch named '${words[2]}' already exists`, 'err');
    else if (!s.branches[s.head]) out('fatal: make a first commit before creating branches', 'err');
    else s.branches[words[2]] = s.branches[s.head];
  } else if (words[0] === 'git' && (words[1] === 'switch' || words[1] === 'checkout') && words[2]) {
    const create = words[2] === '-c' || words[2] === '-b';
    const name = create ? words[3] : words[2];
    if (!name) out('error: name the branch', 'err');
    else if (create && s.branches[name] !== undefined) out(`fatal: a branch named '${name}' already exists`, 'err');
    else if (!create && s.branches[name] === undefined) out(`fatal: invalid reference: ${name}`, 'err');
    else if (s.staged.length || s.modified.some((f) => s.tracked.includes(f))) out('error: commit your changes before you switch branches', 'err');
    else {
      if (create) s.branches[name] = s.branches[s.head];
      s.head = name;
      out(create ? `Switched to a new branch '${name}'` : `Switched to branch '${name}'`);
    }
  } else if (words[0] === 'git' && words[1] === 'merge' && words[2]) {
    const other = s.branches[words[2]];
    const mine = s.branches[s.head];
    if (other === undefined) out(`merge: ${words[2]} - not something we can merge`, 'err');
    else if (words[2] === s.head || ancestors(s, mine).some((c) => c.id === other)) out('Already up to date.');
    else if (ancestors(s, other).some((c) => c.id === mine)) {
      s.branches[s.head] = other;
      out(`Updating ${mine}..${other}\nFast-forward`);
    } else {
      const c = commit(s, `Merge branch '${words[2]}'`, other!);
      out(`Merge made by the 'ort' strategy.\n[${s.head} ${c.id}] ${c.msg}`);
    }
  } else if (words[0] === 'git' && words[1] === 'init') {
    out('Reinitialized existing Git repository in /home/you/todo-app/.git/');
  } else {
    out(T[l].unknown, 'err');
  }
  return s;
}

export default function GitSim({ l, mode }: { l: 'en' | 'id'; mode: Mode }) {
  const s0 = useMemo(() => start(mode, l), [mode, l]);
  const [s, setS] = useState<State>(s0);
  const [text, setText] = useState('');
  const [history, setHistory] = useState<string[]>([]);
  const [hi, setHi] = useState(-1);
  const inputRef = useRef<HTMLInputElement>(null);
  const logRef = useRef<HTMLPreElement>(null);
  const t = T[l];
  const submit = (e: FormEvent) => {
    e.preventDefault();
    if (!text.trim()) return;
    setS((p) => exec(p, text, mode, l));
    setHistory((h) => [...h, text]);
    setHi(-1);
    setText('');
    requestAnimationFrame(() => logRef.current?.scrollTo({ top: logRef.current.scrollHeight }));
  };
  const lastCommits = ancestors(s, s.branches[s.head]).slice(0, 4);
  return (
    <div className="gitsim" role="group" aria-label={t.title}>
      <p className="gitsim-title">{t.title}</p>
      <pre className="gitsim-log" ref={logRef} aria-live="polite">
        {s.lines.map((x, i) => (
          <span key={i} className={`gs-${x.kind}`}>
            {x.text}
            {'\n'}
          </span>
        ))}
      </pre>
      <form className="gitsim-form" onSubmit={submit}>
        <span aria-hidden="true">$</span>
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
        <button type="submit" className="btn small">{t.run}</button>
      </form>
      <p className="gitsim-chips">
        <span>{t.tryThese}</span>
        {SUGGEST[mode].map((c) => (
          <button key={c} type="button" className="chip" onClick={() => { setText(c); inputRef.current?.focus(); }}>
            <code>{c}</code>
          </button>
        ))}
        <button type="button" className="chip chip-reset" onClick={() => { seed++; setS(start(mode, l)); setHistory([]); setText(''); }}>
          {t.reset}
        </button>
      </p>
      {mode === 'basic' ? (
        <div className="gitsim-areas">
          <Area title={t.working} items={s.modified} empty={t.empty} />
          <Area title={t.staging} items={s.staged} empty={t.empty} />
          <Area title={t.history} items={lastCommits.map((c) => `${c.id} ${c.msg}`)} empty={t.empty} mono />
        </div>
      ) : (
        <Graph s={s} label={t.graph} />
      )}
    </div>
  );
}

function Area({ title, items, empty, mono }: { title: string; items: string[]; empty: string; mono?: boolean }) {
  return (
    <section className="gitsim-area">
      <h4>{title}</h4>
      {items.length ? (
        <ul className={mono ? 'mono' : undefined}>
          {items.map((x) => <li key={x}><code>{x}</code></li>)}
        </ul>
      ) : (
        <p className="muted">{empty}</p>
      )}
    </section>
  );
}

function Graph({ s, label }: { s: State; label: string }) {
  const dx = 70;
  const dy = 70;
  const x = (c: Commit) => 40 + c.n * dx;
  const y = (c: Commit) => 34 + c.lane * dy;
  const lanes = Math.max(0, ...s.commits.map((c) => c.lane)) + 1;
  const w = Math.max(360, 80 + s.commits.length * dx + 120);
  const h = 40 + lanes * dy;
  const tips: Record<string, string[]> = {};
  for (const [b, id] of Object.entries(s.branches)) if (id) (tips[id] ??= []).push(b);
  const summary = `${label}: ${s.commits.length} commits; ${Object.entries(s.branches).map(([b, id]) => `${b} at ${id ?? 'nothing'}`).join(', ')}; HEAD on ${s.head}`;
  return (
    <div className="gitsim-graph">
      <svg viewBox={`0 0 ${w} ${h}`} width={w} height={h} role="img" aria-label={summary}>
        {s.commits.flatMap((c) =>
          c.parents.map((p) => {
            const pc = s.commits.find((q) => q.id === p)!;
            return <path key={`${c.id}-${p}`} d={`M${x(pc)},${y(pc)} C${x(pc) + dx / 2},${y(pc)} ${x(c) - dx / 2},${y(c)} ${x(c)},${y(c)}`} className="gs-edge" />;
          }),
        )}
        {s.commits.map((c) => (
          <g key={c.id}>
            <circle cx={x(c)} cy={y(c)} r={11} className={c.parents.length > 1 ? 'gs-node gs-merge' : 'gs-node'} />
            <text x={x(c)} y={y(c) + 26} textAnchor="middle" className="gs-id">{c.id.slice(0, 4)}</text>
            {(tips[c.id] ?? []).map((b, i) => {
              const label = b === s.head ? `HEAD → ${b}` : b;
              const tw = label.length * 6.8 + 12;
              return (
                <g key={b}>
                  <rect x={x(c) - tw / 2} y={y(c) + 32 + i * 18} width={tw} height={16} rx={4} className={b === s.head ? 'gs-tag gs-head' : 'gs-tag'} />
                  <text x={x(c)} y={y(c) + 44 + i * 18} textAnchor="middle" className="gs-tag-text">{label}</text>
                </g>
              );
            })}
          </g>
        ))}
      </svg>
    </div>
  );
}

export const GitSimBasic = ({ l }: { l: 'en' | 'id' }) => <GitSim l={l} mode="basic" />;
export const GitSimBranch = ({ l }: { l: 'en' | 'id' }) => <GitSim l={l} mode="branch" />;
