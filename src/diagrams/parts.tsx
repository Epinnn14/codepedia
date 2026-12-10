/** Small SVG building blocks shared by the diagrams; colours come from the site's CSS variables. */
export function Box({ x, y, w, h = 44, label, sub, kind = 'plain' }: { x: number; y: number; w: number; h?: number; label: string; sub?: string; kind?: 'plain' | 'accent' | 'soft' }) {
  return (
    <g className={`d-box d-${kind}`}>
      <rect x={x} y={y} width={w} height={h} rx={6} />
      <text x={x + w / 2} y={y + (sub ? h / 2 - 3 : h / 2 + 5)} textAnchor="middle" className="d-label">
        {label}
      </text>
      {sub && (
        <text x={x + w / 2} y={y + h / 2 + 14} textAnchor="middle" className="d-sub">
          {sub}
        </text>
      )}
    </g>
  );
}

export function Arrow({ x1, y1, x2, y2, label, dashed, labelDy = -7 }: { x1: number; y1: number; x2: number; y2: number; label?: string; dashed?: boolean; labelDy?: number }) {
  return (
    <g className={dashed ? 'd-arrow d-dash' : 'd-arrow'}>
      <line x1={x1} y1={y1} x2={x2} y2={y2} markerEnd="url(#d-head)" />
      {label && (
        <text x={(x1 + x2) / 2} y={(y1 + y2) / 2 + labelDy} textAnchor="middle" className="d-sub">
          {label}
        </text>
      )}
    </g>
  );
}

export function Defs() {
  return (
    <defs>
      <marker id="d-head" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
        <path d="M0,0 L10,5 L0,10 z" className="d-head" />
      </marker>
    </defs>
  );
}

export function Svg({ w, h, title, children }: { w: number; h: number; title: string; children: React.ReactNode }) {
  return (
    <svg viewBox={`0 0 ${w} ${h}`} role="img" aria-label={title} className="d-svg">
      <title>{title}</title>
      <Defs />
      {children}
    </svg>
  );
}

/** An arrow along any SVG path, for curves and elbows. */
export function PathArrow({ d, dashed }: { d: string; dashed?: boolean }) {
  return (
    <g className={dashed ? 'd-arrow d-dash' : 'd-arrow'}>
      <path d={d} markerEnd="url(#d-head)" />
    </g>
  );
}

export function Txt({ x, y, children, kind = 'sub', anchor = 'start' }: { x: number; y: number; children: React.ReactNode; kind?: 'sub' | 'label' | 'row' | 'mono'; anchor?: 'start' | 'middle' | 'end' }) {
  return (
    <text x={x} y={y} textAnchor={anchor} className={`d-${kind}`}>
      {children}
    </text>
  );
}

/** A row of equal cells, as for a list or an array; returns the x of each cell's centre via the render prop. */
export function Cells({ x, y, w = 52, h = 40, values, hl = [], kind = 'plain' }: { x: number; y: number; w?: number; h?: number; values: string[]; hl?: number[]; kind?: 'plain' | 'soft' }) {
  return (
    <g className={`d-box d-${kind}`}>
      {values.map((v, i) => (
        <g key={i} className={hl.includes(i) ? 'd-accent' : undefined}>
          <rect x={x + i * w} y={y} width={w} height={h} rx={0} />
          <text x={x + i * w + w / 2} y={y + h / 2 + 5} textAnchor="middle" className="d-mono">
            {v}
          </text>
        </g>
      ))}
    </g>
  );
}
