import { Cells, Svg, Txt } from './parts';

const T = {
  en: { title: 'A list and its indexes', index: 'index', end: 'from the end', slice: '[1:3] gives [88, 95]: the start is included, the stop is not', name: 'scores' },
  id: { title: 'Sebuah list dan indeksnya', index: 'indeks', end: 'dari belakang', slice: '[1:3] menghasilkan [88, 95]: awal ikut, akhir tidak', name: 'nilai' },
};

export default function ListIndex({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const values = ['72', '88', '95', '64'];
  const x0 = 140;
  const w = 64;
  return (
    <Svg w={640} h={190} title={s.title}>
      <Txt x={20} y={56} kind="row">{s.index}</Txt>
      <Txt x={20} y={95} kind="mono">{s.name}</Txt>
      <Txt x={20} y={134} kind="row">{s.end}</Txt>
      {values.map((_, i) => (
        <g key={i}>
          <Txt x={x0 + i * w + w / 2} y={56} kind="mono" anchor="middle">{String(i)}</Txt>
          <Txt x={x0 + i * w + w / 2} y={134} kind="mono" anchor="middle">{String(i - values.length)}</Txt>
        </g>
      ))}
      <Cells x={x0} y={70} w={w} values={values} hl={[1, 2]} />
      <Txt x={x0} y={174}>
        <tspan className="d-mono">{s.name}</tspan>
        {s.slice}
      </Txt>
    </Svg>
  );
}
