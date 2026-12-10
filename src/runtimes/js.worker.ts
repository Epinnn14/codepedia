/// <reference lib="webworker" />
import { execJs } from './js-exec';
import { done, type RunRequest, say } from './protocol';

onmessage = async (e: MessageEvent<RunRequest>) => {
  say('Running…', true);
  const r = await execJs(e.data.code, e.data.stdin, 'main.js');
  done(r);
};
