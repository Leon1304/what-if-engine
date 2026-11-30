// Kleine Effekte: Rauch/Dampf (Lieferschacht, Auspuff), Mündungsfeuer am Schießstand.
import * as THREE from 'three';

function puffTex() {
  const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d');
  const gr = g.createRadialGradient(32, 32, 2, 32, 32, 30); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.5, 'rgba(255,255,255,.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = gr; g.fillRect(0, 0, 64, 64); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
export class FX {
  constructor(scene) {
    this.scene = scene; this.parts = []; this.tex = puffTex();
    this.flashL = new THREE.PointLight('#ffb25a', 0, 6, 2); scene.add(this.flashL); this.flashT = 0;
    this.flashS = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.tex, color: '#ffc46a', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); this.flashS.visible = false; scene.add(this.flashS);
  }
  puff(p, size, life, vel, color = '#f2f0ea', op = .7) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.tex, color, transparent: true, depthWrite: false, opacity: op }));
    s.position.copy(p); s.scale.setScalar(size); this.scene.add(s); this.parts.push({ s, t: 0, life, vel, size, op });
  }
  smoke(p, amount = 1) {
    for (let i = 0; i < 26 * amount; i++) {
      const a = Math.random() * 6.28, r = Math.random();
      this.puff(p.clone().add(new THREE.Vector3(Math.cos(a) * r * .5, -Math.random() * .4, Math.sin(a) * r * .5)), .5 + Math.random() * .6, 1.6 + Math.random() * 1.4,
        new THREE.Vector3(Math.cos(a) * (1 + r * 2), -.4 - Math.random() * 1.2, Math.sin(a) * (1 + r * 2)));
    }
  }
  exhaust(T) {
    const p = new THREE.Vector3(-1, .5, -1.2).applyQuaternion(T.obj.quaternion).add(T.obj.position);
    this.puff(p, .3, 1.4, new THREE.Vector3(0, .6, 0), '#5c5a57', .45);
  }
  flash(p) { this.flashL.position.copy(p); this.flashL.intensity = 30; this.flashT = .06; this.flashS.position.copy(p); this.flashS.scale.setScalar(.35); this.flashS.visible = true; }
  update(dt) {
    for (const q of this.parts) {
      q.t += dt; const k = q.t / q.life;
      q.s.position.addScaledVector(q.vel, dt); q.vel.multiplyScalar(1 - dt * 1.4); q.vel.y += dt * .5;
      q.s.scale.setScalar(q.size * (1 + k * 2.2)); q.s.material.opacity = q.op * (1 - k) * Math.min(1, q.t * 6);
    }
    for (const q of this.parts.filter(q => q.t >= q.life)) { this.scene.remove(q.s); q.s.material.dispose(); }
    this.parts = this.parts.filter(q => q.t < q.life);
    this.flashT -= dt; if (this.flashT <= 0) { this.flashL.intensity = 0; this.flashS.visible = false; }
  }
}
