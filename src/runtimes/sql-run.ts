/**
 * Runs SQL for the lessons with SQLite (sql.js): every run starts from a fresh copy of the sample
 * shop (sql-sample.sql), then the statements run one by one. A query prints its rows as a table,
 * like psql; INSERT, UPDATE and DELETE say how many rows they changed. The page's worker and the
 * content checks (scripts/runners.mjs) share this, so lesson outputs match what the page prints.
 */
interface Statement {
  getColumnNames(): string[];
  step(): boolean;
  get(): unknown[];
  getSQL(): string;
  free(): boolean;
}
interface Db {
  run(sql: string): void;
  iterateStatements(sql: string): Iterable<Statement>;
  getRowsModified(): number;
  close(): void;
}
export interface SqlJs {
  Database: new () => Db;
}

const cell = (v: unknown) => (v === null || v === undefined ? 'NULL' : v instanceof Uint8Array ? `<${v.length} bytes>` : String(v));

export function table(columns: string[], rows: unknown[][]): string {
  const text = rows.map((r) => r.map(cell));
  const w = columns.map((c, i) => Math.max(c.length, ...text.map((r) => r[i].length)));
  const line = (cells: string[]) => cells.map((c, i) => c.padEnd(w[i])).join(' | ').trimEnd();
  const out = [line(columns), w.map((n) => '-'.repeat(n)).join('-+-'), ...text.map(line)];
  out.push(`(${rows.length} ${rows.length === 1 ? 'row' : 'rows'})`);
  return out.join('\n') + '\n';
}

export function runSql(SQL: SqlJs, sample: string, code: string): { stdout: string; stderr: string; ok: boolean } {
  const db = new SQL.Database();
  let stdout = '';
  try {
    db.run('PRAGMA foreign_keys = ON;');
    db.run(sample);
    for (const stmt of db.iterateStatements(code)) {
      try {
        const columns = stmt.getColumnNames();
        const rows: unknown[][] = [];
        while (stmt.step()) rows.push(stmt.get());
        // EXPLAIN QUERY PLAN: only the steps, as the sqlite3 shell shows them
        if (columns.join() === 'id,parent,notused,detail') stdout += (stdout ? '\n' : '') + ['QUERY PLAN', ...rows.map((r) => `\`--${String(r[3])}`)].join('\n') + '\n';
        else if (columns.length) stdout += (stdout ? '\n' : '') + table(columns, rows);
        else {
          const verb = stmt.getSQL().trim().match(/^(insert|update|delete)\b/i)?.[1].toUpperCase();
          if (verb) {
            const n = db.getRowsModified();
            stdout += (stdout ? '\n' : '') + `${verb}: ${n} ${n === 1 ? 'row' : 'rows'} changed\n`;
          }
        }
      } finally {
        stmt.free();
      }
    }
    return { stdout, stderr: '', ok: true };
  } catch (e) {
    return { stdout, stderr: `Error: ${(e as Error).message}\n`, ok: false };
  } finally {
    db.close();
  }
}
