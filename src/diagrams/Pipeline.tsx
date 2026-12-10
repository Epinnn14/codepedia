import { Arrow, Box, Svg, Txt } from './parts';

const T = {
  en: {
    title: 'A lazy pipeline: each stage pulls items from the one before it',
    stages: ['log lines', 'parse()', 'errors()', 'sorted()', 'result'],
    flow: 'records flow this way, one at a time',
    pull: 'next(): asks for one item',
    n1: 'parse and errors hold one record at a time.',
    n2: 'sorted needs every item, so it keeps pulling until the input runs out.',
  },
  id: {
    title: 'Pipeline malas: setiap tahap menarik item dari tahap sebelumnya',
    stages: ['baris log', 'urai()', 'galat()', 'sorted()', 'hasil'],
    flow: 'catatan mengalir ke arah ini, satu per satu',
    pull: 'next(): meminta satu item',
    n1: 'urai dan galat hanya memegang satu catatan setiap saat.',
    n2: 'sorted butuh semua item, jadi ia terus menarik sampai input habis.',
  },
};

export default function Pipeline({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const w = 100;
  const gap = 30;
  const x = (i: number) => 10 + i * (w + gap);
  return (
    <Svg w={640} h={210} title={s.title}>
      <Txt x={10} y={28} kind="row">{s.flow}</Txt>
      {s.stages.map((st, i) => (
        <g key={st}>
          <Box x={x(i)} y={44} w={w} label={st} kind={i === 0 || i === 4 ? 'soft' : i === 3 ? 'accent' : 'plain'} />
          {i < 4 && <Arrow x1={x(i) + w + 2} y1={66} x2={x(i + 1) - 3} y2={66} />}
          {i > 0 && i < 4 && <Arrow x1={x(i) + w / 2} y1={106} x2={x(i - 1) + w / 2 + 4} y2={106} dashed />}
        </g>
      ))}
      <path d={`M${x(1) + w / 2},90 V106 M${x(2) + w / 2},90 V106 M${x(3) + w / 2},90 V106 M${x(0) + w / 2},90 V102`} className="d-axis" />
      <Txt x={x(0) + w / 2} y={128}>{s.pull}</Txt>
      <Txt x={10} y={170}>{s.n1}</Txt>
      <Txt x={10} y={190}>{s.n2}</Txt>
    </Svg>
  );
}
