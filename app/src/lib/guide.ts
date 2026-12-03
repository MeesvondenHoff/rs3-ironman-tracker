import gearData from "../data/gear.json";
import unlockData from "../data/unlocks.json";
import { checkConditions, type CondCheck, type Conditions, type EvalContext, type Route, type RouteStep } from "./route";
import { KEYS, load, save } from "./storage";
import { SKILLS, type SkillName } from "./skills";

// Gids-tab: trainingsmethode per level (uit de route), gear-tijdlijn per stijl en unlocks met eisen.
// De trainingsbanden komen uit route.json, zodat er één bron is voor methodes en tijden.

/* ---------- Trainen ---------- */

export interface TrainingBand {
  skill: SkillName;
  from: number;
  to: number;
  step: RouteStep;
  phaseId: string;
}

/** Banden voor één skill: elke routestap met completeWhen op die skill, van het vorige doel naar het nieuwe. */
export function trainingBands(route: Route | null, skill: SkillName): TrainingBand[] {
  const out: TrainingBand[] = [];
  let prev = 1;
  for (const p of route?.phases ?? [])
    for (const s of p.steps) {
      const to = s.completeWhen?.skills?.[skill];
      if (to === undefined || to <= prev) continue;
      // "Necromancy 32 naar 50": de route begint bewust hoger (quest-XP); neem dat startlevel over.
      const m = s.title.match(new RegExp(`${skill} (\\d+) naar ${to}\\b`));
      const from = m && Number(m[1]) > prev && Number(m[1]) < to ? Number(m[1]) : prev;
      out.push({ skill, from, to, step: s, phaseId: p.id });
      prev = to;
    }
  return out;
}

/** De band waar je nu in zit (onder het startlevel telt de eerste band); null boven alle banden. */
export function currentBand(bands: TrainingBand[], level: number | undefined): TrainingBand | null {
  if (level === undefined) return null;
  return bands.find((b) => level < b.to) ?? null;
}

/** Skills die in de route een trainingsband hebben, in hiscore-volgorde. */
export function routeSkills(route: Route | null): SkillName[] {
  return SKILLS.filter((s) => trainingBands(route, s).length > 0);
}

const IRON_GUIDE = new Set([
  "Agility", "Archaeology", "Construction", "Cooking", "Crafting", "Divination", "Farming", "Firemaking", "Fishing",
  "Fletching", "Herblore", "Invention", "Magic", "Mining", "Necromancy", "Prayer", "Ranged", "Runecrafting", "Slayer",
  "Smithing", "Summoning", "Thieving", "Woodcutting",
]);
const MELEE = new Set(["Attack", "Strength", "Defence", "Constitution"]);

/** De ironmangids op de RS3-wiki voor deze skill, of de gewone trainingsgids als die er niet is. */
export function trainingWiki(skill: SkillName): { url: string; label: string } {
  if (IRON_GUIDE.has(skill)) return { url: `https://runescape.wiki/w/Ironman_Mode/Guide/${skill}`, label: `Ironmangids ${skill}` };
  if (MELEE.has(skill)) return { url: "https://runescape.wiki/w/Ironman_Mode/Guide/Melee", label: "Ironmangids melee" };
  return { url: `https://runescape.wiki/w/${skill}_training`, label: `${skill} training (wiki)` };
}

/* ---------- Uitrusting ---------- */

export interface GearTier {
  tier: number;
  item: string;
  how: string;
  wear: Record<string, number>;
  requires?: Conditions;
  stepId?: string;
}

export interface GearStyle {
  id: string;
  label: string;
  skill: string;
  wiki: string;
  tiers: GearTier[];
}

export const GEAR = gearData as unknown as { checked: string; note: string; styles: GearStyle[] };

export interface GearTierState {
  tier: GearTier;
  /** Je kunt het dragen (levels gehaald). */
  wearable: boolean;
  wearChecks: CondCheck[];
  /** Eisen om het te maken of te halen die nog open staan. */
  missing: CondCheck[];
  /** "nu": hoogste draagbare tier; "volgende": eerste die nog niet kan. */
  mark: "nu" | "volgende" | null;
}

export function gearStates(style: GearStyle, ctx: EvalContext): GearTierState[] {
  const states = style.tiers.map((tier) => {
    const wearChecks = checkConditions({ skills: tier.wear }, ctx);
    return {
      tier,
      wearable: wearChecks.every((c) => c.met),
      wearChecks,
      missing: checkConditions(tier.requires, ctx).filter((c) => !c.met),
      mark: null as GearTierState["mark"],
    };
  });
  // Zonder levels (nog niets opgehaald) markeren we niets.
  if (ctx.levels.size === 0) return states;
  let now = -1;
  states.forEach((s, i) => { if (s.wearable) now = i; });
  if (now >= 0) states[now].mark = "nu";
  if (now + 1 < states.length) states[now + 1].mark = "volgende";
  return states;
}

/* ---------- Unlocks ---------- */

export interface Unlock {
  id: string;
  title: string;
  /** Quest die de unlock geeft; ontbreekt bij een unlock zonder quest (die vink je zelf af). */
  quest?: string;
  why: string;
  requires: Conditions;
  extra?: { id: string; label: string }[];
  stepId?: string;
  wiki: string;
  checked: string;
}

export const UNLOCKS = unlockData as unknown as Unlock[];

export type DoneBy = "questlijst" | "jij" | null;

export interface UnlockReq {
  id: string;
  label: string;
  met: boolean;
  /** true: de app controleert; false: jij vinkt af. */
  auto: boolean;
  unknown?: boolean;
  key?: string;
}

export interface UnlockState {
  unlock: Unlock;
  done: boolean;
  doneBy: DoneBy;
  /** De questlijst ontbreekt, dus de quest-status is niet te controleren. */
  questUnknown: boolean;
  reqs: UnlockReq[];
  open: UnlockReq[];
}

export const unlockKey = (id: string, part = "done") => `${id}:${part}`;

export function loadUnlockChecks(): Record<string, boolean> {
  const v = load<unknown>(KEYS.unlocks, {});
  if (!v || typeof v !== "object" || Array.isArray(v)) return {};
  return Object.fromEntries(Object.entries(v as Record<string, unknown>).filter(([, b]) => b === true)) as Record<string, boolean>;
}

export function saveUnlockChecks(c: Record<string, boolean>): void {
  save(KEYS.unlocks, Object.fromEntries(Object.entries(c).filter(([, v]) => v)));
}

export function unlockState(u: Unlock, ctx: EvalContext, manual: Record<string, boolean>): UnlockState {
  const questsUnknown = ctx.questStatus === null;
  const byQuest = !!u.quest && !questsUnknown && ctx.questStatus?.get(u.quest) === "COMPLETED";
  const byYou = !!manual[unlockKey(u.id)];
  const reqs: UnlockReq[] = [
    ...Object.entries(u.requires.skills ?? {}).map(([skill, lvl]) => {
      const [c] = checkConditions({ skills: { [skill]: lvl } }, ctx);
      return { id: `skill:${skill}`, label: c.label, met: c.met, auto: true };
    }),
    ...(u.requires.quests ?? []).map((q) => {
      const [c] = checkConditions({ quests: [q] }, ctx);
      return { id: `quest:${q}`, label: c.label.replace(/^Quest: /, ""), met: !questsUnknown && c.met, auto: true, unknown: questsUnknown || undefined };
    }),
    ...(u.extra ?? []).map((e) => {
      const key = unlockKey(u.id, e.id);
      return { id: e.id, label: e.label, met: !!manual[key], auto: false, key };
    }),
  ];
  const done = byQuest || byYou;
  return {
    unlock: u,
    done,
    doneBy: byQuest ? "questlijst" : byYou ? "jij" : null,
    questUnknown: !!u.quest && questsUnknown,
    reqs,
    open: reqs.filter((r) => !r.met && !r.unknown),
  };
}

/** Open unlocks eerst, met de minste open eisen bovenaan; klaar onderaan. Bij gelijkspel de volgorde uit het bestand. */
export function sortUnlocks(list: UnlockState[]): UnlockState[] {
  return list
    .map((s, i) => ({ s, i }))
    .sort((a, b) => Number(a.s.done) - Number(b.s.done) || a.s.open.length - b.s.open.length || a.i - b.i)
    .map((x) => x.s);
}
