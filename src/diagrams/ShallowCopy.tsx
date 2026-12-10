import { Arrow, Cells, Svg, Txt } from './parts';

const T = {
  en: { title: 'A shallow copy shares the inner lists; a deep copy does not', shared: 'new outer list, same inner lists:', shared2: 'a change through shallow shows in grid', deep: 'everything copied:', deep2: 'nothing is shared' },
  id: { title: 'Salinan dangkal berbagi list dalam; salinan dalam tidak', shared: 'list luar baru, list dalam sama:', shared2: 'perubahan lewat dangkal terlihat di grid', deep: 'semuanya disalin:', deep2: 'tidak ada yang dipakai bersama' },
};

export default function ShallowCopy({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const shallow = l === 'id' ? 'dangkal' : 'shallow';
  const deep = l === 'id' ? 'dalam' : 'deep';
  const cw = 30;
  const iw = 32;
  const outer = (x: number, name: string, n: number) => (
    <g>
      <Txt x={x} y={52} kind="mono">{name}</Txt>
      <Cells x={x} y={60} w={cw} h={32} values={Array(n).fill('•')} kind="soft" />
    </g>
  );
  const inner = (x: number, v: string[], hl = false) => <Cells x={x} y={160} w={iw} h={32} values={v} hl={hl ? [0, 1] : []} />;
  const to = (x1: number, x2: number) => <Arrow x1={x1} y1={78} x2={x2} y2={157} />;
  return (
    <Svg w={660} h={256} title={s.title}>
      <Txt x={20} y={22} kind="mono">{`${shallow} = grid.copy()`}</Txt>
      {outer(40, 'grid', 2)}
      {outer(170, shallow, 3)}
      {inner(20, ['1', '0'], true)}
      {inner(110, ['0', '0'])}
      {inner(220, ['7', '7'])}
      {to(55, 40)}
      {to(85, 140)}
      {to(185, 56)}
      {to(215, 150)}
      {to(245, 250)}
      <Txt x={20} y={222}>{s.shared}</Txt>
      <Txt x={20} y={240}>{s.shared2}</Txt>

      <Txt x={350} y={22} kind="mono">{`${deep} = copy.deepcopy(grid)`}</Txt>
      {outer(370, 'grid', 2)}
      {outer(520, deep, 2)}
      {inner(340, ['1', '0'])}
      {inner(420, ['0', '0'])}
      {inner(500, ['0', '0'])}
      {inner(580, ['0', '9'])}
      {to(385, 370)}
      {to(415, 450)}
      {to(535, 530)}
      {to(565, 610)}
      <Txt x={350} y={222}>{s.deep}</Txt>
      <Txt x={350} y={240}>{s.deep2}</Txt>
    </Svg>
  );
}
