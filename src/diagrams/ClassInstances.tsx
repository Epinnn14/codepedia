import { Arrow, Svg, Txt } from './parts';

const T = {
  en: { title: 'One class, two objects made from it', cls: 'Account', kind: 'class: the blueprint', attrs: 'owner, balance', methods: 'deposit(), describe()', inst: 'instance of', a: ['owner', 'balance'], obj: 'object' },
  id: { title: 'Satu class, dua objek yang dibuat darinya', cls: 'Rekening', kind: 'class: cetak birunya', attrs: 'pemilik, saldo', methods: 'setor(), keterangan()', inst: 'instance dari', a: ['pemilik', 'saldo'], obj: 'objek' },
};

export default function ClassInstances({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const obj = (x: number, name: string, owner: string, bal: string) => (
    <g>
      <g className="d-box d-plain">
        <rect x={x} y={176} width={230} height={86} rx={6} />
      </g>
      <Txt x={x + 14} y={198} kind="label">{`${name}  (${s.obj})`}</Txt>
      <Txt x={x + 14} y={224} kind="mono">{`${s.a[0]} = '${owner}'`}</Txt>
      <Txt x={x + 14} y={246} kind="mono">{`${s.a[1]} = ${bal}`}</Txt>
    </g>
  );
  return (
    <Svg w={640} h={276} title={s.title}>
      <g className="d-box d-accent">
        <rect x={200} y={14} width={240} height={96} rx={6} />
      </g>
      <Txt x={320} y={38} kind="label" anchor="middle">{s.cls}</Txt>
      <Txt x={320} y={56} anchor="middle">{s.kind}</Txt>
      <Txt x={320} y={80} kind="mono" anchor="middle">{s.attrs}</Txt>
      <Txt x={320} y={100} kind="mono" anchor="middle">{s.methods}</Txt>
      {obj(40, 'a', 'Nina', '75000')}
      {obj(370, 'b', 'Omar', '0')}
      <Arrow x1={155} y1={174} x2={250} y2={113} dashed label={s.inst} labelDy={-4} />
      <Arrow x1={485} y1={174} x2={390} y2={113} dashed label={s.inst} labelDy={-4} />
    </Svg>
  );
}
