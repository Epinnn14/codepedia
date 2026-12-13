import { Svg, Txt } from './parts';

const T = {
  en: { title: 'Breadth-first search from Home explores in rings: everything 1 road away, then 2, then 3', rings: ['start', '1 road', '2 roads', '3 roads'], queue: 'the queue hands them out in this order: Home, Market, School, Station, Park, Library' },
  id: { title: 'Breadth-first search dari Home menjelajah per lingkaran: semua yang 1 jalan jauhnya, lalu 2, lalu 3', rings: ['awal', '1 jalan', '2 jalan', '3 jalan'], queue: 'queue mengeluarkannya dengan urutan ini: Home, Market, School, Station, Park, Library' },
};

const NODES: Record<string, [number, number, number]> = {
  Home: [90, 130, 0], Market: [250, 70, 1], School: [250, 190, 1], Station: [420, 40, 2], Park: [420, 160, 2], Library: [580, 160, 3],
};
const EDGES = [['Home', 'Market'], ['Home', 'School'], ['Market', 'Station'], ['Market', 'Park'], ['School', 'Park'], ['Park', 'Library']];

export default function Bfs({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const rings = [90, 250, 420, 580];
  return (
    <Svg w={680} h={290} title={s.title}>
      {rings.map((x, d) => (
        <g key={d}>
          <rect x={x - 62} y={12} width={124} height={218} rx={10} className={d % 2 ? 'd-lane' : 'd-lane d-lane-alt'} />
          <Txt x={x} y={250} kind="label" anchor="middle">{s.rings[d]}</Txt>
        </g>
      ))}
      {EDGES.map(([a, b]) => (
        <line key={a + b} x1={NODES[a][0]} y1={NODES[a][1]} x2={NODES[b][0]} y2={NODES[b][1]} className="d-tree-edge" />
      ))}
      {Object.entries(NODES).map(([name, [x, y, d]]) => (
        <g key={name} className={`d-box ${d === 0 ? 'd-accent' : 'd-plain'}`}>
          <rect x={x - 46} y={y - 16} width={92} height={32} rx={16} />
          <text x={x} y={y + 5} textAnchor="middle" className="d-label">{name}</text>
        </g>
      ))}
      <Txt x={340} y={270} anchor="middle">{s.queue}</Txt>
    </Svg>
  );
}
