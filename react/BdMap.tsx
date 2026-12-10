/**
 * <BdMap/>: Bangladesh district map for React (no other dependencies).
 *
 *   <BdMap highlight={['moulvibazar']} zoom pin label="শ্রীমঙ্গল" />
 *   <BdMap division="sylhet" theme="dark" />
 *   <BdMap highlight={findPlaces(storyText).districts} onSelect={(d) => console.log(d.bn)} />
 *
 * Credit the data wherever the map is shown (BD_MAP.creditBn / creditEn; `credit` prop).
 */
import { useMemo, useState, type CSSProperties } from 'react'

import { BD_DISTRICTS, BD_MAP, viewBoxFor, type BdDistrict } from '../js/bd-map.js'

const THEMES = {
  light: { base: '#D9D6CE', hi: '#F2C924', hover: '#E9DFAE', edge: '#FFFFFF', text: '#191919', chip: '#F2C924' },
  dark: { base: '#2B2B2B', hi: '#F2C924', hover: '#5A5236', edge: '#0D0D0D', text: '#FFFFFF', chip: '#F2C924' },
}

export type BdMapProps = {
  /** district keys to highlight */
  highlight?: string[]
  /** or a whole division */
  division?: string
  /** zoom the view onto the highlighted area */
  zoom?: boolean
  /** drop a pin at the highlighted area's centre */
  pin?: boolean
  /** chip under the map, e.g. the place name */
  label?: string
  theme?: keyof typeof THEMES
  /** override colours */
  colors?: Partial<(typeof THEMES)['light']>
  /** show the data credit line (default true) */
  credit?: boolean | 'bn' | 'en'
  onSelect?: (d: BdDistrict) => void
  className?: string
  style?: CSSProperties
}

export function BdMap({
  highlight = [],
  division,
  zoom = false,
  pin = false,
  label,
  theme = 'light',
  colors,
  credit = true,
  onSelect,
  className,
  style,
}: BdMapProps) {
  const c = { ...THEMES[theme], ...colors }
  const [hover, setHover] = useState<string | null>(null)
  const lit = useMemo(
    () => new Set(division ? BD_DISTRICTS.filter((d) => d.division === division).map((d) => d.key) : highlight),
    [division, highlight],
  )
  const keys = [...lit]
  const viewBox = zoom && keys.length ? viewBoxFor(keys) : `0 0 ${BD_MAP.width} ${BD_MAP.height}`
  const scale = zoom && keys.length ? Number(viewBox.split(' ')[2]) / BD_MAP.width : 1
  const centre = useMemo(() => {
    const ds = BD_DISTRICTS.filter((d) => lit.has(d.key))
    if (!ds.length) return null
    const x0 = Math.min(...ds.map((d) => d.bbox[0]))
    const y0 = Math.min(...ds.map((d) => d.bbox[1]))
    const x1 = Math.max(...ds.map((d) => d.bbox[2]))
    const y1 = Math.max(...ds.map((d) => d.bbox[3]))
    return ds.length === 1 ? ds[0]!.centroid : [(x0 + x1) / 2, (y0 + y1) / 2]
  }, [lit])
  const creditText = credit === 'en' ? BD_MAP.creditEn : BD_MAP.creditBn

  return (
    <figure className={className} style={{ margin: 0, position: 'relative', ...style }}>
      <svg viewBox={viewBox} style={{ width: '100%', height: 'auto', display: 'block' }} role="img" aria-label={label ?? 'Bangladesh map'}>
        {BD_DISTRICTS.map((d) => (
          <path
            key={d.key}
            d={d.path}
            fill={lit.has(d.key) ? c.hi : hover === d.key && onSelect ? c.hover : c.base}
            stroke={c.edge}
            strokeWidth={1.5 * scale}
            strokeLinejoin="round"
            style={{ cursor: onSelect ? 'pointer' : undefined, transition: 'fill .2s' }}
            onMouseEnter={() => setHover(d.key)}
            onMouseLeave={() => setHover(null)}
            onClick={onSelect ? () => onSelect(d) : undefined}
          >
            <title>{`${d.bn} · ${d.en}`}</title>
          </path>
        ))}
        {pin && centre && (
          <g transform={`translate(${centre[0]} ${centre[1]}) scale(${scale})`} pointerEvents="none">
            <circle r={30} fill={c.hi} opacity={0.3} />
            <path d="M0 0 C -22 -26 -30 -40 -30 -56 A 30 30 0 1 1 30 -56 C 30 -40 22 -26 0 0 Z" fill="#fff" stroke="#0D0D0D" strokeWidth={4} />
            <circle cy={-56} r={11} fill="#0D0D0D" />
          </g>
        )}
      </svg>
      {label && (
        <div
          style={{
            position: 'absolute', left: 12, bottom: credit ? 34 : 12, background: c.chip, color: '#191919',
            font: '700 18px/1 "Hind Siliguri", "Noto Sans Bengali", sans-serif', padding: '8px 12px 6px', borderRadius: 8,
          }}
        >
          📍 {label}
        </div>
      )}
      {credit && (
        <figcaption style={{ font: '11px/1.4 Inter, "Noto Sans Bengali", sans-serif', color: c.text, opacity: 0.6, marginTop: 6 }}>
          {creditText}
        </figcaption>
      )}
    </figure>
  )
}
