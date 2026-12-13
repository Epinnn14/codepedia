import { Arrow, Box, Svg, Txt } from './parts';

const T = {
  en: { title: 'groupby: split, apply, combine', split: 'split by region', apply: 'sum each group', combine: 'combine' },
  id: { title: 'groupby: pisah, hitung, gabung', split: 'pisah per region', apply: 'jumlahkan tiap grup', combine: 'gabungkan' },
};

export default function GroupBy({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const rows: [string, string][] = [['north', '10'], ['south', '8'], ['north', '24'], ['south', '25'], ['north', '18']];
  return (
    <Svg w={680} h={250} title={s.title}>
      {rows.map(([r, v], i) => (
        <Box key={i} x={20} y={20 + i * 42} w={130} h={34} label={`${r}  ${v}`} kind={r === 'north' ? 'accent' : 'soft'} />
      ))}
      <Arrow x1={160} y1={80} x2={250} y2={60} />
      <Arrow x1={160} y1={150} x2={250} y2={175} />
      <Txt x={205} y={124} anchor="middle">{s.split}</Txt>
      <Box x={260} y={30} w={150} h={60} label="north" sub="10, 24, 18" kind="accent" />
      <Box x={260} y={150} w={150} h={60} label="south" sub="8, 25" kind="soft" />
      <Arrow x1={420} y1={60} x2={500} y2={100} />
      <Arrow x1={420} y1={180} x2={500} y2={140} />
      <Txt x={460} y={124} anchor="middle">{s.apply}</Txt>
      <Box x={510} y={86} w={150} h={70} label="north 52" sub="south 33" />
      <Txt x={585} y={180} anchor="middle">{s.combine}</Txt>
    </Svg>
  );
}
