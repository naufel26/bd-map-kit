export type BdDistrict = {
  /** stable id, e.g. "moulvibazar" */
  key: string
  /** current official English spelling */
  en: string
  /** name as in the geoBoundaries source */
  enGeoBoundaries: string
  /** Bangla name */
  bn: string
  /** Bangla spellings seen in news text (incl. Unicode variants) */
  bnAliases: string[]
  division: string
  /** SVG path in map units (BD_MAP.width × BD_MAP.height) */
  path: string
  centroid: [number, number]
  bbox: [number, number, number, number]
  /** approximate centre, [longitude, latitude] */
  lonLat: [number, number]
}
export type BdDivision = {
  key: string
  en: string
  bn: string
  bnAliases: string[]
  districts: string[]
  bbox: [number, number, number, number]
  centroid: [number, number]
}
export declare const BD_MAP: {
  width: number
  height: number
  projection: string
  creditEn: string
  creditBn: string
  source: string
  license: string
}
export declare const BD_DISTRICTS: BdDistrict[]
export declare const BD_DIVISIONS: BdDivision[]
export declare function district(key: string): BdDistrict | undefined
export declare function division(key: string): BdDivision | undefined
export declare function findPlaces(text: string): { districts: string[]; divisions: string[] }
export declare function bboxOf(keys: string[]): [number, number, number, number]
export declare function viewBoxFor(keys: string[], pad?: number): string
