import { Svg, Txt } from './parts';

const T = {
  en: { title: 'Three tasks on one thread: while one waits, the event loop runs another', lanes: ['users', 'orders', 'stock'], top: 'one thread; the event loop switches tasks at each await', run: 'running (until the next await)', wait: 'waiting (asyncio.sleep, a network reply)', total: 'all three finish after about 0.3 s, not 0.9 s' },
  id: { title: 'Tiga task dalam satu thread: selagi satu menunggu, event loop menjalankan yang lain', lanes: ['pengguna', 'pesanan', 'stok'], top: 'satu thread; event loop berganti task di setiap await', run: 'berjalan (sampai await berikutnya)', wait: 'menunggu (asyncio.sleep, balasan jaringan)', total: 'ketiganya selesai sekitar 0.3 detik, bukan 0.9 detik' },
};

export default function EventLoop({ l }: { l: 'en' | 'id' }) {
  const s = T[l];
  const x0 = 110;
  const t = (sec: number) => x0 + sec * 1500; // 0.3 s = 450 px
  const lane = (i: number) => 46 + i * 46;
  const step = 0.008;
  return (
    <Svg w={640} h={276} title={s.title}>
      <Txt x={10} y={24} kind="row">{s.top}</Txt>
      {s.lanes.map((name, i) => {
        const y = lane(i);
        const start = i * step;
        const end = 0.3 + i * step;
        return (
          <g key={name}>
            <Txt x={10} y={y + 20} kind="mono">{name}</Txt>
            <rect x={x0} y={y} width={t(0.33) - x0} height={30} className="d-lane" />
            <rect x={t(start)} y={y + 3} width={t(step) - x0} height={24} className="d-run" />
            <rect x={t(start + step)} y={y + 7} width={t(end) - t(start + step)} height={16} rx={3} className="d-wait" />
            <rect x={t(end)} y={y + 3} width={t(step) - x0} height={24} className="d-run" />
          </g>
        );
      })}
      <line x1={x0} y1={190} x2={t(0.33)} y2={190} className="d-axis" />
      {[0, 0.1, 0.2, 0.3].map((v) => (
        <g key={v}>
          <line x1={t(v)} y1={186} x2={t(v)} y2={194} className="d-axis" />
          <Txt x={t(v)} y={210} anchor="middle">{`${v} s`}</Txt>
        </g>
      ))}
      <rect x={10} y={228} width={16} height={12} className="d-run" />
      <Txt x={32} y={239}>{s.run}</Txt>
      <rect x={300} y={230} width={16} height={9} rx={2} className="d-wait" />
      <Txt x={322} y={239}>{s.wait}</Txt>
      <Txt x={10} y={264}>{s.total}</Txt>
    </Svg>
  );
}
