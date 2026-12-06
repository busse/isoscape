// A test (December 6, 2026): write an isoscape scene as plain 3D data for a WebGL viewer.
// View meters and scene z throughout, as CLAUDE.md's conventions give them. Colors come from
// the scene's palette. Usage: node drafts/webgl-test/export.ts <region> <year> <out.json>
import { writeFile } from 'node:fs/promises'
import { loadScene } from '../../src/cli.ts'
import { GROUND_ORDER } from '../../src/classify.ts'

const [name, year, out] = process.argv.slice(2)
const scene = await loadScene(name, undefined, year === undefined || year === '-' ? undefined : Number(year))
const { terrain: t, palette: pal, view } = scene
const r1 = (v: number) => Math.round(v * 10) / 10
const ring = (pts: readonly (readonly [number, number])[]) => pts.flatMap(([x, y]) => [r1(x), r1(y)])

const z: number[] = []
const waterZ: number[] = []
for (let j = 0; j < t.ny; j++) {
  for (let i = 0; i < t.nx; i++) {
    const p: [number, number] = [t.x0 + i * t.cell, t.y0 + j * t.cell]
    z.push(Math.round(t.z(p) * 100) / 100)
    waterZ.push(t.water[j * t.nx + i] === 1 ? Math.round(t.waterZ(p) * 100) / 100 : -999)
  }
}

const colors = pal as unknown as Record<string, string>
const order = ['water', 'island', ...GROUND_ORDER]
const ground = [...scene.ground]
  .sort((a, b) => order.indexOf(a.kind) - order.indexOf(b.kind))
  .map((g) => ({ kind: g.kind, fill: g.kind === 'island' ? pal.land : typeof colors[g.kind] === 'string' ? colors[g.kind] : pal.land, rings: g.rings.map(ring) }))

const ribbonFill: Record<string, string> = { road: pal.road, path: pal.path, rail: pal.rail, canal: pal.water }
const ribbons = scene.ribbons
  .filter((r) => ribbonFill[r.kind] !== undefined)
  .map((r) => ({ kind: r.kind, fill: ribbonFill[r.kind], quads: r.quads.map(ring) }))

const buildings: unknown[] = []
const decks: unknown[] = []
let noFootprint = 0
for (const it of scene.items) {
  if (it.kind === 'building') {
    if (it.footprint === undefined) { noFootprint++; continue }
    // The roof is the last filled shape `extrude` adds.
    const roof = [...it.shapes].reverse().find((s) => s.line !== true && s.fill !== 'none')?.fill ?? pal.wallLit
    buildings.push({ f: ring(it.footprint), b: r1(it.zMin), t: r1(it.zMax), roof, ...(it.name === undefined ? {} : { name: it.name }) })
  } else {
    // A bridge piece: its hull as a slab (a pier from its foot; a deck 1 m thick under its top).
    decks.push({ f: ring(it.hull), b: r1(it.pier === true ? it.zMin : Math.max(it.zMin, it.zMax - 1)), t: r1(it.zMax), pier: it.pier === true })
  }
}

const data = {
  title: scene.region.title, year: scene.time?.year, frame: view.frame, squash: view.squash,
  terrain: { nx: t.nx, ny: t.ny, cell: t.cell, x0: t.x0, y0: t.y0, exaggeration: t.exaggeration, z, waterZ },
  colors: { land: pal.land, water: pal.water, wallLit: pal.wallLit, wallShade: pal.wallShade, ink: pal.ink, sky: pal.sky, deck: pal.deck, pier: pal.pier, slab: pal.slab },
  ground, ribbons, buildings, decks,
}
await writeFile(out, JSON.stringify(data))
console.log(JSON.stringify({ nx: t.nx, ny: t.ny, ground: ground.length, ribbons: ribbons.length, buildings: buildings.length, noFootprint, decks: decks.length, frame: view.frame }))
