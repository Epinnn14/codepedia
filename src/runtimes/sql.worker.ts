/// <reference lib="webworker" />
import initSqlJs from 'sql.js';
import { done, rtIn, type RunRequest, say } from './protocol';
import SAMPLE from './sql-sample.sql?raw';
import { runSql, type SqlJs } from './sql-run';

let sql: Promise<SqlJs> | null = null;

onmessage = async (e: MessageEvent<RunRequest>) => {
  const { code, base } = e.data;
  try {
    say('Loading SQLite…');
    const SQL = await (sql ??= initSqlJs({ locateFile: () => rtIn(base, 'sql/sql-wasm.wasm') }) as unknown as Promise<SqlJs>);
    say('Running…', true);
    done(runSql(SQL, SAMPLE, code));
  } catch (x) {
    done({ stdout: '', stderr: `SQLite could not start: ${String(x)}`, ok: false });
  }
};
