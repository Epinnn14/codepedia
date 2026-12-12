/// <reference lib="webworker" />
import { ConsoleStdout, File, OpenFile, PreopenDirectory, WASI } from '@bjorn3/browser_wasi_shim';
import { RubyVM } from '@ruby/wasm-wasi';
import { done, rtIn, type RunRequest, say } from './protocol';
import { tidyRubyError } from './ruby-tidy';

let modP: Promise<WebAssembly.Module> | null = null;

onmessage = async (e: MessageEvent<RunRequest>) => {
  const { code, stdin, base } = e.data;
  try {
    if (!modP) say('Getting Ruby ready (30 MB the first time, then it works offline)…');
    const mod = await (modP ??= WebAssembly.compileStreaming(fetch(rtIn(base, 'ruby/ruby+stdlib.wasm'))));
    let out = '';
    let err = '';
    const d1 = new TextDecoder();
    const d2 = new TextDecoder();
    const fds = [
      new OpenFile(new File(new TextEncoder().encode(stdin))),
      new ConsoleStdout((b) => (out += d1.decode(b, { stream: true }))),
      new ConsoleStdout((b) => (err += d2.decode(b, { stream: true }))),
      new PreopenDirectory('/', new Map([['main.rb', new File(new TextEncoder().encode(code))]])),
    ];
    const wasi = new WASI(['ruby', 'main.rb'], [], fds);
    // a fresh interpreter for every run
    const { vm } = await RubyVM.instantiateModule({ module: mod, wasip1: wasi });
    say('Running…', true);
    let ok = true;
    try {
      vm.eval('$0 = "main.rb"; begin; load "/main.rb"; ensure; $stdout.flush; $stderr.flush; end');
    } catch (x) {
      ok = false;
      err += tidyRubyError(String((x as Error)?.message ?? x));
    }
    done({ stdout: out, stderr: err, ok });
  } catch (x) {
    done({ stdout: '', stderr: `Ruby could not start: ${String(x)}`, ok: false });
  }
};
