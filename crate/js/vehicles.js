// Sackkarre, Hubwagen + Europaletten, Gabelstapler, Lkw-Varianten – Modul (app.use). Siehe crate/AUSBAU.md und die Haken in main.js.
export class Vehicles {
  constructor() { this.name = 'vehicles'; }
  init(app) { this.app = app; }
  refresh() {}
  update(dt) {}
  save() { return null; }
  load(d) {}
  clear() {}
}
