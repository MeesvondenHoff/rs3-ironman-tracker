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
});
