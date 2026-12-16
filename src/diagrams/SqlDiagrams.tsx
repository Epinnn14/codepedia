import { PathArrow, Svg, Txt } from './parts';

type L = { l: 'en' | 'id' };

function Table({ x, y, name, cols, keyCol }: { x: number; y: number; name: string; cols: string[]; keyCol?: string }) {
  const w = 150;
  const rowH = 20;
  return (
    <g className="d-box d-plain">
      <rect x={x} y={y} width={w} height={28 + cols.length * rowH} rx={6} />
      <rect x={x} y={y} width={w} height={26} rx={6} className="d-table-head" />
      <text x={x + 10} y={y + 18} className="d-label">{name}</text>
      {cols.map((c, i) => (
        <text key={c} x={x + 10} y={y + 44 + i * rowH} className="d-mono d-col">
          {c === keyCol ? `${c} (PK)` : c}
        </text>
      ))}
    </g>
  );
}

const SHOP = {
  en: { title: 'The sample shop: four tables linked by ids', note: 'an arrow: this column holds the id of a row in that table' },
  id: { title: 'Toko contoh: empat tabel yang terhubung lewat id', note: 'panah: kolom ini berisi id sebuah baris di tabel itu' },
};
export function SqlShop({ l }: L) {
  const s = SHOP[l];
  return (
    <Svg w={680} h={270} title={s.title}>
      <Table x={10} y={20} name="customers" cols={['id', 'name', 'city', 'joined']} keyCol="id" />
      <Table x={180} y={20} name="orders" cols={['id', 'customer_id', 'ordered_on', 'status']} keyCol="id" />
      <Table x={350} y={20} name="order_items" cols={['order_id', 'product_id', 'qty']} />
      <Table x={520} y={20} name="products" cols={['id', 'name', 'category', 'price']} keyCol="id" />
      <PathArrow d="M180,80 C171,80 170,60 162,60" />
      <PathArrow d="M350,60 L332,60" />
      <PathArrow d="M500,80 C509,80 510,60 518,60" />
      <Txt x={10} y={170} kind="row">customers 1 ── * orders 1 ── * order_items * ── 1 products</Txt>
      <Txt x={10} y={200}>{s.note}</Txt>
    </Svg>
  );
}

const JOIN = {
  en: { title: 'INNER JOIN keeps matching rows; LEFT JOIN keeps every row of the left table', inner: 'customers JOIN orders', left: 'customers LEFT JOIN orders', none: 'no orders: dropped', kept: 'no orders: kept with NULL' },
  id: { title: 'INNER JOIN menyimpan baris yang cocok; LEFT JOIN menyimpan setiap baris tabel kiri', inner: 'customers JOIN orders', left: 'customers LEFT JOIN orders', none: 'tanpa pesanan: dibuang', kept: 'tanpa pesanan: tetap ada dengan NULL' },
};
function Rows({ x, y, rows, faded }: { x: number; y: number; rows: [string, string][]; faded?: number }) {
  return (
    <g className="d-box d-plain">
      {rows.map(([a, b], i) => (
        <g key={i} className={faded === i ? 'd-ghost' : undefined}>
          <rect x={x} y={y + i * 26} width={90} height={24} />
          <rect x={x + 90} y={y + i * 26} width={90} height={24} className={b === 'NULL' ? 'd-null' : undefined} />
          <text x={x + 8} y={y + i * 26 + 17} className="d-mono">{a}</text>
          <text x={x + 98} y={y + i * 26 + 17} className="d-mono">{b}</text>
        </g>
      ))}
    </g>
  );
}
export function SqlJoin({ l }: L) {
  const s = JOIN[l];
  return (
    <Svg w={680} h={210} title={s.title}>
      <Txt x={20} y={24} kind="label">{s.inner}</Txt>
      <Rows x={20} y={36} rows={[['Ana', 'order 1'], ['Ana', 'order 3'], ['Budi', 'order 2'], ['Hadi', '']]} faded={3} />
      <Txt x={20} y={160}>{s.none}</Txt>
      <Txt x={360} y={24} kind="label">{s.left}</Txt>
      <Rows x={360} y={36} rows={[['Ana', 'order 1'], ['Ana', 'order 3'], ['Budi', 'order 2'], ['Hadi', 'NULL']]} />
      <Txt x={360} y={160}>{s.kept}</Txt>
    </Svg>
  );
}
