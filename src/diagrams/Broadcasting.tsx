import { Cells, Svg, Txt } from './parts';

const T = {
  en: { title: 'Broadcasting a row onto every row', a: 'scores (2, 3)', b: 'bonus (3,)', c: 'result (2, 3)', copy: 'the row is reused for every row, without copying it in memory' },
  id: { title: 'Broadcasting satu baris ke setiap baris', a: 'scores (2, 3)', b: 'bonus (3,)', c: 'hasil (2, 3)', copy: 'baris itu dipakai ulang untuk setiap baris, tanpa disalin di memori' },
};

export default function Broadcasting({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  return (
    <Svg w={660} h={190} title={s.title}>
      <Txt x={20} y={36} kind="label">{s.a}</Txt>
      <Cells x={20} y={50} w={46} values={['80', '92', '75']} />
      <Cells x={20} y={90} w={46} values={['68', '85', '90']} />
      <Txt x={176} y={100} kind="label" anchor="middle">+</Txt>
      <Txt x={200} y={36} kind="label">{s.b}</Txt>
      <Cells x={200} y={50} w={46} values={['0', '10', '-5']} hl={[0, 1, 2]} />
      <Cells x={200} y={90} w={46} values={['0', '10', '-5']} kind="soft" />
      <Txt x={356} y={100} kind="label" anchor="middle">=</Txt>
      <Txt x={380} y={36} kind="label">{s.c}</Txt>
      <Cells x={380} y={50} w={46} values={['80', '102', '70']} />
      <Cells x={380} y={90} w={46} values={['68', '95', '85']} />
      <Txt x={20} y={164}>{s.copy}</Txt>
    </Svg>
  );
}
