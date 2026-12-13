import { Cells, Svg, Txt } from './parts';

const T = {
  en: { title: 'Arrays with one and two dimensions', one: '1-D: shape (4,)', two: '2-D: shape (2, 3)', rows: 'axis 0: rows', cols: 'axis 1: columns', pick: 'scores[1, 2] is 90' },
  id: { title: 'Array satu dan dua dimensi', one: '1-D: shape (4,)', two: '2-D: shape (2, 3)', rows: 'axis 0: baris', cols: 'axis 1: kolom', pick: 'scores[1, 2] adalah 90' },
};

export default function NumpyShape({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  return (
    <Svg w={640} h={210} title={s.title}>
      <Txt x={20} y={40} kind="label">{s.one}</Txt>
      <Cells x={20} y={54} values={['31', '24', '33', '28']} />
      <Txt x={330} y={40} kind="label">{s.two}</Txt>
      <Cells x={380} y={54} values={['80', '92', '75']} />
      <Cells x={380} y={94} values={['68', '85', '90']} hl={[2]} />
      <Txt x={372} y={78} kind="mono" anchor="end">0</Txt>
      <Txt x={372} y={118} kind="mono" anchor="end">1</Txt>
      <Txt x={406} y={150} kind="mono" anchor="middle">0</Txt>
      <Txt x={458} y={150} kind="mono" anchor="middle">1</Txt>
      <Txt x={510} y={150} kind="mono" anchor="middle">2</Txt>
      <Txt x={330} y={176}>{s.rows} · {s.cols}</Txt>
      <Txt x={330} y={198}>{s.pick}</Txt>
    </Svg>
  );
}
