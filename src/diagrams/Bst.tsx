import { Svg, Txt } from './parts';

const T = {
  en: { title: 'Searching a binary search tree for 7: left when smaller, right when larger', path: 'the search for 7: 8, then 3, then 6, then 7 (4 steps of 9 nodes)', smaller: 'smaller', larger: 'larger' },
  id: { title: 'Mencari 7 di binary search tree: ke kiri jika lebih kecil, ke kanan jika lebih besar', path: 'pencarian 7: 8, lalu 3, lalu 6, lalu 7 (4 langkah dari 9 node)', smaller: 'lebih kecil', larger: 'lebih besar' },
};

const NODES: Record<number, [number, number]> = { 8: [330, 40], 3: [190, 105], 10: [470, 105], 1: [120, 170], 6: [260, 170], 14: [540, 170], 4: [220, 235], 7: [300, 235], 13: [500, 235] };
const EDGES = [[8, 3], [8, 10], [3, 1], [3, 6], [10, 14], [6, 4], [6, 7], [14, 13]];
const PATH = [8, 3, 6, 7];

export default function Bst({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const r = 19;
  const onPath = (a: number, b: number) => PATH.includes(a) && PATH.includes(b) && PATH.indexOf(b) === PATH.indexOf(a) + 1;
  return (
    <Svg w={660} h={300} title={s.title}>
      {EDGES.map(([a, b]) => (
        <line key={`${a}-${b}`} x1={NODES[a][0]} y1={NODES[a][1]} x2={NODES[b][0]} y2={NODES[b][1]} className={onPath(a, b) ? 'd-tree-edge is-on' : 'd-tree-edge'} />
      ))}
      {Object.entries(NODES).map(([v, [x, y]]) => (
        <g key={v} className={`d-box ${PATH.includes(Number(v)) ? 'd-accent' : 'd-plain'}`}>
          <circle cx={x} cy={y} r={r} className="d-node" />
          <text x={x} y={y + 5} textAnchor="middle" className="d-mono">{v}</text>
        </g>
      ))}
      <Txt x={238} y={66} anchor="end">{s.smaller}</Txt>
      <Txt x={422} y={66}>{s.larger}</Txt>
      <Txt x={20} y={288}>{s.path}</Txt>
    </Svg>
  );
}
