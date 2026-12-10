// php-wasm's per-version loader has no type declarations of its own
declare module '*/php_8_4.js' {
  export const dependencyFilename: string;
  export const dependenciesTotalSize: number;
  export function init(runtime: string, loader: unknown): unknown;
}
