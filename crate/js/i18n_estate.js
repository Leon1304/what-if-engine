// Texte für Grundstück Süd, Garage, Chef-Lounge (estate.js) und die Hallentüren (halldoor.js), [de, en]. i18n.js übernimmt EST_S in S und EST_DYN in DYN.
export const EST_S = {
  'est.locked': [v => `Abgeschlossen – ${v.up} kaufen`, v => `Locked – buy ${v.up}`],
  'est.gate.title': ['Tor zum Grundstück Süd', 'Gate to the south lot'],
  'est.door.yard': ['Tür zum Hof', 'Door to the yard'], 'est.door.lot': ['Tür zum Grundstück Süd', 'Door to the south lot'],
  // Spielautomat
  'est.slot.title': ['Spielautomat „Golden Caliber“', '“Golden Caliber” slot machine'],
  'est.slot.sub': [v => `Einsatz ${v.bet} · drei Goldbarren zahlen ×${v.top}`, v => `Bet ${v.bet} · three gold bars pay ×${v.top}`],
  'est.slot.k.spin': [v => `Hebel ziehen (${v.bet})`, v => `Pull the lever (${v.bet})`], 'est.slot.k.bet': ['Einsatz ändern', 'Change bet'],
  'est.slot.betSet': [v => `Einsatz: ${v.bet}`, v => `Bet: ${v.bet}`],
  'est.slot.spinning': ['Die Walzen drehen …', 'The reels are spinning…'],
  'est.slot.win': [v => `Gewinn: ${v.n} (×${v.m})`, v => `You win ${v.n} (×${v.m})`],
  'est.slot.lose': ['Nichts – die Bank gewinnt.', 'Nothing – the house wins.'],
  'est.slot.deco': ['Spielautomat (außer Betrieb)', 'Slot machine (out of order)'],
  'est.slot.decoSub': ['Nur Deko – der linke Automat läuft.', 'Just for show – the left machine works.'],
  // Fernseher
  'est.tv.title': ['Fernseher', 'TV'], 'est.tv.onSub': ['C&C Business News', 'C&C Business News'], 'est.tv.offSub': ['Ausgeschaltet', 'Switched off'],
  'est.tv.k.on': ['Einschalten', 'Turn on'], 'est.tv.k.off': ['Ausschalten', 'Turn off'],
  'est.tv.channel': ['C&C BUSINESS NEWS', 'C&C BUSINESS NEWS'], 'est.tv.live': ['LIVE', 'LIVE'],
  'est.tv.empire': ['DEIN IMPERIUM', 'YOUR EMPIRE'],
  'est.tv.inc': ['Einnahmen', 'Income'], 'est.tv.cost': ['Kosten', 'Costs'], 'est.tv.props': ['Geschäfte', 'Businesses'], 'est.tv.cash': ['Kontostand', 'Balance'],
  'est.tv.turf': ['Revierkämpfe', 'Turf wars'], 'est.tv.guards': ['Wachleute', 'Guards'],
  'est.tv.index': ['C&C-INDEX', 'C&C INDEX'], 'est.tv.breaking': ['EILMELDUNG', 'BREAKING'], 'est.tv.market': ['BÖRSE', 'MARKETS'],
  'est.tv.quiet': ['Ruhiger Tag im Hafenviertel. Don Waschbär hält sich zurück – noch.', 'A quiet day in the harbour district. Don Raccoon is lying low – for now.'],
  'est.tv.tick': ['Hafenmeister dementiert alles', 'Harbour master denies everything'],
};
export const EST_DYN = { 'est.door.': ['yard', 'lot'] };
