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
//  - Buffs (rev. 2026-12-10, kennisbank): prayers uit infobox_prayer (normale prayers: +x levels voor accuracy en
//    +x% schade; Chivalry/Piety/Rigour/Augury/Sanctity doen beide en gaan niet samen met de losse), potions
//    boost = floor(basis + pct x level) (Combat Potion Boost Table), Curse +5% en Vulnerability +10% schade op het
//    doelwit, Smoke Cloud +15% critschade met Magic (6% met andere stijlen).
// Niet in het model: ultimates als buff (Berserk, Death's Swiftness, Living Death), curses (Ancient Curses),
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
    const lvl = (st === "melee" ? p.attack : p.level) + (p.boostAcc != null ? p.boostAcc : (p.boost || 0));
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
    if (wapen && wapen[2] !== KLASSE[st]) q.gearInfo.let.push(`${wapen[0]} is a ${wapen[2]} weapon, not ${KLASSE[st]}`);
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

  function kritFactor(st, p, extra = 0) {
    const lvl = p.level + (p.boost || 0);
    const kd = (lvl >= 90 ? 0.5 : Math.max(0.1, 0.05 + 0.05 * Math.floor(lvl / 10))) + extra;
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
    const reeks = [], beurten = [];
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
      beurten.push([pct, duur]);
      t += duur;
    }
    return { perTick: som / t, balk: b, reeks, beurten };
  }


  // ---- Buffs: prayers, potions en debuffs op het doelwit (wiki via de kennisbank, 2026-12-10) ----
  // Prayers: [prayerlevel, waarde, naam]. Losse schade- en accuracyprayers mogen samen; een combiprayer vervangt ze.
  const GEBEDEN = {
    melee: { dmg: [[4, 2, "Burst of Strength"], [13, 4, "Superhuman Strength"], [31, 6, "Ultimate Strength"]],
             acc: [[7, 2, "Clarity of Thought"], [16, 4, "Improved Reflexes"], [34, 6, "Incredible Reflexes"]],
             combo: [[60, 7, "Chivalry"], [70, 8, "Piety"]] },
    ranged: { dmg: [[8, 2, "Unstoppable Force"], [26, 4, "Unrelenting Force"], [44, 6, "Overpowering Force"]],
              acc: [[8, 2, "Sharp Eye"], [26, 4, "Hawk Eye"], [44, 6, "Eagle Eye"]], combo: [[70, 8, "Rigour"]] },
    magic: { dmg: [[9, 2, "Charge"], [27, 4, "Super Charge"], [45, 6, "Overcharge"]],
             acc: [[9, 2, "Mystic Will"], [27, 4, "Mystic Lore"], [45, 6, "Mystic Might"]], combo: [[70, 8, "Augury"]] },
    necro: { dmg: [[10, 2, "Decay"], [28, 4, "Hastened Decay"], [46, 6, "Accelerated Decay"]],
             acc: [[10, 2, "Hand of Judgement"], [28, 4, "Hand of Fate"], [46, 6, "Hand of Doom"]], combo: [[70, 8, "Sanctity"]] },
  };
  // Potions: [Herblore om te maken, pct, basis, naam]; melee heeft aparte attack- (accuracy) en strength-potions.
  const DRANKEN = {
    magic: [[5, 8, 1, "Magic potion"], [76, 12, 2, "Super magic potion"], [91, 15, 3, "Extreme magic"], [96, 15, 3, "Overload"]],
    ranged: [[3, 8, 1, "Ranging potion"], [72, 12, 2, "Super ranging potion"], [92, 15, 3, "Extreme ranging"], [96, 15, 3, "Overload"]],
    necro: [[11, 8, 1, "Necromancy potion"], [79, 12, 2, "Super necromancy"], [93, 15, 3, "Extreme necromancy"], [96, 15, 3, "Overload"]],
    melee: [[7, 8, 1, "Strength potion"], [55, 12, 2, "Super strength"], [89, 15, 3, "Extreme strength"], [96, 15, 3, "Overload"]],
    meleeAcc: [[1, 8, 1, "Attack potion"], [45, 12, 2, "Super attack"], [88, 15, 3, "Extreme attack"], [96, 15, 3, "Overload"]],
  };
  const ZWAKTE = { curse: [19, 5, "Curse"], vuln: [66, 10, "Vulnerability"] };
  let BUF = null;
  const beste = (lijst, lvl) => lijst.filter(x => x[0] <= lvl).pop() || null;
  // keuze: {gebed: bool, drank: bool, zwak: 'uit'|'curse'|'vuln', rook: bool, Prayer, Herblore}
  function buffsVoor(st, p, keuze, lv) {
    const k = keuze || {}, b = { boost: 0, boostAcc: 0, accLv: 0, dmgPct: 0, vuln: 0, kritExtra: 0, namen: [] };
    if (!keuze) return b;
    const prayer = +k.Prayer || (lv && lv.Prayer) || 1, herb = +k.Herblore || (lv && lv.Herblore) || 1, magic = (lv && lv.Magic) || 1;
    if (k.gebed) {
      const G = GEBEDEN[st], c = beste(G.combo, prayer), d = beste(G.dmg, prayer), a = beste(G.acc, prayer);
      if (c && (!d || c[1] >= d[1])) { b.accLv = c[1]; b.dmgPct = c[1]; b.namen.push(c[2]); }
      else { if (d) { b.dmgPct = d[1]; b.namen.push(d[2]); } if (a) { b.accLv = a[1]; b.namen.push(a[2]); } }
    }
    if (k.drank) {
      const dr = beste(DRANKEN[st], herb);
      if (dr) { b.boost = Math.floor(dr[2] + dr[1] / 100 * p.level); b.namen.push(dr[3]); }
      if (st === "melee") {
        const da = beste(DRANKEN.meleeAcc, herb);
        if (da) { b.boostAcc = Math.floor(da[2] + da[1] / 100 * (p.attack || p.level)); if (da[3] !== (dr && dr[3])) b.namen.push(da[3]); }
      } else b.boostAcc = b.boost;
    }
    const z = ZWAKTE[k.zwak];
    if (z) { b.vuln = z[1]; b.namen.push(z[2] + (magic < z[0] ? ` (requires Magic ${z[0]})` : "")); }
    if (k.rook) { b.kritExtra = st === "magic" ? 0.15 : 0.06; b.namen.push("Smoke Cloud" + (magic < 74 ? " (requires Magic 74)" : "")); }
    return b;
  }
  function zetBuffs(keuze, lv) { BUF = keuze ? { keuze, lv } : null; }
  function metBuffs(st, p) {
    if (!BUF) return { p, b: buffsVoor(st, p, null) };
    const b = buffsVoor(st, p, BUF.keuze, BUF.lv);
    const q = { ...p };
    if (b.boost > (p.boost || 0)) q.boost = b.boost;
    q.boostAcc = (st === "melee" ? Math.max(b.boostAcc, p.boost || 0) : (q.boost || 0)) + b.accLv;
    return { p: q, b };
  }

  // Volledige berekening voor één stijl tegen één monster.
  function bereken(st, p0, m) {
    const mb = metBuffs(st, metGear(st, p0, m)), p = mb.p, buf = mb.b;
    const ad = abilityDamage(st, p);
    const hk = hitkans(st, p, m);
    const kr = kritFactor(st, p, buf.kritExtra);
    const rev = revolution(st, p);
    const ijk = p.ijk || 1;
    const extra = (1 + (p.extraSchade || 0) / 100) * (1 + buf.dmgPct / 100) * (1 + buf.vuln / 100);
    const ruw = (ad * rev.perTick) / 100 / TICK;
    const dps = ruw * hk.h * kr.factor * extra * ijk;
    return { stijl: st, p, ad, hk, kr, rev, ijk, extra, ruw, dps, buf };
  }

  // ---- Killtijd als spreiding (Monte Carlo over de Revolution-balk) ----
  // Per beurt: AD x pct x trefkans x extra x ijking, maal een crit (10% kans) en een spreiding van +-20% per hit
  // (aanname: de wiki geeft per ability een bereik, het model rekent met het gemiddelde). Elke kill begint op een
  // willekeurige plek in de balk. Overhead (lopen, looten) zit er niet in.
  function killVerdeling(r, lp, n = 1500, rnd = Math.random) {
    const b = r.rev.beurten || [];
    if (!r.dps || !b.length || !lp) return null;
    const basis = r.ad / 100 * r.hk.h * r.extra * r.ijk, krit = 1 + r.kr.schade, tijden = [];
    for (let k = 0; k < n; k++) {
      let i = Math.floor(rnd() * b.length), schade = 0, ticks = 0;
      while (schade < lp && ticks < 6000) {
        const [pct, duur] = b[i % b.length]; i++;
        schade += basis * pct * (rnd() < r.kr.kans ? krit : 1) * (0.8 + 0.4 * rnd());
        ticks += duur;
      }
      tijden.push(ticks * TICK);
    }
    tijden.sort((x, y) => x - y);
    const q = f => tijden[Math.min(n - 1, Math.floor(f * n))];
    const binnen = s => tijden.filter(t => t <= s).length / n;
    return { p10: q(0.1), p50: q(0.5), p90: q(0.9), min: tijden[0], max: tijden[n - 1], binnen, tijden };
  }

  // ---- Supplies per trip ----
  // Eten (wiki, kennisbank 2026-12-11): [naam, Cooking, heal]. Lobster en monkfish: standaardwaarden, niet in de kennisbank gevonden.
  const ETEN = [["Trout", 15, 375], ["Salmon", 25, 625], ["Tuna", 30, 750], ["Lobster", 40, 1200], ["Swordfish", 45, 1400],
    ["Monkfish", 62, 1600], ["Shark", 80, 2000], ["Cavefish", 88, 2200], ["Rocktail", 93, 2300], ["Sailfish", 99, 2400]];
  const PROTECT = { melee: "Protect from Melee", ranged: "Protect from Ranged", magic: "Protect from Magic", necromancy: "Protect from Necromancy" };
  // o: {kills, killS, overS, perKillOpJou, lp, prayer, bescherm, monsterStijl, buffNamen, eten, stijl, spreuk, potion}
  function trip(o) {
    const tijd = o.kills * (o.killS + o.overS), vecht = o.kills * o.killS, beurten = vecht / (3 * TICK);
    const eten = ETEN.find(e => e[0] === o.eten) || ETEN[2];
    const schade = Math.max(0, o.perKillOpJou * o.kills - o.lp * 0.5);
    const drain = D().gebedDrain || {}, actief = [];
    if (o.bescherm && PROTECT[o.monsterStijl]) actief.push(PROTECT[o.monsterStijl]);
    for (const nm of o.buffNamen || []) if (drain[nm]) actief.push(nm);
    const perSec = actief.reduce((a, nm) => a + 1 / drain[nm][0], 0);
    const pool = (o.prayer || 1) * 10, verbruik = perSec * vecht;
    const perDosis = 70 + 0.25 * pool;
    const prayerDoses = Math.max(0, Math.ceil((verbruik - pool) / perDosis));
    const potDoses = o.potion ? Math.ceil(tijd / 300) : 0;
    let runes = [];
    if (o.stijl === "magic") {
      const sp = spreuk(o.spreuk), casts = beurten * 0.15;
      if (sp && sp[4]) runes = sp[4].map(([naam, n]) => [naam, Math.ceil(n * casts)]);
    }
    const ammo = o.stijl === "ranged" ? Math.ceil(beurten) : 0;
    const etenStuks = Math.ceil(schade / eten[2]);
    const slots = etenStuks + Math.ceil(prayerDoses / 4) + Math.ceil(potDoses / 4);
    return { tijd, vecht, beurten, eten, etenStuks, schade, actief, perSec, pool, verbruik, perDosis, prayerDoses, potDoses, runes, ammo, slots };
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
    zetBuffs(profiel.buffs || null, D().levels);
    return { ...bereken(st, profiel.stijlen[st], m), monster: m };
  }

  g.SCHADE = { f, gL, STIJLEN, zoekMonster, monsterObj, spreuk, abilityDamage, accuracy, affiniteit, hitkans,
    kritFactor, balk, item, metGear, revolution, bereken, killsPerUur, leesProfiel, bewaarProfiel, dpsVoorMonster, inkomend, PROFIEL_KEY, buffsVoor, zetBuffs, GEBEDEN, DRANKEN, killVerdeling, trip, ETEN, PROTECT };
})(typeof window !== "undefined" ? window : globalThis);
