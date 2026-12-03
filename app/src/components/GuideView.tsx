import { useEffect, useMemo, useState } from "react";
import {
  currentBand, GEAR, gearStates, routeSkills, sortUnlocks, trainingBands, trainingWiki, unlockKey, unlockState, UNLOCKS,
  type GearStyle, type TrainingBand, type UnlockState,
} from "../lib/guide";
import { Markdown } from "../lib/markdown";
import type { EvalContext, LoadedRoute } from "../lib/route";
import { isSkillName, SKILLS, type SkillName } from "../lib/skills";
import { KEYS, load, save } from "../lib/storage";
import { Badge, hoursText, Icon, LocationLine, Notice, QuestGuideLink, StyleMark } from "./ui";

export type GuideSection = "trainen" | "uitrusting" | "unlocks";
const SECTIONS: [GuideSection, string][] = [["trainen", "Trainen"], ["uitrusting", "Uitrusting"], ["unlocks", "Unlocks"]];

interface Saved { view?: GuideSection; skill?: string; style?: string; missingOnly?: boolean }

interface Props {
  route: LoadedRoute | null;
  ctx: EvalContext;
  hasData: boolean;
  checks: Record<string, boolean>;
  toggle: (key: string) => void;
  openStep: (id: string) => void;
  /** Van buiten gekozen skill (vanuit de Skills-tab); de teller zorgt dat dezelfde skill opnieuw kan. */
  focusSkill: { skill: SkillName; n: number } | null;
}

export default function GuideView({ route, ctx, hasData, checks, toggle, openStep, focusSkill }: Props) {
  const saved = useMemo(() => load<Saved>(KEYS.guide, {}), []);
  const skills = useMemo(() => routeSkills(route?.route ?? null), [route]);
  const [view, setView] = useState<GuideSection>(saved.view ?? "trainen");
  const [skill, setSkill] = useState<SkillName>(() => (saved.skill && isSkillName(saved.skill) ? saved.skill : "Necromancy"));
  const [style, setStyle] = useState<string>(saved.style ?? "necromancy");
  const [missingOnly, setMissingOnly] = useState<boolean>(!!saved.missingOnly);

  useEffect(() => {
    if (!focusSkill) return;
    setSkill(focusSkill.skill);
    setView("trainen");
  }, [focusSkill]);
  useEffect(() => save(KEYS.guide, { view, skill, style, missingOnly }), [view, skill, style, missingOnly]);

  return (
    <section className="guide">
      <header className="page-head">
        <h2>Gids</h2>
        <p className="page-sub">
          Wat je nu traint, welke gear er als ironman aankomt en welke unlocks het dichtstbij zijn, op basis van je eigen levels en quests.
        </p>
      </header>

      <div className="segmented" role="tablist" aria-label="Onderdeel van de gids">
        {SECTIONS.map(([id, label]) => (
          <button key={id} type="button" role="tab" aria-selected={view === id} className="seg" onClick={() => setView(id)}>
            {label}
          </button>
        ))}
      </div>

      {!hasData && (
        <Notice tone="info" title="Nog geen accountgegevens">
          <p>Zonder levels en quests toont de gids alles, maar zonder jouw positie. Klik op Vernieuwen.</p>
        </Notice>
      )}

      {view === "trainen" && <Training route={route} ctx={ctx} skills={skills} skill={skill} setSkill={setSkill} openStep={openStep} />}
      {view === "uitrusting" && <Gear ctx={ctx} style={style} setStyle={setStyle} openStep={openStep} />}
      {view === "unlocks" && (
        <Unlocks ctx={ctx} checks={checks} toggle={toggle} openStep={openStep} missingOnly={missingOnly} setMissingOnly={setMissingOnly} />
      )}
    </section>
  );
}

/* ---------- Trainen ---------- */

function Training({ route, ctx, skills, skill, setSkill, openStep }: {
  route: LoadedRoute | null; ctx: EvalContext; skills: SkillName[]; skill: SkillName; setSkill: (s: SkillName) => void; openStep: (id: string) => void;
}) {
  const bands = trainingBands(route?.route ?? null, skill);
  const level = ctx.levels.get(skill);
  const cur = currentBand(bands, level);
  const last = bands[bands.length - 1];
  const past = level !== undefined && last !== undefined && level >= last.to;
  const wiki = trainingWiki(skill);
  const others = SKILLS.filter((s) => !skills.includes(s));

  return (
    <div className="guide-body">
      <div className="skill-picker" role="group" aria-label="Kies een skill">
        {skills.map((s) => (
          <button key={s} type="button" className="chip" aria-pressed={s === skill} onClick={() => setSkill(s)}>
            {s}
            {ctx.levels.has(s) && <span className="chip-lvl">{ctx.levels.get(s)}</span>}
          </button>
        ))}
        <label className="other-skill">
          <span className="sr-only">Andere skill</span>
          <select value={others.includes(skill) ? skill : ""} onChange={(e) => e.target.value && setSkill(e.target.value as SkillName)}>
            <option value="">Andere skill</option>
            {others.map((s) => <option key={s} value={s}>{s}</option>)}
          </select>
        </label>
      </div>

      <article className="panel guide-panel">
        <div className="guide-head">
          <h3>{skill}</h3>
          {level !== undefined && <p className="guide-level">Nu level <strong>{level}</strong></p>}
        </div>
        <p className="guide-now">
          {bands.length === 0
            ? <>Deze skill heeft geen eigen stap in de route. Train hem als het uitkomt; de wiki-gids hieronder geeft methodes per level.</>
            : cur
              ? <>Jouw methode nu: <strong>{cur.step.title}</strong> (level {cur.from} tot {cur.to}).</>
              : past
                ? <>Je bent voorbij het laatste routedoel ({last.to}). Verder trainen kan met de wiki-gids hieronder.</>
                : level === undefined ? <>Haal je gegevens op om te zien in welke band je zit.</> : <>Begin bij de eerste band hieronder.</>}
        </p>

        {bands.length > 0 && (
          <ol className="bands">
            {bands.map((b) => <Band key={b.step.id} b={b} level={level} current={cur?.step.id === b.step.id} openStep={openStep} />)}
          </ol>
        )}

        <p className="guide-wiki">
          <a href={wiki.url} target="_blank" rel="noreferrer"><Icon name="link" />{wiki.label}</a>
          <span className="guide-wiki-note">voor levels buiten de route en alternatieven</span>
        </p>
      </article>
    </div>
  );
}

function Band({ b, level, current, openStep }: { b: TrainingBand; level: number | undefined; current: boolean; openStep: (id: string) => void }) {
  const done = level !== undefined && level >= b.to;
  const cls = current ? "band is-current" : done ? "band is-done" : "band";
  return (
    <li className={cls}>
      <span className="band-range" aria-label={`level ${b.from} tot ${b.to}`}>{b.from}<span aria-hidden="true">–</span>{b.to}</span>
      <div className="band-main">
        <p className="band-title">
          {current && <span className="band-tag">jij zit hier</span>}
          {done && <span className="sr-only">Gehaald: </span>}
          {b.step.title}
        </p>
        <div className="band-meta">
          <StyleMark style={b.step.style} />
          {b.step.estHours !== undefined && <Badge icon="hours">{hoursText(b.step.estHours)}</Badge>}
        </div>
        <LocationLine location={b.step.location} />
        {b.step.detail && (
          <details className="why" open={current}>
            <summary>Methode</summary>
            <Markdown text={b.step.detail} />
          </details>
        )}
      </div>
      <button type="button" className="btn btn-small" onClick={() => openStep(b.step.id)}>Naar de route</button>
    </li>
  );
}

/* ---------- Uitrusting ---------- */

function Gear({ ctx, style, setStyle, openStep }: { ctx: EvalContext; style: string; setStyle: (s: string) => void; openStep: (id: string) => void }) {
  const st: GearStyle = GEAR.styles.find((s) => s.id === style) ?? GEAR.styles[0];
  const states = gearStates(st, ctx);
  return (
    <div className="guide-body">
      <div className="skill-picker" role="group" aria-label="Kies een stijl">
        {GEAR.styles.map((s) => (
          <button key={s.id} type="button" className="chip" aria-pressed={s.id === st.id} onClick={() => setStyle(s.id)}>
            {s.label}{s.id === "necromancy" && <span className="chip-lvl">route</span>}
          </button>
        ))}
      </div>
      <article className="panel guide-panel">
        <div className="guide-head">
          <h3>{st.label}: gear zonder Grand Exchange</h3>
        </div>
        <ol className="gear-line">
          {states.map((s) => (
            <li key={s.tier.tier} className={`gear-tier${s.wearable ? " is-wearable" : ""}${s.mark ? ` is-${s.mark}` : ""}`}>
              <span className="gear-t">T{s.tier.tier}</span>
              <div className="gear-main">
                <p className="gear-item">
                  {s.mark === "nu" && <span className="band-tag">je beste tier</span>}
                  {s.mark === "volgende" && <span className="band-tag tag-next">volgende upgrade</span>}
                  {s.tier.item}
                </p>
                <p className="gear-how">{s.tier.how}</p>
                <p className="gear-req">
                  Dragen: {s.wearChecks.map((c) => <span key={c.label} className={c.met ? "req met" : "req"}>{c.label}</span>)}
                </p>
                {s.missing.length > 0 && (
                  <p className="gear-req gear-missing">Nog nodig om te maken: {s.missing.map((c) => c.label.replace(/^Quest: /, "")).join(", ")}</p>
                )}
              </div>
              {s.tier.stepId && <button type="button" className="btn btn-small" onClick={() => openStep(s.tier.stepId!)}>Naar de route</button>}
            </li>
          ))}
        </ol>
        <p className="footnote">{GEAR.note} Gecontroleerd {GEAR.checked}.</p>
        <p className="guide-wiki"><a href={st.wiki} target="_blank" rel="noreferrer"><Icon name="link" />Ironmangids {st.label} op de wiki</a></p>
      </article>
    </div>
  );
}

/* ---------- Unlocks ---------- */

function Unlocks({ ctx, checks, toggle, openStep, missingOnly, setMissingOnly }: {
  ctx: EvalContext; checks: Record<string, boolean>; toggle: (key: string) => void; openStep: (id: string) => void;
  missingOnly: boolean; setMissingOnly: (v: boolean) => void;
}) {
  const list = sortUnlocks(UNLOCKS.map((u) => unlockState(u, ctx, checks)));
  const shown = missingOnly ? list.filter((s) => !s.done) : list;
  const doneCount = list.filter((s) => s.done).length;
  return (
    <div className="guide-body">
      <div className="unlock-bar">
        <p><strong>{doneCount}</strong> van {list.length} unlocks binnen. Het dichtstbij staat bovenaan.</p>
        <label className="toggle">
          <input type="checkbox" checked={missingOnly} onChange={(e) => setMissingOnly(e.target.checked)} />
          Alleen wat nog ontbreekt
        </label>
      </div>
      {ctx.questStatus === null && (
        <Notice tone="info" title="Quests konden niet gecontroleerd worden">
          <p>De questlijst ontbreekt. Een unlock via een quest kun je zelf afvinken; quest-eisen tellen niet mee.</p>
        </Notice>
      )}
      <div className="unlock-list">
        {shown.map((s) => <UnlockCard key={s.unlock.id} s={s} toggle={toggle} openStep={openStep} missingOnly={missingOnly} />)}
      </div>
    </div>
  );
}

function UnlockCard({ s, toggle, openStep, missingOnly }: { s: UnlockState; toggle: (key: string) => void; openStep: (id: string) => void; missingOnly: boolean }) {
  const u = s.unlock;
  const doneId = `unlock-${u.id}`;
  const reqs = missingOnly ? s.reqs.filter((r) => !r.met) : s.reqs;
  return (
    <article className={`panel unlock${s.done ? " is-done" : ""}`}>
      <div className="unlock-head">
        <h3><Icon name="unlock" />{u.title}</h3>
        {s.doneBy === "questlijst" ? (
          <p className="unlock-status met"><Icon name="auto" />Bevestigd door de questlijst</p>
        ) : (
          <label className={`unlock-status${s.done ? " met" : ""}`} htmlFor={doneId}>
            <input type="checkbox" id={doneId} checked={s.done} onChange={() => toggle(unlockKey(u.id))} />
            {s.done ? "Afgevinkt door jou" : "Heb ik al"}
          </label>
        )}
      </div>
      <p className="unlock-why">{u.why}</p>
      {u.quest && <p className="unlock-quest">Via <QuestGuideLink title={u.quest} label="title" /></p>}
      {!s.done && (
        <>
          <p className="unlock-open">{s.open.length === 0 ? "Je voldoet aan alle eisen die de app kan zien." : `${s.open.length} ${s.open.length === 1 ? "eis" : "eisen"} open`}</p>
          {reqs.length > 0 && (
            <ul className="pvm-items">
              {reqs.map((r) => r.auto ? (
                <li key={r.id} className={`pvm-item auto ${r.unknown ? "unknown" : r.met ? "met" : "open"}`}>
                  <span className="pvm-glyph" aria-hidden="true">{r.unknown ? "?" : r.met ? "✓" : "○"}</span>
                  <span className="pvm-item-main"><span className="pvm-label">
                    <span className="sr-only">{r.unknown ? "Niet gecontroleerd: " : r.met ? "Gehaald: " : "Nog niet: "}</span>{r.label}
                  </span></span>
                </li>
              ) : (
                <li key={r.id} className={`pvm-item manual${r.met ? " met" : ""}`}>
                  <input type="checkbox" id={`${doneId}-${r.id}`} checked={r.met} onChange={() => toggle(r.key!)} />
                  <label htmlFor={`${doneId}-${r.id}`} className="pvm-item-main"><span className="pvm-label">{r.label}</span><span className="pvm-how">vink je zelf af</span></label>
                </li>
              ))}
            </ul>
          )}
          {(u.requires.quests ?? []).length > 0 && <p className="footnote">Quests hierboven zijn de directe voorwaarden; die hebben zelf ook eisen.</p>}
        </>
      )}
      <div className="unlock-foot">
        <a href={u.wiki} target="_blank" rel="noreferrer"><Icon name="link" />Wiki</a>
        <span className="unlock-checked">eisen gecontroleerd {u.checked}</span>
        {u.stepId && <button type="button" className="btn btn-small" onClick={() => openStep(u.stepId!)}>Naar de route</button>}
      </div>
    </article>
  );
}
