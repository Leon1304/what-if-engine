// Sprengmeister: Die glimmende Lunte stand senkrecht vor dem Gesicht. Hier kippt sie beim Laden nach vorn zur Seite; der Fuß im Fass bleibt, wo er ist.
// Modelle aus einem neueren Stand von blender/tracht.py (LUNTE) haben sie schon dort und bleiben unverändert.
const DX = .1, DY = -.07, DZ = .06, HOCH = .12;      // Versatz der Glut in Metern, Höhe der Lunte über dem Fass
export function lunte(e) {
  if (!/^(hi_)?u_keg/.test(e.name) || !e.g || !e.v) return; const G = e.g.attributes.position, V = e.v.attributes.position, L = []; let y0 = 9, x0 = 9;
  for (let i = 0; i < G.count; i++) if (G.getZ(i) > .17) { L.push(i); y0 = Math.min(y0, G.getY(i)); x0 = Math.min(x0, G.getX(i)); }      // weiter hinten: Stirnlampe
  if (!L.length || x0 > 0) return; const fuss = y0 + .032 - HOCH;
  for (const i of L) G.setXYZ(i, G.getX(i) + DX, G.getY(i) + DY, G.getZ(i) + DZ);
  for (let i = 0; i < V.count; i++) { const x = V.getX(i), y = V.getY(i), z = V.getZ(i), t = (y - fuss) / HOCH; if (t > 0 && t < 1.12 && Math.abs(x) < .05 && z > .15 && z < .235) V.setXYZ(i, x + DX * t, y + DY * t, z + DZ * t); }
  for (const g of [e.g, e.v]) { g.attributes.position.needsUpdate = true; g.computeBoundingBox(); g.computeBoundingSphere(); }
}
