import { beforeAll, describe, expect, it } from "vitest";

// De calculator is een losse pagina (public/schade.html); het model zet window.SCHADE.
// eslint-disable-next-line @typescript-eslint/no-explicit-any
let S: any;
beforeAll(async () => {
  (globalThis as unknown as { window: unknown }).window = globalThis;
  // @ts-expect-error gewone scriptbestanden zonder types
  await import("../public/schade-data.js");
  // @ts-expect-error gewone scriptbestanden zonder types
  await import("../public/schade-items.js");
  // @ts-expect-error gewone scriptbestanden zonder types
  await import("../public/schade.js");
  S = (globalThis as unknown as { SCHADE: unknown }).SCHADE;
});

describe("schadecalculator", () => {
  it("rekent het wiki-voorbeeld van Hit chance na (SGS tegen abyssal demon)", () => {
    const m = S.zoekMonster("Abyssal demon");
    const hk = S.hitkans("melee", { attack: 99, tier: 75, type: "slash" }, m);
    expect(hk.acc).toBe(2905);
    expect(hk.arm).toBe(2202);
    expect(hk.aff).toBe(90);
    expect(hk.h).toBe(1);
  });

  it("begrenst Magic op de spreuktier en geeft armour-straf voor melee-armour", () => {
    const kbd = S.zoekMonster("King Black Dragon");
    const p = { level: 69, tier: 80, wapen: "2h", spreuk: "Smoke Burst", gear: {} };
    expect(S.abilityDamage("magic", p)).toBe(S.abilityDamage("magic", { ...p, tier: 62 }));
    const metRune = S.metGear("magic", { ...p, gear: { torso: "Rune platebody" } }, kbd);
    expect(metRune.accStraf).toBeGreaterThan(0);
  });

  it("neemt wapentier en bonus over uit de uitrusting", () => {
    const kbd = S.zoekMonster("King Black Dragon");
    const zonder = S.bereken("magic", { level: 69, tier: 1, wapen: "mh", spreuk: "Smoke Burst" }, kbd);
    const met = S.bereken("magic", { level: 69, tier: 1, wapen: "mh", spreuk: "Smoke Burst", gear: { "2h": "Zamorak staff", neck: "Amulet of fury" } }, kbd);
    expect(met.p.tier).toBe(60);
    expect(met.p.gearBonus).toBeGreaterThan(0);
    expect(met.dps).toBeGreaterThan(zonder.dps);
  });
  it("schat inkomende schade: magic-armour geeft affinity 60, protect halveert", () => {
    const m = S.zoekMonster("Flesh-hatcher Mhekarnahz", 125000);
    expect(m.aanvalStijl).toBe("magic");
    const p = { gear: { head: "Mystic hat", torso: "Mystic robe top", legs: "Mystic robe bottom" } };
    const zonder = S.inkomend(p, m, { defence: 60, constitution: 65 });
    const met = S.inkomend(p, m, { defence: 60, constitution: 65, bescherming: true });
    expect(zonder.aff).toBe(60);
    expect(met.dps).toBeCloseTo(zonder.dps / 2, 5);
    expect(S.inkomend({ gear: {} }, m, { defence: 60 }).aff).toBe(55);
  });

  it("buffs: beste prayer en potion binnen je levels, Vulnerability +10%", () => {
    const p = { level: 69, tier: 50, wapen: "mh", spreuk: "Smoke Burst", gear: {} };
    const b = S.buffsVoor("magic", p, { gebed: true, drank: true, zwak: "vuln", Prayer: 48, Herblore: 42 }, { Magic: 69 });
    expect(b.dmgPct).toBe(6); // Overcharge (45)
    expect(b.accLv).toBe(6); // Mystic Might (45)
    expect(b.boost).toBe(6); // Magic potion: floor(1 + 8% x 69)
    expect(b.vuln).toBe(10);
    const piety = S.buffsVoor("melee", { level: 57, attack: 63 }, { gebed: true, drank: true, Prayer: 70, Herblore: 45 }, {});
    expect(piety.dmgPct).toBe(8);
    expect(piety.boostAcc).toBe(Math.floor(2 + 0.12 * 63)); // Super attack (45)
    expect(piety.boost).toBe(Math.floor(1 + 0.08 * 57)); // Strength potion (Super strength vraagt 55)
    const m = S.zoekMonster("King Black Dragon");
    S.zetBuffs(null);
    const zonder = S.bereken("magic", p, m).dps;
    S.zetBuffs({ zwak: "vuln" }, { Magic: 69 });
    const met = S.bereken("magic", p, m).dps;
    S.zetBuffs(null);
    expect(met / zonder).toBeCloseTo(1.1, 5);
  });

  it("killtijd: spreiding rond het gemiddelde van het model", () => {
    const m = S.zoekMonster("King Black Dragon");
    const r = S.bereken("magic", { level: 69, tier: 50, wapen: "mh", spreuk: "Smoke Burst", uit: [], ijk: 1, gear: {} }, m);
    let a = 1;
    const rnd = () => ((a = (a * 16807) % 2147483647) / 2147483647);
    const kv = S.killVerdeling(r, m.lp, 800, rnd);
    expect(kv.p10).toBeLessThanOrEqual(kv.p50);
    expect(kv.p50).toBeLessThanOrEqual(kv.p90);
    expect(kv.p50).toBeGreaterThan((m.lp / r.dps) * 0.85);
    expect(kv.p50).toBeLessThan((m.lp / r.dps) * 1.15);
    expect(kv.binnen(kv.max)).toBe(1);
  });

  it("trip: eten, prayer-doses en runes", () => {
    const t = S.trip({ kills: 5, killS: 60, overS: 6, perKillOpJou: 3000, lp: 6000, prayer: 50, bescherm: true,
      monsterStijl: "magic", buffNamen: ["Overcharge"], eten: "Tuna", stijl: "magic", spreuk: "Smoke Burst", potion: true });
    expect(t.etenStuks).toBe(Math.ceil((15000 - 3000) / 750));
    expect(t.actief).toEqual(["Protect from Magic", "Overcharge"]);
    expect(t.verbruik).toBeCloseTo(300 * (1 / 0.4 + 1 / 0.6), 5);
    expect(t.prayerDoses).toBe(Math.ceil((t.verbruik - 500) / (70 + 125)));
    expect(t.runes.map((x: [string, number]) => x[0])).toEqual(["Air rune", "Death rune"]);
  });

  it("drops in ironman-waarde en bosskaarten zitten in de data", () => {
    const D = (globalThis as unknown as { SCHADE_DATA: { drops: Record<string, [number, number, unknown[]]>; bossGids: Record<string, unknown> } }).SCHADE_DATA;
    expect(D.drops["King Black Dragon"][0]).toBeGreaterThan(1000);
    expect(D.bossGids["Gorvek and Vindicta"]).toBeTruthy();
  });
});
