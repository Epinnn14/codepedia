import { Arrow, Svg, Txt } from './parts';

const T = {
  en: { title: 'Merge sort: split until every piece has one item, then merge sorted pieces', split: 'split', merge: 'merge' },
  id: { title: 'Merge sort: pecah sampai setiap potongan berisi satu item, lalu gabungkan potongan yang sudah urut', split: 'pecah', merge: 'gabung' },
};

const ROWS: { pieces: number[][]; kind: 'plain' | 'accent' }[] = [
  { pieces: [[38, 27, 43, 3]], kind: 'plain' },
  { pieces: [[38, 27], [43, 3]], kind: 'plain' },
  { pieces: [[38], [27], [43], [3]], kind: 'plain' },
  { pieces: [[27, 38], [3, 43]], kind: 'accent' },
  { pieces: [[3, 27, 38, 43]], kind: 'accent' },
];

export default function MergeSort({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const w = 40;
  // pieces sit centred over the single items they came from, which are 62 apart
  const X: Record<number, number[]> = { 0: [183], 1: [161, 285], 2: [150, 212, 274, 336], 3: [161, 285], 4: [183] };
  const x = (row: number, j: number) => X[row][j];
  return (
    <Svg w={600} h={330} title={s.title}>
      {ROWS.map((r, k) => {
        const y = 14 + k * 62;
        return (
          <g key={k}>
            <Txt x={20} y={y + 24} kind="row">{k === 0 ? '' : k <= 2 ? s.split : s.merge}</Txt>
            {r.pieces.map((p, j) => (
              <g key={j} className={`d-box d-${r.kind}`}>
                {p.map((v, i) => (
                  <g key={i}>
                    <rect x={x(k, j) + i * w} y={y} width={w} height={34} />
                    <text x={x(k, j) + i * w + w / 2} y={y + 22} textAnchor="middle" className="d-mono">{v}</text>
                  </g>
                ))}
              </g>
            ))}
            {k < ROWS.length - 1 && <Arrow x1={130} y1={y + 36} x2={130} y2={y + 58} />}
          </g>
        );
      })}
    </Svg>
  );
}
