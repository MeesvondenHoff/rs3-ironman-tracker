// Rekenmodel van de schadecalculator, gedeeld door schade.html en het muntenbord (geld.html).
// Data: window.SCHADE_DATA uit schade-data.js en window.SCHADE_ITEMS uit schade-items.js (research/scripts/schade_data.py, uit de kennisbank).
//
// Formules (runescape.wiki, via de kennisbank):
//  - Hit chance (rev. 2026-11-26): H = affiniteit x accuracy / armour + bonus, max 100%. Sinds 4 maart 2024 is
//    PvM 'damage potential': elke hit doet H x de schade in plaats van raak of mis. Onder 1% doe je niets.
//    accuracy = floor(f(level)) + floor(2,5 x f(wapentier)); armour = floor(armour + f(Defence)),
//    met f(x) = x^3/1250 + 4x + 40.
//  - Affinity (rev. 2026-12-02): per monster uit de infobox; Necromancy gebruikt de middelste van de drie.
//  - Ability damage (rev. 2026-12-06, sinds de Combat Style Modernisation van 2 maart 2026):
//    levelterm g(L) = 145 x ln(1 + 0,6 x L/145) / ln(1,6); main hand floor(2,5g) + floor(9,6 x tier + bonus),
//    off-hand de helft daarvan, tweehandig floor(2,5g) + floor(1,25g) + floor(14,4 x tier + 1,5 x bonus).
//    Magic rekent met min(wapentier, spreuktier), Ranged met min(wapentier, ammotier), Melee met min(tier, Strength).
//  - Critical strike (rev. 2026-09-13): 10% basiskans; extra schade 10% tot 50% oplopend met het level.
//  - Revolution: de balk uit Revolution/Bars/Single-target (gewone versies, geen buffs), per beurt van 3 ticks
//    de eerste ability die klaar is en waarvoor genoeg adrenaline is; anders de basisaanval.
// Niet in het model: buffs (Berserk, Death's Swiftness, Living Death, prayers, potions behalve levelboost),
// conjures, multi-combat, bleeds die langer duren dan de kill. De ijking corrigeert dat met je eigen killtijd.
(function (g) {
  "use strict";
  const TICK = 0.6;
  const f = x => (x * x * x) / 1250 + 4 * x + 40;
  const gL = L => (145 * Math.log(1 + (0.6 * L) / 145)) / Math.log(1.6);
  // Kanaliserende abilities houden je langer bezig dan één beurt (schatting in ticks).
  const DUUR = { Asphyxiate: 6, "Rapid Fire": 6, Assault: 6, "Smoke Tendrils": 6, "Shadow Tendrils": 6, Snipe: 6 };
  const STIJLEN = {
    magic: { naam: "Magic", skill: "Magic", acc: "Magic", krit: "Magic" },
    melee: { naam: "Melee", skill: "Strength", acc: "Attack", krit: "Strength" },
    ranged: { naam: "Ranged", skill: "Ranged", acc: "Ranged", krit: "Ranged" },
    necro: { naam: "Necromancy", skill: "Necromancy", acc: "Necromancy", krit: "Necromancy" },
  };
  const VELD = {};
  const D = () => g.SCHADE_DATA;

  function monsterObj(rij) {
    if (!VELD.klaar) { D().monsterVelden.forEach((k, i) => (VELD[k] = i)); VELD.klaar = true; }
    const m = {};
    for (const k of D().monsterVelden) m[k] = rij[VELD[k]];
    m.zwakteLijst = m.zwakte ? m.zwakte.split(",") : [];
    return m;
  }
  let index = null;
  function zoekMonster(naam, lp) {
    if (!index) {
      index = new Map();
      for (const r of D().monsters) {
        const k = r[0].toLowerCase();
        if (!index.has(k)) index.set(k, []);
        index.get(k).push(r);
      }
    }
    const lijst = index.get(String(naam || "").toLowerCase());
    if (!lijst) return null;
    const r = (lp && lijst.find(x => x[3] === lp)) || lijst[0];
    return monsterObj(r);
  }

  function spreuk(naam) {
    return D().spreuken.find(s => s[0] === naam) || null;
  }

  // Ability damage volgens de wiki-formule.
  function abilityDamage(st, p) {
    const lvl = p.level + (p.boost || 0);
    const b = +p.bonus || 0;
    const g1 = gL(lvl);
    let cap = Infinity;
    if (st === "magic") { const s = spreuk(p.spreuk); cap = s ? s[1] : p.tier; }
    if (st === "melee") cap = lvl;
    if (st === "ranged") cap = p.ammo || p.tier;
    const t = Math.min(p.tier, cap);
    if (p.wapen === "2h" && st !== "necro")
      return Math.floor(2.5 * g1) + Math.floor(1.25 * g1) + Math.floor(14.4 * t + 1.5 * b);
    const mh = Math.floor(2.5 * g1) + Math.floor(9.6 * t + b);
    let oh = 0;
    if (p.wapen === "dual" || st === "necro") {
      const to = Math.min(p.tierOh || p.tier, cap);
      oh = Math.floor(0.5 * (Math.floor(2.5 * g1) + Math.floor(9.6 * to)));
    }
    return mh + oh;
  }

  function accuracy(st, p) {
    const lvl = (st === "melee" ? p.attack : p.level) + (p.boost || 0);
    const basis = Math.floor(f(lvl)) + Math.floor(2.5 * f(p.tier)) - (p.accStraf || 0);
    return Math.max(0, Math.floor(basis * (1 + (p.accBonus || 0) / 100) * (1 + (p.salve || 0))));
  }

  // ---- Gear: items in slots (window.SCHADE_ITEMS uit schade-items.js, infobox_bonuses) ----
  // [naam, slot, klasse, tier, aanvalsstijl, strength, ranged, magic, necromancy, armour]
  const KLASSE = { melee: "melee", ranged: "ranged", magic: "magic", necro: "necromancy" };
  const STERK_TEGEN = { melee: "ranged", ranged: "magic", magic: "melee" };
  const BONUS_IDX = { melee: 5, ranged: 6, magic: 7, necro: 8 };
  const PANTSER = ["head", "torso", "legs", "hands", "feet", "schild"];
  const TYPES = { melee: ["stab", "slash", "crush"], ranged: ["arrows", "bolts", "thrown"] };
  let itemIndex = null;
  function item(naam) {
    if (!naam || !g.SCHADE_ITEMS) return null;
    if (!itemIndex) itemIndex = new Map(g.SCHADE_ITEMS.map(i => [i[0], i]));
    return itemIndex.get(naam) || null;
  }
  // Leidt wapentier, wapentype, ammo, bonus en de accuracy-straf af uit de gear (Hit chance: Equipment penalty).
  function metGear(st, p, m) {
    const gear = p.gear || {};
    const q = { ...p, gearBonus: 0, accStraf: 0, salve: 0, gearInfo: { straf: [], let: [] } };
    if (!g.SCHADE_ITEMS || !Object.values(gear).some(Boolean)) return q;
    const zetType = w => { if (TYPES[st] && TYPES[st].includes(w[4])) q.type = w[4]; };
    const h2 = item(gear["2h"]), mh = item(gear.mh), oh = item(gear.oh), ammo = item(gear.ammo);
    const wapen = h2 || mh;
    if (h2) { q.tier = h2[3]; q.wapen = "2h"; zetType(h2); }
    else if (mh) { q.tier = mh[3]; q.wapen = oh ? "dual" : "mh"; zetType(mh); if (oh) q.tierOh = oh[3]; }
    if (wapen && wapen[2] !== KLASSE[st]) q.gearInfo.let.push(`${wapen[0]} is een ${wapen[2]}-wapen, geen ${KLASSE[st]}`);
    if (st === "ranged" && wapen) {
      if (ammo && ammo[2] === "ranged") q.ammo = ammo[3];
      else q.ammo = wapen[3];
    }
    let bonus = 0, straf = 0;
    for (const naam of Object.values(gear)) {
      const it = item(naam);
      if (!it) continue;
      bonus += it[BONUS_IDX[st]] || 0;
      if (!PANTSER.includes(it[1]) || !it[9]) continue;
      const k = it[2];
      let fac = 0;
      if (st === "necro") fac = ["necromancy", "hybrid", "none"].includes(k) ? 0 : 1.5;
      else if (k === STERK_TEGEN[st]) fac = 1.5;
      else if (["melee", "ranged", "magic", "necromancy"].includes(k) && k !== KLASSE[st]) fac = 0.8;
      if (fac) { straf += fac * it[9]; q.gearInfo.straf.push(`${it[0]} (-${Math.round(fac * it[9])})`); }
    }
    q.gearBonus = Math.round(bonus * 10) / 10;
    q.bonus = (+p.bonus || 0) + bonus;
    q.accStraf = Math.round(straf);
    const nek = String(gear.neck || "");
    if (m && m.undead && nek.startsWith("Salve amulet")) q.salve = nek.includes("(e)") ? 0.2 : 0.15;
    return q;
  }

  function affiniteit(st, p, m) {
    const d = v => (v == null ? 55 : v);
    const [mel, rng, mag] = [d(m.melee), d(m.ranged), d(m.magic)];
    const zw = m.zwakteLijst;
    const sterk = m.zwakteAff || 90;
    if (st === "melee") return zw.includes(p.type) ? sterk : mel;
    if (st === "ranged") return zw.includes(p.type) ? sterk : rng;
    if (st === "magic") { const s = spreuk(p.spreuk); return s && zw.includes(s[2]) ? sterk : mag; }
    if (zw.includes("necromancy")) return sterk;
    return [mel, rng, mag].sort((a, b) => a - b)[1];
  }

  function hitkans(st, p, m) {
    const acc = accuracy(st, p);
    const arm = Math.floor(m.armour + f(m.defence));
    const aff = affiniteit(st, p, m);
    let h = (aff / 100) * (acc / arm) + (p.hitBonus || 0) / 100;
    if (h < 0.01) h = 0;
    return { h: Math.min(1, h), ruw: h, acc, arm, aff };
  }

  function kritFactor(st, p) {
    const lvl = p.level + (p.boost || 0);
    const kd = lvl >= 90 ? 0.5 : Math.max(0.1, 0.05 + 0.05 * Math.floor(lvl / 10));
    return { factor: 1 + 0.1 * kd, kans: 0.1, schade: kd };
  }

  function balk(st, p) {
    const sleutel = st === "melee" ? (p.wapen === "dual" ? "meleeDual" : "melee2h") : st;
    const alle = D().abilities[sleutel] || [];
    const lvl = p.level; // abilities vragen het echte level, niet geboost
    const gekozen = new Map();
    for (const a of alle) {
      if (a[1] > lvl) continue;
      const al = gekozen.get(a[0]);
      if (!al || a[1] > al[1]) gekozen.set(a[0], a);
    }
    // volgorde van de wikibalk aanhouden
    return alle.filter(a => gekozen.get(a[0]) === a).filter(a => !(p.uit || []).includes(a[0]));
  }

  // Simuleert Revolution: gemiddelde % ability damage per tick, plus de eerste beurten voor het plaatje.
  function revolution(st, p, ticks = 3000, max = 24) {
    const b = balk(st, p);
    const klaar = new Map();
    let adr = 0, t = 0, som = 0;
    const reeks = [];
    while (t < ticks) {
      let keuze = null;
      for (const a of b) {
        const [naam, , , , kost, soort] = a;
        if ((klaar.get(naam) || 0) > t) continue;
        const nodig = soort === "Ultimate" && kost <= -100 ? 100 : -Math.min(0, kost);
        if (adr < nodig) continue;
        keuze = a; break;
      }
      if (!keuze) break;
      const [naam, , pct, cd, kost] = keuze;
      adr = Math.max(0, Math.min(100, adr + kost));
      klaar.set(naam, t + Math.max(cd, 3));
      som += pct;
      const duur = DUUR[naam] || 3;
      if (reeks.length < max) reeks.push({ naam, pct, t, adr: Math.round(adr), soort: keuze[5] });
      t += duur;
    }
    return { perTick: som / t, balk: b, reeks };
  }

  // Volledige berekening voor één stijl tegen één monster.
  function bereken(st, p0, m) {
    const p = metGear(st, p0, m);
    const ad = abilityDamage(st, p);
    const hk = hitkans(st, p, m);
    const kr = kritFactor(st, p);
    const rev = revolution(st, p);
    const ijk = p.ijk || 1;
    const extra = 1 + (p.extraSchade || 0) / 100;
    const ruw = (ad * rev.perTick) / 100 / TICK;
    const dps = ruw * hk.h * kr.factor * extra * ijk;
    return { stijl: st, p, ad, hk, kr, rev, ijk, extra, ruw, dps };
  }

  function killsPerUur(dps, lp, s) {
    if (!dps) return 0;
    return Math.min(s.max_kills_per_uur || 400, (3600 * (s.efficientie ?? 0.8)) / (lp / dps + (s.overhead_per_kill_s ?? 6)));
  }

  // ---- Inkomende schade (wat het monster op jou doet) ----
  // Wiki Affinity (player affinity): per armourklasse 50/60/70 tegen elke aanvalsstijl, gewogen naar armour;
  // Hit chance: H = aff x accuracy / (armour van gear + f(Defence)). Gemiddelde hit = helft van de max hit
  // (aanname, de wiki geeft geen verdeling). Specials met een telegraph worden ontweken verondersteld.
  const AFF_TEGEN = {
    melee:  { melee: 60, ranged: 70, magic: 50, necromancy: 60, hybrid: 60 },
    ranged: { melee: 50, ranged: 60, magic: 70, necromancy: 60, hybrid: 60 },
    magic:  { melee: 70, ranged: 50, magic: 60, necromancy: 60, hybrid: 60 },
    necromancy: { melee: 60, ranged: 60, magic: 60, necromancy: 60, hybrid: 60 },
  };
  function inkomend(p, m, o = {}) {
    if (!m.aanvalStijl || !m.aanvalAcc || !m.aanvalMax || !m.aanvalTicks) return null;
    const def = (o.defence ?? D().levels.Defence ?? 1);
    const tabel = AFF_TEGEN[m.aanvalStijl] || AFF_TEGEN.necromancy;
    let worn = 0, som = 0;
    const g = p.gear || {};
    for (const vak of Object.keys(g)) {
      const it = item(g[vak]);
      if (!it || !it[9]) continue;
      const k = it[2] === "none" ? "hybrid" : it[2];
      worn += it[9]; som += it[9] * (tabel[k] ?? 60);
    }
    const aff = worn ? som / worn : 55;
    const armour = Math.floor(worn + f(def));
    const h = Math.min(1, aff * m.aanvalAcc / armour / 100);
    const bid = o.bescherming ? 0.5 : 1;
    const perHit = m.aanvalMax * 0.5 * bid;
    const dps = h * perHit / (m.aanvalTicks * 0.6);
    const lp = (o.constitution ?? D().levels.Constitution ?? 10) * 100;
    return { stijl: m.aanvalStijl, aff: Math.round(aff), armour, worn: Math.round(worn), h, perHit, dps, lp, bid };
  }

  const PROFIEL_KEY = "schade-profiel-v1";
  function leesProfiel() {
    try { return JSON.parse(localStorage.getItem(PROFIEL_KEY) || "null"); } catch (e) { return null; }
  }
  function bewaarProfiel(p) {
    try { localStorage.setItem(PROFIEL_KEY, JSON.stringify(p)); } catch (e) { /* privémodus */ }
  }
  // Voor het muntenbord: schade per seconde met de actieve stijl tegen een monster op naam.
  function dpsVoorMonster(naam, lp, profiel) {
    profiel = profiel || leesProfiel();
    if (!profiel || !D()) return null;
    const m = zoekMonster(naam, lp);
    if (!m) return null;
    const st = profiel.stijl;
    return { ...bereken(st, profiel.stijlen[st], m), monster: m };
  }

  g.SCHADE = { f, gL, STIJLEN, zoekMonster, monsterObj, spreuk, abilityDamage, accuracy, affiniteit, hitkans,
    kritFactor, balk, item, metGear, revolution, bereken, killsPerUur, leesProfiel, bewaarProfiel, dpsVoorMonster, inkomend, PROFIEL_KEY };
})(typeof window !== "undefined" ? window : globalThis);
