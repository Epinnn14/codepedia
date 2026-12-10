import { Arrow, Box, Svg, Txt } from './parts';

const T = {
  en: { title: 'Variables are names that refer to objects', names: 'names', objects: 'objects in memory', old1: 'the old 3: no name left,', old2: 'so Python frees it', alias: 'a and b: two names, one list' },
  id: { title: 'Variabel adalah nama yang merujuk ke objek', names: 'nama', objects: 'objek di memori', old1: '3 yang lama: tak ada nama lagi,', old2: 'jadi Python membebaskannya', alias: 'a dan b: dua nama, satu list' },
};

export default function NamesObjects({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  return (
    <Svg w={640} h={276} title={s.title}>
      <Txt x={20} y={26} kind="row">{s.names}</Txt>
      <Txt x={300} y={26} kind="row">{s.objects}</Txt>
      <Box x={20} y={40} w={90} label="count" kind="soft" />
      <Box x={20} y={100} w={90} label="city" kind="soft" />
      <Box x={20} y={160} w={90} label="a" kind="soft" />
      <Box x={20} y={214} w={90} label="b" kind="soft" />
      <Box x={300} y={40} w={150} label="4" sub="int" />
      <Box x={300} y={100} w={150} label="'Bandung'" sub="str" />
      <Box x={300} y={186} w={150} label="[1, 2, 3]" sub="list" kind="accent" />
      <g className="d-ghost">
        <Box x={490} y={40} w={70} label="3" sub="int" />
      </g>
      <Txt x={490} y={104}>{s.old1}</Txt>
      <Txt x={490} y={120}>{s.old2}</Txt>
      <Arrow x1={112} y1={62} x2={297} y2={62} />
      <Arrow x1={112} y1={122} x2={297} y2={122} />
      <Arrow x1={112} y1={182} x2={297} y2={201} />
      <Arrow x1={112} y1={236} x2={297} y2={216} />
      <Txt x={300} y={256}>{s.alias}</Txt>
    </Svg>
  );
}
