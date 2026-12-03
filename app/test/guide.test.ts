import { readFileSync } from "node:fs";
import { createElement } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it } from "vitest";
import type { QuestStatus } from "../src/lib/api";
import {
  currentBand, GEAR, gearStates, routeSkills, sortUnlocks, trainingBands, trainingWiki, unlockKey, unlockState, UNLOCKS,
} from "../src/lib/guide";
import type { EvalContext, LoadedRoute, Route } from "../src/lib/route";
import { isSkillName } from "../src/lib/skills";
import GuideView from "../src/components/GuideView";

class MemoryStorage {
  private m = new Map<string, string>();
  get length() { return this.m.size; }
  key(i: number) { return [...this.m.keys()][i] ?? null; }
  getItem(k: string) { return this.m.has(k) ? this.m.get(k)! : null; }
  setItem(k: string, v: string) { this.m.set(k, String(v)); }
  removeItem(k: string) { this.m.delete(k); }
  clear() { this.m.clear(); }
}
Object.defineProperty(globalThis, "localStorage", { value: new MemoryStorage(), configurable: true, writable: true });

const route: Route = JSON.parse(readFileSync(new URL("../src/data/route.json", import.meta.url), "utf8"));
const snapshot = JSON.parse(readFileSync(new URL("../src/data/quests-snapshot.json", import.meta.url), "utf8"));
const questTitles = new Set<string>(snapshot.quests.map((q: { title: string }) => q.title));
const stepIds = new Set(route.phases.flatMap((p) => p.steps.map((s) => s.id)));

function ctxOf(levels: Record<string, number>, quests: Record<string, QuestStatus> | null): EvalContext {
  return { levels: new Map(Object.entries(levels)), questStatus: quests ? new Map(Object.entries(quests)) : null, manual: {} };
}

describe("trainen", () => {
  it("leidt Necromancy-banden af uit de route, aansluitend en oplopend", () => {
    const bands = trainingBands(route, "Necromancy");
    expect(bands.map((b) => [b.from, b.to])).toEqual([[32, 50], [50, 60], [60, 65], [65, 70], [70, 80]]);
    expect(bands[0].step.id).toBe("p2-01");
  });

  it("vindt de band bij je level, en niets boven het laatste doel", () => {
    const bands = trainingBands(route, "Necromancy");
    expect(currentBand(bands, 62)?.step.id).toBe("p4-03");
    expect(currentBand(bands, 60)?.step.id).toBe("p4-03");
    expect(currentBand(bands, 20)?.step.id).toBe("p2-01");
    expect(currentBand(bands, 85)).toBeNull();
    expect(currentBand(bands, undefined)).toBeNull();
  });

  it("toont alleen skills met een routestap in de kiezer", () => {
    const s = routeSkills(route);
    expect(s).toContain("Necromancy");
    expect(s).toContain("Dungeoneering");
    expect(s).not.toContain("Thieving");
  });

  it("linkt naar de ironmangids, melee-skills naar de melee-gids", () => {
    expect(trainingWiki("Slayer").url).toContain("Ironman_Mode/Guide/Slayer");
    expect(trainingWiki("Defence").url).toContain("Ironman_Mode/Guide/Melee");
    expect(trainingWiki("Hunter").url).toContain("Hunter_training");
  });
});

describe("uitrusting", () => {
  it("heeft geldige skills, oplopende tiers en bestaande stappen", () => {
    for (const st of GEAR.styles) {
      const tiers = st.tiers.map((t) => t.tier);
      expect([...tiers].sort((a, b) => a - b)).toEqual(tiers);
      for (const t of st.tiers) {
        for (const k of [...Object.keys(t.wear), ...Object.keys(t.requires?.skills ?? {})]) expect(isSkillName(k), `${st.id} T${t.tier}: ${k}`).toBe(true);
        for (const q of t.requires?.quests ?? []) expect(questTitles.has(q), q).toBe(true);
        if (t.stepId) expect(stepIds.has(t.stepId), t.stepId).toBe(true);
      }
    }
  });

  it("markeert je beste tier en de volgende upgrade", () => {
    const necro = GEAR.styles.find((s) => s.id === "necromancy")!;
    const st = gearStates(necro, ctxOf({ Necromancy: 65, Defence: 62, Smithing: 60, Crafting: 66 }, {}));
    expect(st.find((s) => s.mark === "nu")?.tier.tier).toBe(60);
    const next = st.find((s) => s.mark === "volgende")!;
    expect(next.tier.tier).toBe(70);
    expect(next.missing.map((c) => c.label)).toEqual(["Smithing 65 (nu 60)", "Quest: The Spirit of War"]);
  });

  it("markeert niets zonder levels", () => {
    expect(gearStates(GEAR.styles[0], ctxOf({}, null)).every((s) => s.mark === null)).toBe(true);
  });
});

describe("unlocks", () => {
  it("heeft geldige quests, skills en stappen", () => {
    const ids = new Set<string>();
    for (const u of UNLOCKS) {
      expect(ids.has(u.id), u.id).toBe(false);
      ids.add(u.id);
      if (u.quest) expect(questTitles.has(u.quest), u.quest).toBe(true);
      for (const q of u.requires.quests ?? []) expect(questTitles.has(q), q).toBe(true);
      for (const k of Object.keys(u.requires.skills ?? {})) expect(isSkillName(k), k).toBe(true);
      if (u.stepId) expect(stepIds.has(u.stepId), u.stepId).toBe(true);
    }
  });

  const smoking = UNLOCKS.find((u) => u.id === "smoking-kills")!;

  it("bevestigt via de questlijst en noemt wat ontbreekt", () => {
    const done = unlockState(smoking, ctxOf({}, { "Smoking Kills": "COMPLETED" }), {});
    expect(done.done).toBe(true);
    expect(done.doneBy).toBe("questlijst");
    const open = unlockState(smoking, ctxOf({ Crafting: 30, Slayer: 20 }, { "The Restless Ghost": "COMPLETED" }), {});
    expect(open.done).toBe(false);
    expect(open.open.map((r) => r.label)).toEqual(["Slayer 35 (nu 20)", "Icthlarin's Little Helper"]);
  });

  it("telt een eigen vinkje als 'door jou' en negeert quests zonder questlijst", () => {
    const s = unlockState(smoking, ctxOf({ Crafting: 30, Slayer: 40 }, null), { [unlockKey("smoking-kills")]: true });
    expect(s.doneBy).toBe("jij");
    expect(s.questUnknown).toBe(true);
    expect(s.open).toEqual([]);
  });

  it("zet open unlocks met de minste eisen bovenaan en klare onderaan", () => {
    const ctx = ctxOf({ Agility: 20, Crafting: 40, Slayer: 45 }, { "Priest in Peril": "COMPLETED", "Haunted Mine": "COMPLETED" });
    const sorted = sortUnlocks(UNLOCKS.map((u) => unlockState(u, ctx, {})));
    expect(sorted[sorted.length - 1].unlock.id).toBe("salve");
    expect(sorted[0].unlock.id).toBe("salve-e");
  });
});

describe("GuideView", () => {
  const loaded: LoadedRoute = { route, file: "data/route.json" } as LoadedRoute;
  const props = { route: loaded, hasData: true, checks: {}, toggle: () => {}, openStep: () => {}, focusSkill: null };

  it("toont de methode bij je level", () => {
    const html = renderToStaticMarkup(createElement(GuideView, { ...props, ctx: ctxOf({ Necromancy: 55 }, {}) }));
    expect(html).toContain("Jouw methode nu");
    expect(html).toContain("Necromancy 50 naar 60");
    expect(html).toContain("jij zit hier");
  });
});
