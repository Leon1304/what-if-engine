// Hallenzonen (Bauzäune), Anbau Halle 2 + Galerie, Hochregale, Regal-Etiketten (L), Werkzeuge (Druckluft, Mod-Lehre) – Modul (app.use). Siehe crate/AUSBAU.md und die Haken in main.js.
export class Zones {
  constructor() { this.name = 'zones'; }
  init(app) { this.app = app; }
  refresh() {}
  update(dt) {}
  save() { return null; }
  load(d) {}
  clear() {}
}
