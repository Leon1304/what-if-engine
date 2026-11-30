  // land sets share one flat ground: centrifuge hall (0, 0) · rocket-sled track (-80, -200 → +z) · sauna (70, 40) with a thermometer sign outside
  ground({ color: '#C8B48A', flat: 200, hills: 2 });
  const cr = char('you', { expr: 'nervous' });
  const C = centrifuge(world, 0, 0, { r: 8, g: t => 1 + 5 * span(t, 2.2, 2.0), rider: cr });
  LIVE.podP = t => C.local(t, [-1.5, -1.0, 0.25]); LIVE.podL = t => C.local(t, [0.2, -1.05, 0]);
  faceFx(cr, 'gforce', 3.4, 4.5, { k: t => span(t, 3.4, 0.6) });
  vision({ t0: 3.6, t1: 4.5, grey: t => span(t, 3.6, 0.5), tunnel: t => 0.6 * span(t, 3.9, 0.5) });
  const sr = char('you', { expr: 'scared' });
  const RS = rocketSled(world, { at: [-80, -200], len: 380, t0: 4.8, burn: 0.8, acc: 110, brake: 6.0, stop: 0.6, rider: sr });
  LIVE.sledS = t => RS.s(t);
  const R = interior(world, 70, 40, { kind: 'sauna', temp: t => 85 + 10 * span(t, 7.2, 1.5) });
  const sv = char('you', { expr: 'happy+sweat', outfit: 'towel' }); world.add(sv.root); sit(sv, -1, { seat: R.seat('saunaBench', 1) });
  saunaPour(R, 7.2, { by: sv });
  thermoSign(world, 76, 52, { value: t => 54, ry: 0.3 });
  // sea set (x = 3000): a freediver rides the sled down the line, the lungs shrink (x-ray), the lift bag fills at 1.8
  water({ x: 3000, level: 0, size: 400 }); underwater({ surface: 0 });
  const fd = char('you', { outfit: 'freediver', expr: 'calm' });
  const D = diveSled(world, { at: t => [3000, -16 - 3.2 * Math.min(t, 1.8), 0], rider: fd, cable: [0, -60], tags: [[-24, '30 m']], bag: 1.8 });
  xray(fd, { t0: 0.6, t1: 2.2, lungs: t => 1 / (1 + Math.max(0, 16 + 3.2 * t) / 10) });
  cocktail(world, 3001.2, -14.5, 0.8, { float: true, scale: 3 });
  track('fd', fd); track('sv', sv);
