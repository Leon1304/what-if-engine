// Förderband, Sortierer, Montageautomat, Mod-Roboter, Packroboter, Verladeband, Software-Regeln – Modul (app.use). Siehe crate/AUSBAU.md und die Haken in main.js.
export class Automation {
  constructor() { this.name = 'automation'; }
  init(app) { this.app = app; }
  refresh() {}
  update(dt) {}
  save() { return null; }
  load(d) {}
  clear() {}
}
