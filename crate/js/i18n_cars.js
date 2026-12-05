// Texte für die fahrbaren Luxusautos (cars.js), [de, en]. i18n.js übernimmt CAR_S in S und CAR_DYN in DYN.
export const CAR_S = {
  'car.sub.parked': [v => `Kennzeichen ${v.plate} · geparkt`, v => `Plate ${v.plate} · parked`],
  'car.sub.busy': [v => `${v.name} sitzt am Steuer`, v => `${v.name} is driving`],
  'car.sub.drive': [v => `${v.kmh} km/h · Gang ${v.gear}`, v => `${v.kmh} km/h · gear ${v.gear}`],
  'car.sub.enter': ['Steigt ein …', 'Getting in…'],
  'car.k.enter': ['Einsteigen', 'Get in'], 'car.k.exit': ['Aussteigen', 'Get out'],
  'car.k.drive': ['Gas / Bremse / zurück', 'Gas / brake / reverse'], 'car.k.steer': ['Lenken', 'Steer'],
  'car.k.hand': ['Handbremse', 'Handbrake'], 'car.k.horn': ['Hupe', 'Horn'], 'car.k.cam': ['Kamera innen/außen', 'Camera in/out'],
  'car.t.noRoom': ['Kein Platz zum Aussteigen – woanders anhalten', 'No room to get out – stop somewhere else'],
  'car.t.slow': ['Erst anhalten', 'Stop first'], 'car.t.busy': ['Da sitzt schon jemand drin', 'Someone is already in there'],
  'car.t.towed': [v => `${v.name} stand im Weg – Lkw hat gewartet, Auto abgeschleppt (zurück in die Garage)`, v => `${v.name} was in the way – the truck waited, car towed back to the garage`],
  'car.t.moveIt': [v => `${v.name} blockiert die Zufahrt – bitte wegfahren`, v => `${v.name} is blocking the driveway – please move it`],
  'car.t.hands': ['Erst die Kiste abstellen', 'Put the case down first'],
  'car.hud.kmh': ['km/h', 'km/h'], 'car.hud.gear': ['Gang', 'Gear'], 'car.hud.rpm': ['U/min', 'RPM'],
  'car.hud.lights': ['Licht', 'Lights'], 'car.hud.hand': ['Handbremse', 'Handbrake'], 'car.hud.stop': ['Person im Weg', 'Someone in the way'],
  'car.hud.ego': ['Cockpit', 'Cockpit'], 'car.hud.chase': ['Verfolger', 'Chase'],
};
export const CAR_DYN = {};
