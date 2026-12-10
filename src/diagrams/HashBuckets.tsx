import { Arrow, Box, Svg, Txt } from './parts';

const T = {
  en: { title: 'A dictionary uses the hash of each key to find its slot', keys: 'keys', table: 'slots inside the dict', note: 'Same key, same hash, same slot: a lookup jumps straight there.', slot: 'hash → slot', keys3: ['rice', 'salt', 'coffee'], vals: [25, 3, 7] },
  id: { title: 'Dictionary memakai hash setiap kunci untuk menemukan slotnya', keys: 'kunci', table: 'slot di dalam dict', note: 'Kunci sama, hash sama, slot sama: pencarian langsung melompat ke sana.', slot: 'hash → slot', keys3: ['beras', 'garam', 'kopi'], vals: [25, 3, 7] },
};

export default function HashBuckets({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const slots = [1, 4, 6];
  const sy = (i: number) => 40 + i * 28;
  return (
    <Svg w={640} h={320} title={s.title}>
      <Txt x={20} y={26} kind="row">{s.keys}</Txt>
      <Txt x={400} y={26} kind="row">{s.table}</Txt>
      {s.keys3.map((k, i) => (
        <g key={k}>
          <Box x={20} y={50 + i * 80} w={110} h={40} label={`'${k}'`} kind="soft" />
          <Arrow x1={132} y1={70 + i * 80} x2={370} y2={sy(slots[i]) + 14} label={`${s.slot} ${slots[i]}`} />
        </g>
      ))}
      {Array.from({ length: 8 }, (_, i) => {
        const k = slots.indexOf(i);
        return (
          <g key={i} className={`d-box ${k >= 0 ? 'd-accent' : 'd-soft'}`}>
            <Txt x={390} y={sy(i) + 19} kind="mono" anchor="end">{String(i)}</Txt>
            <rect x={400} y={sy(i)} width={200} height={28} />
            {k >= 0 && <Txt x={500} y={sy(i) + 19} kind="mono" anchor="middle">{`'${s.keys3[k]}': ${s.vals[k]}`}</Txt>}
          </g>
        );
      })}
      <Txt x={20} y={304}>{s.note}</Txt>
    </Svg>
  );
}
