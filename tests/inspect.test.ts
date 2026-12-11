// @vitest-environment node
import { inspect as node } from 'node:util';
import { describe, expect, it } from 'vitest';
import { formatArgs, inspect } from '../src/runtimes/inspect';

class Point {
  constructor(
    public x: number,
    public y: number,
  ) {}
}

const SAMPLES: [string, unknown][] = [
  ['string', 'it\'s'],
  ['numbers', [1, -0, 2.5, NaN, Infinity]],
  ['nested', { a: 1, b: [1, 2, { c: 'x' }], 'two words': true }],
  ['map', new Map<unknown, unknown>([['a', 1], [2, [3]]])],
  ['set', new Set([1, 'b'])],
  ['class instance', new Point(1, 2)],
  ['empty', [[], {}]],
  ['null and undefined', [null, undefined]],
  ['bigint', 10n ** 20n],
  ['holes', [1, , 3]], // eslint-disable-line no-sparse-arrays
  ['function', function named() {}],
  ['class', Point],
  ['long array', Array.from({ length: 30 }, (_, i) => i * 1000)],
  ['quotes', ['say "hi"', `both ' and "`, 'all \' " `', 'tab\there']],
  ['words', ['mango', 'salak', 'durian', 'apple', 'kiwi', 'fig', 'banana', 'jackfruit']],
  ['matrix', [[1, 2, 3], [4, 5, 6], [7, 8, 9]]],
  ['records', Array.from({ length: 7 }, (_, i) => ({ id: i, name: `task ${i}`, done: i % 2 === 0 }))],
  ['deep', { a: { b: { c: { d: { e: 1 } } } } }],
  ['big object', { name: 'Sari', city: 'Bandung', email: 'sari@example.com', tags: ['a', 'b', 'c'], active: true, score: 99.5 }],
  ['hundreds', Array.from({ length: 120 }, (_, i) => i)],
  ['nested long', { list: Array.from({ length: 12 }, (_, i) => `item-${i}`), counts: new Map([['x', 1], ['y', 2]]) }],
  ['mixed', [1, 'two', { three: 3 }, [4], null, undefined, true, 8n]],
  ['set of many', new Set(Array.from({ length: 10 }, (_, i) => i * i))],
  ['typed array', new Uint8Array([195, 169, 32, 226, 152, 149, 10])],
  ['short typed array', new Float64Array([1.5, 2])],
  ['empty typed array', new Int32Array(0)],
];

describe('console.log formatting matches Node', () => {
  for (const [name, v] of SAMPLES) {
    it(name, () => expect(inspect(v)).toBe(node(v)));
  }

  it('prints strings as they are and other values inspected', () => {
    expect(formatArgs(['total:', 3, 'ok'])).toBe('total: 3 ok');
    expect(formatArgs(['%s has %d items', 'cart', 4])).toBe('cart has 4 items');
  });
});
