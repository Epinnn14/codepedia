/**
 * console.log formatting close to Node.js's util.inspect, so JavaScript and TypeScript
 * examples print what learners see in a terminal: [ 1, 2, 3 ], { a: 1 }, Map(1) { 'a' => 1 }.
 */
const IDENT = /^[A-Za-z_$][\w$]*$/;

/** Single quotes, or double quotes / backticks when that avoids escaping, as Node does. */
function quote(s: string) {
  const q = !s.includes("'") ? "'" : !s.includes('"') ? '"' : !s.includes('`') && !s.includes('${') ? '`' : "'";
  const esc = s.replace(/\\/g, '\\\\').replace(/\n/g, '\\n').replace(/\t/g, '\\t');
  return q + (q === "'" ? esc.replace(/'/g, "\\'") : esc) + q;
}

const BREAK = 80;

/** Node prints long arrays of short items in aligned columns (util.inspect's groupArrayElements). */
function group(output: string[], value: unknown[], indent: number): string[] {
  let total = 0;
  let maxLen = 0;
  let n = output.length;
  if (output[n - 1]?.startsWith('... ')) n--;
  const lens = output.slice(0, n).map((o) => o.length);
  for (const len of lens) {
    total += len + 2;
    if (len > maxLen) maxLen = len;
  }
  const actualMax = maxLen + 2;
  if (!(actualMax * 3 + indent < BREAK && (total / actualMax > 5 || maxLen <= 6))) return output;
  const bias = Math.sqrt(actualMax - total / output.length);
  const biasedMax = Math.max(actualMax - 3 - bias, 1);
  const columns = Math.min(Math.round(Math.sqrt(2.5 * biasedMax * n) / biasedMax), Math.floor((BREAK - indent) / actualMax), 3 * 4, 15);
  if (columns <= 1) return output;
  const colWidth: number[] = [];
  for (let i = 0; i < columns; i++) {
    let w = 0;
    for (let j = i; j < n; j += columns) if (lens[j] > w) w = lens[j];
    colWidth.push(w + 2);
  }
  const numeric = value.every((x) => typeof x === 'number' || typeof x === 'bigint');
  const rows: string[] = [];
  for (let i = 0; i < n; i += columns) {
    const max = Math.min(i + columns, n);
    let row = '';
    let j = i;
    for (; j < max - 1; j++) row += numeric ? `${output[j]}, `.padStart(colWidth[j - i]) : `${output[j]}, `.padEnd(colWidth[j - i]);
    row += numeric ? output[j].padStart(colWidth[j - i] - 2) : output[j];
    rows.push(row);
  }
  if (n < output.length) rows.push(output[n]);
  return rows;
}

function inner(v: unknown, depth: number, seen: Set<unknown>): string {
  if (typeof v === 'string') return quote(v);
  if (typeof v === 'number') return Object.is(v, -0) ? '-0' : String(v);
  if (typeof v === 'bigint') return `${v}n`;
  if (typeof v === 'symbol') return v.toString();
  if (v === undefined) return 'undefined';
  if (v === null) return 'null';
  if (typeof v === 'boolean') return String(v);
  if (typeof v === 'function') {
    const isClass = /^class\b/.test(Function.prototype.toString.call(v));
    return isClass ? `[class ${v.name || '(anonymous)'}]` : `[Function: ${v.name || '(anonymous)'}]`;
  }
  if (seen.has(v)) return '[Circular *1]';
  if (v instanceof Date) return isNaN(v.getTime()) ? 'Invalid Date' : v.toISOString();
  if (v instanceof RegExp) return String(v);
  if (v instanceof Error) return v.stack?.split('\n')[0] ?? `${v.name}: ${v.message}`;
  if (v instanceof Promise) return 'Promise { <pending> }';
  if (depth > 2) return Array.isArray(v) ? '[Array]' : '[Object]';
  seen.add(v);
  try {
    let parts: string[];
    let open: string;
    let close: string;
    const typed = ArrayBuffer.isView(v) && !(v instanceof DataView) ? (v as unknown as ArrayLike<number | bigint> & { constructor: { name: string } }) : null;
    if (typed) {
      parts = Array.from(typed, (x) => inner(x, depth + 1, seen));
      if (parts.length > 100) parts = [...parts.slice(0, 100), `... ${parts.length - 100} more items`];
      open = `${typed.constructor.name}(${typed.length}) [`;
      close = ']';
    } else if (Array.isArray(v)) {
      parts = [];
      let holes = 0;
      for (let i = 0; i < v.length; i++) {
        if (!(i in v)) {
          holes++;
          continue;
        }
        if (holes) parts.push(`<${holes} empty item${holes > 1 ? 's' : ''}>`), (holes = 0);
        parts.push(inner(v[i], depth + 1, seen));
      }
      if (holes) parts.push(`<${holes} empty item${holes > 1 ? 's' : ''}>`);
      if (parts.length > 100) parts = [...parts.slice(0, 100), `... ${parts.length - 100} more items`];
      open = '[';
      close = ']';
    } else if (v instanceof Map) {
      parts = [...v].map(([k, x]) => `${inner(k, depth + 1, seen)} => ${inner(x, depth + 1, seen)}`);
      open = `Map(${v.size}) {`;
      close = '}';
    } else if (v instanceof Set) {
      parts = [...v].map((x) => inner(x, depth + 1, seen));
      open = `Set(${v.size}) {`;
      close = '}';
    } else {
      const ctor = Object.getPrototypeOf(v)?.constructor;
      const name = ctor && ctor !== Object ? ctor.name : Object.getPrototypeOf(v) === null ? '[Object: null prototype]' : '';
      parts = Object.keys(v as object).map((k) => `${IDENT.test(k) ? k : quote(k)}: ${inner((v as Record<string, unknown>)[k], depth + 1, seen)}`);
      open = name ? `${name} {` : '{';
      close = '}';
      if (!parts.length) return name ? `${name} {}` : '{}';
    }
    if (!parts.length) return open.endsWith('{') ? `${open}}` : open === '[' ? '[]' : `${open}]`;
    const indent = depth * 2;
    const entries = parts.length;
    if ((Array.isArray(v) || typed) && entries > 6) parts = group(parts, Array.from(v as ArrayLike<unknown>), indent);
    if (entries === parts.length) {
      // util.inspect's isBelowBreakLength: fits in 80 columns, counting separators and indent
      const width = parts.reduce((a, p) => a + p.length, 0) + parts.length * 2 + indent + open.length + 10;
      const one = parts.join(', ');
      if (width <= BREAK && !one.includes('\n')) return `${open} ${one} ${close}`;
    }
    const pad = '\n' + ' '.repeat(indent);
    return `${open}${pad}  ${parts.join(`,${pad}  `)}${pad}${close}`;
  } finally {
    seen.delete(v);
  }
}

export function inspect(v: unknown): string {
  return inner(v, 0, new Set());
}

/** console.log(a, b, …): strings as they are, everything else inspected; %s %d %i %f %o %O %j */
export function formatArgs(args: unknown[]): string {
  if (typeof args[0] === 'string' && /%[sdifoOjc%]/.test(args[0])) {
    let i = 1;
    const head = args[0].replace(/%([sdifoOjc%])/g, (m, f: string) => {
      if (f === '%') return '%';
      if (i >= args.length) return m;
      const a = args[i++];
      if (f === 's') return typeof a === 'string' ? a : inspect(a);
      if (f === 'd' || f === 'i') return String(f === 'i' ? Math.trunc(Number(a)) : Number(a));
      if (f === 'f') return String(Number(a));
      if (f === 'j') return JSON.stringify(a);
      if (f === 'c') return '';
      return inspect(a);
    });
    return [head, ...args.slice(i).map((a) => (typeof a === 'string' ? a : inspect(a)))].join(' ');
  }
  return args.map((a) => (typeof a === 'string' ? a : inspect(a))).join(' ');
}
