"""Bouwt de data voor de schadecalculator (app/public/schade.html) uit de kennisbank.

Gebruik (vanuit de projectmap, na `sh research/scripts/haal_kennisbank.sh`):
    python -I research/scripts/schade_data.py [--kennisbank kennisbank] [--config research/geldmethodes-config.json]

Schrijft `app/public/schade-data.js` (window.SCHADE_DATA). Daarin:
  - monsters: levenspunten, Defence-level, armour en affiniteiten per stijl (infobox_monster),
  - abilities: de Revolution-balk per stijl met schade, cooldown en adrenaline (infobox_ability),
  - spreuken: combat-spreuken met level en element (infobox_spell),
  - levels: de levels uit de geldmethodes-config (hiscores).
De formules zelf staan in `app/public/schade.js`; zie de kop daarvan voor de wiki-bronnen.
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re

# Revolution-balken in de volgorde van de wiki (Revolution/Bars/Single-target, stand 2026-07-31), met de
# gewone versie waar de wiki een Greater-versie noemt (die moet je eerst vrijspelen). Buff-ultimates zonder
# eigen schade (Berserk, Death's Swiftness, Living Death, Imbue: Shadows) zijn weggelaten: het model rekent
# geen buffs, dus ze zouden alleen een beurt kosten. Necromancy zonder conjures (geen ectoplasm nodig).
BALKEN = {
    "magic": ["Sunshine", "Tsunami", "Concentrated Blast", "Asphyxiate", "Combust", "Omnipower",
              "Smoke Tendrils", "Sonic Wave", "Wild Magic", "Dragon Breath", "Magic"],
    "melee2h": ["Meteor Strike", "Chaos Roar", "Overpower", "Rend", "Dismember", "Hurricane", "Adaptive Strike",
                "Fury", "Assault", "Attack"],
    "meleeDual": ["Meteor Strike", "Chaos Roar", "Overpower", "Rend", "Dismember", "Flurry", "Adaptive Strike",
                  "Fury", "Assault", "Attack"],
    "ranged": ["Ricochet", "Sacrifice", "Shadow Tendrils", "Galeshot", "Rapid Fire", "Deadshot", "Snap Shot",
               "Piercing Shot", "Ranged"],
    "necro": ["Death Skulls", "Touch of Death", "Soul Sap", "Finger of Death", "Bloat", "Spectral Scythe",
              "Sacrifice", "Necromancy"],
}
WAPEN_EIS = {"melee2h": ("Any", "Two-handed", "Main hand, no offhand"), "meleeDual": ("Any", "Dual wield")}


def jsonl(pad: pathlib.Path):
    with pad.open(encoding="utf-8") as f:
        for regel in f:
            if regel.strip():
                yield json.loads(regel)


def bucket(kb: pathlib.Path, naam: str):
    bestanden = sorted((kb / "buckets").glob(f"{naam}.jsonl")) + sorted((kb / "buckets").glob(f"{naam}.*.jsonl"))
    if not bestanden:
        raise SystemExit(f"Bucket {naam} niet gevonden in {kb}/buckets; haal eerst de kennisbank op.")
    for pad in bestanden:
        yield from jsonl(pad)


def getal(x) -> float | None:
    try:
        return float(str(x).replace(",", "").strip())
    except (TypeError, ValueError):
        return None


def procent(tekst: str) -> float | None:
    """'520%' -> 520, '250%-750%' en '300-750%' -> gemiddelde, 'up to 1572.5%' -> 1572.5."""
    s = re.sub(r"\[\[.*?\]\]|\(.*?\)", "", str(tekst or ""))
    m = re.search(r"(\d+(?:\.\d+)?)\s*%?\s*[-–]\s*(\d+(?:\.\d+)?)\s*%", s)
    if m:
        return (float(m.group(1)) + float(m.group(2))) / 2
    m = re.search(r"(\d+(?:\.\d+)?)\s*%", s)
    return float(m.group(1)) if m else None


def adrenaline(tekst: str) -> float | None:
    s = re.sub(r"<.*?>", "", str(tekst or ""))
    m = re.search(r"(\d+)\s*[–-]\s*\d+%", s)  # '60–0%' (Finger of Death): reken met de volle prijs
    if m:
        return -float(m.group(1))
    m = re.search(r"([+-]?\d+(?:\.\d+)?)%", s)
    return float(m.group(1)) if m else None


def abilities(kb: pathlib.Path) -> dict[str, list]:
    alle: dict[str, list[dict]] = {}
    for r in bucket(kb, "infobox_ability"):
        j = json.loads(r.get("json") or "{}")
        if "removal" in j:
            continue
        alle.setdefault(j.get("name"), []).append(j)
    uit: dict[str, list] = {}
    for balk, namen in BALKEN.items():
        rij = []
        for naam in namen:
            for j in alle.get(naam, []):
                eq = str(j.get("equipment") or "")
                if balk in WAPEN_EIS and eq not in WAPEN_EIS[balk]:
                    continue
                if "[[" in eq and "Conduit" not in eq:  # versies die een speciaal wapen vragen (Igneous, Tumeken)
                    continue
                pct = procent(j.get("damage"))
                adr = adrenaline(j.get("adrenaline"))
                cd = re.search(r"\((\d+) ticks\)", str(j.get("cooldown") or ""))
                if pct is None or adr is None:
                    continue
                # [naam, level, gemiddeld % ability damage, cooldown in ticks, adrenaline (+ krijgt, - kost), soort]
                nieuw = [naam, int(getal(j.get("level")) or 1), pct, int(cd.group(1)) if cd else 0, adr,
                            str(j.get("type") or "")]
                if nieuw not in rij:  # Adaptive Strike staat twee keer met dezelfde waarden
                    rij.append(nieuw)
        uit[balk] = rij
    return uit


def spreuken(kb: pathlib.Path) -> list:
    uit = []
    for r in bucket(kb, "infobox_spell"):
        j = json.loads(r.get("json") or "{}")
        if "removal" in j or j.get("type") != "combat" or not getal(j.get("damage")):
            continue
        if j.get("spellbook") not in ("standard", "ancient"):
            continue
        uit.append([j["name"], int(j["level"]), j.get("element") or "", j["spellbook"]])
    return sorted(uit, key=lambda s: (s[3], s[1]))


ZWAKTE = {"arrow": "arrows", "bolt": "bolts", "crushing": "crush", "slashing": "slash", "stabbing": "stab"}


def aanval(r: dict) -> list:
    """Hoe het monster terugslaat: hoofdstijl, accuracy en max hit van die stijl, aanvalssnelheid in ticks."""
    st = (r.get("primary_attack_style") or "").lower()
    if st not in ("melee", "ranged", "magic", "necromancy"):
        tekst = [t.lower() for t in (r.get("attack_style_text") or [])]
        st = next((t for t in tekst if t in ("melee", "ranged", "magic")), "")
    if not st:
        return ["", None, None, None]
    acc, mx = getal(r.get(f"{st}_accuracy")), getal(r.get(f"{st}_max_hit"))
    snel = getal(r.get("attack_rate"))
    return [st, int(acc) if acc else None, int(mx) if mx else None, int(snel) if snel else None]


def monsters(kb: pathlib.Path) -> list:
    gezien, uit = set(), []
    for r in bucket(kb, "infobox_monster"):
        lp, df, arm = getal(r.get("life_points")), getal(r.get("defence_level")), getal(r.get("armour"))
        if not lp or lp < 1 or df is None or arm is None:
            continue
        naam = r.get("page_name") or r.get("name")
        versie = r.get("version_anchor") or ""
        zw = sorted({ZWAKTE.get(w, w) for w in (r.get("weakness_text") or []) if w not in ("nothing", "none")})
        aff = [getal(r.get(k)) for k in ("melee_affinity", "ranged_affinity", "magic_affinity", "weakness_affinity")]
        cat = " ".join(r.get("slayer_category") or []).lower()
        rij = [naam, versie, int(getal(r.get("combat_level")) or 0), int(lp), int(df), int(arm),
               *[int(a) if a is not None else None for a in aff], ",".join(zw),
               int(getal(r.get("slayer_level")) or 1), 1 if "undead" in cat or "undead" in zw else 0,
               r.get("weakness_by_class") or "", *aanval(r)]
        sleutel = (naam, *rij[2:14])
        if sleutel in gezien:
            continue
        gezien.add(sleutel)
        uit.append(rij)
    uit.sort(key=lambda m: (m[0].lower(), m[1]))
    return uit


SLOTS = {"head": "head", "torso": "torso", "legs": "legs", "hands": "hands", "feet": "feet", "back": "back",
         "neck": "neck", "ring": "ring", "main hand weapon": "mh", "off-hand weapon": "oh", "off-hand": "schild",
         "2h weapon": "2h", "ammo": "ammo"}


def items(kb: pathlib.Path) -> list:
    """Draagbare items met tier, klasse, bonus en armour (infobox_bonuses), voor het gearscherm."""
    per_naam: dict[str, list] = {}
    for r in bucket(kb, "infobox_bonuses"):
        slot = SLOTS.get(r.get("equipment_slot") or "")
        if not slot or r.get("is_cosmetic_recolour"):
            continue
        b = [round(getal(r.get(k)) or 0, 1) for k in ("strength_bonus", "ranged_bonus", "magic_bonus", "necromancy_bonus")]
        rij = [r["page_name"], slot, r.get("combat_class") or "none", int(getal(r.get("equipment_tier")) or 0),
               r.get("attack_style") or "", *b, round(getal(r.get("equipment_armour")) or 0, 1)]
        lijst = per_naam.setdefault(r["page_name"], [])
        if rij[1:] not in [x[1:] for x in lijst]:
            lijst.append(rij)
    uit = []
    for naam, lijst in per_naam.items():
        for i, rij in enumerate(lijst):
            if len(lijst) > 1 and i:
                rij[0] = f"{naam} ({i + 1})"
            uit.append(rij)
    return sorted(uit, key=lambda x: x[0].lower())


BOSSES = ["King Black Dragon", "Giant mole", "Kalphite Queen", "Chaos Elemental", "Flesh-hatcher Mhekarnahz",
          "Dagannoth Rex", "Dagannoth Prime", "Dagannoth Supreme", "Ivar, King of Bones", "K'ril Tsutsaroth",
          "General Graardor", "Commander Zilyana", "Kree'arra", "Queen Black Dragon", "Corporeal Beast",
          "Barrows Brothers", "Vindicta", "Helwyr", "Gregorovic", "Araxxor", "Kalphite King", "Nex", "Telos"]


def iconen_lijst(kb: pathlib.Path, lijst: list) -> dict:
    """Welk wiki-bestand bij elk item hoort (infobox_item), plus een plaatje per boss; voor haal_iconen.py."""
    per_pagina: dict[str, list] = {}
    for r in bucket(kb, "infobox_item"):
        for img in r.get("image") or []:
            if isinstance(img, str) and img.startswith("File:"):
                lst = per_pagina.setdefault(r.get("page_name") or "", [])
                if img not in lst:
                    lst.append(img)
    items = {}
    for rij in lijst:
        naam = rij[0]
        m = re.fullmatch(r"(.*) \((\d+)\)", naam)
        pagina, nr = (m.group(1), int(m.group(2))) if m and m.group(1) in per_pagina else (naam, 1)
        imgs = per_pagina.get(pagina) or []
        items[naam] = imgs[nr - 1] if len(imgs) >= nr else (imgs[0] if imgs else f"File:{pagina}.png")
    return {"items": items, "bosses": {b: f"File:{b}.png" for b in BOSSES}}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kennisbank", default="kennisbank")
    ap.add_argument("--config", default="research/geldmethodes-config.json")
    ap.add_argument("--uit", default="app/public/schade-data.js")
    a = ap.parse_args()
    kb = pathlib.Path(a.kennisbank)
    stand = (kb / "CHANGES.md").read_text(encoding="utf-8").split("\n")
    stand = next((s.replace("Stand:", "").strip() for s in stand if s.startswith("Stand")), "onbekend")
    cfg = json.loads(pathlib.Path(a.config).read_text(encoding="utf-8"))
    data = {
        "stand": stand,
        "gemaakt": datetime.date.today().isoformat(),
        "levels": {k: cfg["levels"][k] for k in ("Attack", "Strength", "Defence", "Constitution", "Ranged", "Magic", "Necromancy", "Slayer") if k in cfg["levels"]},
        "monsterVelden": ["naam", "versie", "combat", "lp", "defence", "armour", "melee", "ranged", "magic",
                          "zwakteAff", "zwakte", "slayer", "undead", "zwakteKlasse",
                          "aanvalStijl", "aanvalAcc", "aanvalMax", "aanvalTicks"],
        "monsters": monsters(kb),
        "abilities": abilities(kb),
        "spreuken": spreuken(kb),
    }
    tekst = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    pathlib.Path(a.uit).write_text(
        "// Gegenereerd door research/scripts/schade_data.py uit de kennisbank. Niet met de hand bewerken.\n"
        f"window.SCHADE_DATA = {tekst};\n", encoding="utf-8")
    lijst = items(kb)
    pathlib.Path(a.uit).with_name("schade-items.js").write_text(
        "// Gegenereerd door research/scripts/schade_data.py uit de kennisbank (infobox_bonuses). Niet met de hand bewerken.\n"
        "// [naam, slot, klasse, tier, aanvalsstijl, strength, ranged, magic, necromancy, armour]\n"
        f"window.SCHADE_ITEMS = {json.dumps(lijst, ensure_ascii=False, separators=(',', ':'))};\n", encoding="utf-8")
    print(f"schade-items.js: {len(lijst)} items")
    il = iconen_lijst(kb, lijst)
    pathlib.Path("research/iconen-lijst.json").write_text(json.dumps(il, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
    print(f"research/iconen-lijst.json: {len(il['items'])} items, {len(set(il['items'].values()))} bestanden")
    print(f"{a.uit}: {len(data['monsters'])} monsters, {sum(map(len, data['abilities'].values()))} abilities, "
          f"{len(data['spreuken'])} spreuken, {len(tekst) // 1024} KB")


if __name__ == "__main__":
    main()
