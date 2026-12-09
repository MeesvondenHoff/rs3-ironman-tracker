"""Ontdekt geldmethodes voor een RS3-ironman uit de kennisbank (droptabellen, alch-waarden, winkelprijzen).

Gebruik (vanuit de projectmap, na `sh research/scripts/haal_kennisbank.sh` of
`git clone --depth 1 --branch kennisbank-data <repo-url> kennisbank`):
    python -I research/scripts/geldmethodes.py [--kennisbank kennisbank] [--config research/geldmethodes-config.json]
                                               [--uit "research/Geldmethodes ironman.md"]

Rekent alleen met wat een ironman echt kan: geen Grand Exchange. Elk item krijgt de hoogste van:
  - High Level Alchemy min de prijs van een nature rune (als Magic >= 55),
  - verkoop aan een winkel (30% van de itemwaarde; general stores kopen bijna alles wat verhandelbaar is),
  - munten zelf (waarde 1).
Drie lijsten:
  1. Monsters: verwachte munten per kill x geschatte kills per uur, min runes en food.
  2. Pickpocketen: munten per poging x pogingen per uur.
  3. Skilling: de wiki-geldgidsen herrekend tegen ironman-waarde in plaats van GE-prijs.
Alle schattingen staan in de config en in het rapport; ze zijn bewust aanpasbaar.
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re
from collections import defaultdict

SKILLS = ["Attack", "Strength", "Defence", "Constitution", "Ranged", "Prayer", "Magic", "Necromancy", "Slayer",
          "Thieving", "Mining", "Smithing", "Construction", "Crafting", "Woodcutting", "Dungeoneering", "Firemaking",
          "Fletching", "Herblore", "Agility", "Fishing", "Cooking", "Farming", "Archaeology", "Summoning",
          "Runecrafting", "Hunter", "Divination", "Invention"]
# Plekken waar je niet vrij kunt farmen of die niet meer bestaan.
UITGESLOTEN_LOCATIES = {"dungeoneering", "minigame", "familiar", "removed", "limited", "quest"}
VOORRAAD_WOORDEN = ("Grimy ", " seed", " charm", "bones", " ashes")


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


def getal(tekst) -> float | None:
    try:
        return float(str(tekst).replace(",", "").strip())
    except ValueError:
        return None


def kans(rarity: str, standaard: dict[str, float]) -> tuple[float, bool]:
    """Geeft (kans per kill, geschat?). Zonder bruikbare kans: (0, True)."""
    r = (rarity or "").strip()
    if r == "Always":
        return 1.0, False
    m = re.fullmatch(r"([\d.,]+)\s*/\s*([\d.,]+)", r)
    if m:
        a, b = getal(m.group(1)), getal(m.group(2))
        if a is not None and b:
            return a / b, False
    if r in standaard:
        return standaard[r], True
    return 0.0, True


def gem_aantal(d: dict) -> float:
    lo, hi = d.get("Quantity Low"), d.get("Quantity High")
    if isinstance(lo, (int, float)) and isinstance(hi, (int, float)) and hi >= lo > 0:
        return (lo + hi) / 2
    getallen = [getal(x) for x in re.findall(r"[\d,]+", str(d.get("Drop Quantity", "")))]
    getallen = [g for g in getallen if g]
    return sum(getallen) / len(getallen) if getallen else 1.0


class Waarden:
    """Ironman-waarde per item: max(alch - nature rune, winkelverkoop, 0)."""

    def __init__(self, kb: pathlib.Path, s: dict, levels: dict[str, int]):
        magic = levels.get("Magic", 1)
        self.opkopers: list[dict] = []
        self.item: dict[str, dict] = {}
        for r in bucket(kb, "infobox_item"):
            naam = r.get("item_name")
            if naam and naam not in self.item and r.get("value") is not None:
                self.item[naam] = r
        self.winkel_koop: dict[str, float] = {}  # wat een winkel jou betaalt
        self.winkel_verkoop: dict[str, float] = {}  # wat jij in een winkel betaalt
        self.voorraad: dict[str, float] = {}  # som van de winkelvoorraad (bouwt sinds maart 2026 in 7 dagen op)
        for r in bucket(kb, "storeline"):
            if r.get("is_historical") or [c.lower() for c in r.get("store_currency") or []] != ["coins"]:
                continue
            naam = r.get("sold_item")
            koop, verkoop = getal(r.get("store_buy_price")), getal(r.get("store_sell_price"))
            if koop and koop > 0:
                eis = opkoper_eisen(r.get("sold_item_notes"), levels)
                self.opkopers.append({"item": naam, "prijs": koop, "winkel": r["page_name"],
                                      "plek": re.sub(r"[\[\]]", "", r.get("store_location") or "").split("|")[-1], "eis": eis})
                if eis["haalbaar"] and not eis["onbekend"]:
                    self.winkel_koop[naam] = max(self.winkel_koop.get(naam, 0), koop)
            if verkoop and verkoop > 0:
                self.winkel_verkoop[naam] = min(self.winkel_verkoop.get(naam, 1e18), verkoop)
                voorraad = getal(r.get("store_stock"))
                if r.get("store_stock_infinite"):
                    self.voorraad[naam] = float("inf")
                elif voorraad and self.voorraad.get(naam) != float("inf"):
                    self.voorraad[naam] = self.voorraad.get(naam, 0) + voorraad
        self.nature = s["nature_rune_prijs"]
        self.fractie = s["winkel_inkoop_fractie"]
        self.alch = magic >= 55

    def per_stuk(self, naam: str, waarde_drop=None) -> tuple[float, str]:
        if naam.lower() == "coins" or naam.startswith("Coins"):
            return 1.0, "munten"
        if naam not in self.item and naam[:1].upper() + naam[1:] in self.item:
            naam = naam[:1].upper() + naam[1:]
        r = self.item.get(naam, {})
        value = r.get("value") if r else waarde_drop
        opties = [(0.0, "-")]
        ha = r.get("high_alchemy_value")
        if self.alch and isinstance(ha, (int, float)) and ha > 0:
            opties.append((ha - self.nature, "alch"))
        if naam in self.winkel_koop:
            opties.append((self.winkel_koop[naam], "winkel"))
        elif isinstance(value, (int, float)) and value > 0 and r.get("tradeable", r == {}):
            opties.append((int(value * self.fractie), "winkel"))
        return max(opties)

    def inkoop(self, naam: str) -> float | None:
        return self.winkel_verkoop.get(naam, self.winkel_verkoop.get(naam[:1].upper() + naam[1:]))


def opkoper_eisen(notities: str | None, levels: dict[str, int]) -> dict:
    """Leest de eisen van een winkel die een item opkoopt (skills, quests, achievements)."""
    try:
        n = json.loads(notities or "{}")
    except ValueError:
        n = {}
    tekst, haalbaar, onbekend = [], True, False
    for sk in n.get("skills") or []:
        tekst.append(f"{sk.get('name')} {sk.get('level')}")
        if levels.get(sk.get("name"), 0) < (sk.get("level") or 0):
            haalbaar = False
    for soort in ("quest", "achievement"):
        for deel in (n.get(soort) or {}).values():
            if isinstance(deel, dict):
                for namen in deel.values():
                    tekst += namen
                    onbekend = onbekend or bool(namen)
            elif isinstance(deel, list) and deel:
                tekst += [str(x) for x in deel]
                onbekend = True
    return {"tekst": ", ".join(tekst), "haalbaar": haalbaar, "onbekend": onbekend}


def rune_kosten_per_uur(kb: pathlib.Path, s: dict, w: Waarden) -> tuple[float, str]:
    for r in bucket(kb, "infobox_spell"):
        if r.get("page_name") == s["spreuk"]:
            runes = json.loads(r["json"]).get("runes", [])
            per_cast, delen = 0.0, []
            for rune in runes:
                if rune["name"] in s["staf_elementen"]:
                    continue
                prijs = w.inkoop(rune["name"]) or 0
                per_cast += rune["qty"] * prijs
                delen.append(f"{rune['qty']} {rune['name'].lower()} à {prijs:.0f}")
            casts = s["aanvallen_per_uur"] * s["rune_kans_per_aanval"]
            uitleg = (f"{s['spreuk']}: {', '.join(delen) or 'geen runes'} = {per_cast:.0f} per cast; "
                      f"{casts:.0f} casts per uur kosten runes ({s['aanvallen_per_uur']} aanvallen x {s['rune_kans_per_aanval']:.0%})")
            rune_kosten_per_uur.cache = (per_cast * casts, uitleg)
            return per_cast * casts, uitleg
    return 0.0, f"spreuk {s['spreuk']} niet gevonden; runekosten 0"


rune_kosten_per_uur.cache = (0.0, "")


def wiki_gidsen(kb: pathlib.Path) -> list[dict]:
    uit = []
    for r in bucket(kb, "money_making_guide"):
        if r.get("obsolete"):
            continue
        j = json.loads(r["json"])
        j["_pagina"] = r["page_name"]
        j["_recurring"] = r.get("recurring")
        uit.append(j)
    return uit


def pagina_index(kb: pathlib.Path) -> dict[str, pathlib.Path]:
    index = {}
    pad = kb / "index.tsv"
    if pad.exists():
        for regel in pad.read_text(encoding="utf-8").splitlines()[1:]:
            delen = regel.split("\t")
            if len(delen) >= 2:
                index[delen[0]] = kb / delen[1]
    return index


def uitsluitreden(kb, paginas, naam: str, woorden: list[str]) -> str | None:
    """Kijkt in de intro van de wikipagina (otheruses-regels en de eerste alinea's) of het monster
    alleen in een minigame, boss-gevecht of tijdelijke plek voorkomt."""
    pad = paginas.get(naam)
    if not pad or not pad.exists():
        return None
    intro, proza = [], 0
    for regel in pad.read_text(encoding="utf-8").splitlines()[2:]:
        r = regel.strip()
        if r.startswith("Bron:"):
            continue
        if r.startswith("Categorieën:") or r.lower().startswith("{{otheruses"):
            intro.append(r)
        elif r and not r.startswith(("{{", "|", "}}", "[[File", "#", "<", "==")):
            intro.append(r)
            proza += 1
            if proza >= 2:
                break
    tekst = " ".join(intro).lower()
    for w in woorden:
        if re.search(r"\b" + re.escape(w.lower()) + r"\b", tekst):
            return w
    return None


def is_boss(paginas, naam: str) -> bool:
    pad = paginas.get(naam)
    if not pad or not pad.exists():
        return False
    for regel in pad.read_text(encoding="utf-8").splitlines()[:6]:
        if regel.startswith("Categorieën:"):
            return "Bosses" in [c.strip() for c in regel.split(":", 1)[1].split(",")]
    return False


def eisen(html: str | None) -> tuple[dict[str, int], list[str]]:
    skills = {m.group(1).capitalize(): int(m.group(2))
              for m in re.finditer(r'data-mmg-skill="([a-z]+)" data-mmg-level="(\d+)"', html or "")}
    quests = re.findall(r'data-mmg-quest="([^"]+)"', html or "")
    return skills, quests


def haalbaar(skills: dict[str, int], levels: dict[str, int]) -> list[str]:
    return [f"{k} {v}" for k, v in skills.items() if k in levels and levels[k] < v]


def monsters(kb, cfg, w: Waarden, gidsen):
    s, lv = cfg["schattingen"], cfg["levels"]
    drops = defaultdict(list)
    for r in bucket(kb, "dropsline"):
        d = json.loads(r["drop_json"])
        drops[d.get("Dropped from") or r.get("page_name")].append(d)
    paginas = pagina_index(kb)
    gids_tekst = " ".join(re.sub(r"[\[\]]", "", g.get("activity", "") + " " + g["_pagina"]).lower() for g in gidsen)
    wiki_kph = {}
    for g in gidsen:
        if str(g.get("category", "")).lower().startswith("combat") and g.get("prices", {}).get("default_kph"):
            naam = re.sub(r"[\[\]]", "", g.get("activity", "")).split("|")[-1]
            wiki_kph[naam.lower()] = g["prices"]["default_kph"]

    runes_uur, rune_uitleg = rune_kosten_per_uur(kb, s, w)
    rijen, gezien, uitgesloten = [], set(), defaultdict(set)
    for m in bucket(kb, "infobox_monster"):
        naam, lp, cb = m.get("name"), m.get("life_points"), m.get("combat_level")
        if not naam or not isinstance(lp, (int, float)) or lp <= 0 or not isinstance(cb, (int, float)):
            continue
        if m.get("location_restriction") in UITGESLOTEN_LOCATIES:
            continue
        if lp > s["max_life_points"]:
            continue
        max_hit = max([x for x in (m.get("melee_max_hit"), m.get("magic_max_hit"), m.get("ranged_max_hit"))
                       if isinstance(x, (int, float))] or [0])
        if max_hit > s["max_monster_max_hit"]:
            continue
        sleutel = (naam, cb, lp)
        if sleutel in gezien or naam in cfg.get("uitsluiten", []):
            continue
        gezien.add(sleutel)
        reden = uitsluitreden(kb, paginas, naam, s["uitsluiten_als_intro_noemt"])
        if reden:
            uitgesloten[reden].add(naam)
            continue
        lijst = drops.get(m.get("dropversion") or "") or drops.get(naam) or []
        boss = is_boss(paginas, naam)
        per_kill, geschat, bronnen, voorraad = 0.0, 0.0, defaultdict(float), set()
        for d in lijst:
            types = d.get("Drop type") or []
            if not ({"combat", "slayer"} & set(types)):
                continue
            lvl = d.get("Drop level")
            if lvl and lvl[0] and cb not in lvl[0]:
                continue
            p, is_schatting = kans(d.get("Rarity"), s["zeldzaamheid_zonder_getal"])
            p *= d.get("Rolls") or 1
            item = d.get("Dropped item") or d.get("Dropped item from RDT") or ""
            if any(x in item for x in VOORRAAD_WOORDEN):
                voorraad.add(item)
            stuk, _ = w.per_stuk(item, d.get("Drop Value"))
            bijdrage = p * gem_aantal(d) * stuk
            per_kill += bijdrage
            bronnen[item] += bijdrage
            if is_schatting:
                geschat += bijdrage
        if per_kill <= 0:
            continue
        override = cfg.get("kph_override", {}).get(naam)
        if isinstance(override, (int, float)):
            kph, kph_bron = override, "eigen"
        else:
            kph = min(3600 * s["efficientie"] / (lp / s["schade_per_seconde"] + s["overhead_per_kill_s"]),
                      s["max_kills_per_uur"])
            kph_bron = "formule"
        aanvallen = 3600 / ((m.get("attack_rate") or 4) * 0.6)
        food = max_hit * 0.5 * aanvallen * s["trefkans_monster"] * s["efficientie"] / 1000 * s["food_munten_per_1000_lp"]
        bruto = per_kill * kph
        netto = bruto - runes_uur - food
        top = sorted(bronnen.items(), key=lambda x: -x[1])[:3]
        rijen.append({
            "naam": naam, "cb": int(cb), "lp": int(lp), "slayer": m.get("slayer_level") or 1, "max_hit": int(max_hit),
            "per_kill": per_kill, "kph": kph, "aanvallen": aanvallen, "kph_bron": kph_bron, "wiki_kph": wiki_kph.get(naam.lower()),
            "bruto": bruto, "food": food, "runes": runes_uur, "netto": netto,
            "geschat_aandeel": geschat / per_kill, "top": top, "voorraad": sorted(voorraad)[:4],
            "in_gids": naam.lower() in gids_tekst, "boss": boss,
        })
    # Per monsternaam alleen de beste versie.
    beste = {}
    for r in rijen:
        if r["naam"] not in beste or r["netto"] > beste[r["naam"]]["netto"]:
            beste[r["naam"]] = r
    return sorted(beste.values(), key=lambda r: -r["netto"]), rune_uitleg, uitgesloten


def pickpocket(kb, cfg, w: Waarden):
    s, lv = cfg["schattingen"], cfg["levels"]
    eis = {}
    for m in bucket(kb, "infobox_monster"):
        if isinstance(m.get("thieving_level"), (int, float)) and m.get("location_restriction") not in UITGESLOTEN_LOCATIES:
            pagina = (m.get("dropversion") or m["name"]).split("#")[0]
            eis[pagina] = min(eis.get(pagina, 999), int(m["thieving_level"]))
    per, bronnen = defaultdict(float), defaultdict(lambda: defaultdict(float))
    for r in bucket(kb, "dropsline"):
        d = json.loads(r["drop_json"])
        if "thieving" not in (d.get("Drop type") or []):
            continue
        bron = (d.get("Dropped from") or r.get("page_name")).split("#")[0]
        p, _ = kans(d.get("Rarity"), s["zeldzaamheid_zonder_getal"])
        item = d.get("Dropped item") or d.get("Dropped item from RDT") or ""
        stuk, _ = w.per_stuk(item, d.get("Drop Value"))
        per[bron] += p * gem_aantal(d) * stuk
        bronnen[bron][item] += p * gem_aantal(d) * stuk
    rijen = []
    for bron, waarde in per.items():
        if bron not in eis or eis[bron] > lv["Thieving"] or waarde <= 0:
            continue
        top = sorted(bronnen[bron].items(), key=lambda x: -x[1])[:3]
        rijen.append({"naam": bron, "eis": eis[bron], "per_poging": waarde,
                      "per_uur": waarde * s["pickpocket_pogingen_per_uur"], "top": top})
    return sorted(rijen, key=lambda r: -r["per_uur"])


def skilling(cfg, w: Waarden, gidsen):
    lv = cfg["levels"]
    rijen = []
    for g in gidsen:
        cat = str(g.get("category") or "")
        if cat.lower().startswith("combat") or not g.get("outputs"):
            continue
        skills, quests = eisen((g.get("skill") or "") + (g.get("quest") or ""))
        tekort = haalbaar(skills, lv)
        prijzen = g.get("prices") or {}
        kph = prijzen.get("default_kph") if g.get("isperkill") else 1
        if not kph:
            continue
        uit = sum(w.per_stuk(o["name"], o.get("value"))[0] * (o.get("qty") or 0) for o in g["outputs"])
        in_winkel, in_zelf, zelf = 0.0, 0.0, []
        for i in g.get("inputs") or []:
            prijs = 1 if i["name"].lower() == "coins" else w.inkoop(i["name"])
            if prijs is not None:
                in_winkel += prijs * (i.get("qty") or 0)
            else:
                in_zelf += w.per_stuk(i["name"], i.get("value"))[0] * (i.get("qty") or 0)
                zelf.append(i["name"])
        per_actie = uit - in_winkel - in_zelf
        netto = per_actie * kph
        # Beperkte winkelvoorraad: hoeveel acties per week kan de voorraad aan?
        acties_week = None
        for i in g.get("inputs") or []:
            vr = w.voorraad.get(i["name"], w.voorraad.get(i["name"][:1].upper() + i["name"][1:]))
            if vr is not None and vr != float("inf") and i.get("qty"):
                acties = vr / i["qty"]
                acties_week = acties if acties_week is None else min(acties_week, acties)
        gems = (sum(o.get("value", 0) * (o.get("qty") or 0) for o in g["outputs"])
                - sum(i.get("value", 0) * (i.get("qty") or 0) for i in g.get("inputs") or [])) * kph
        rijen.append({
            "naam": re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", g.get("activity") or g["_pagina"]),
            "pagina": g["_pagina"], "categorie": cat, "intensiteit": g.get("intensity") or "", "netto": netto, "ge": gems, "tekort": tekort,
            "quests": quests, "zelf": sorted(set(zelf)), "terugkerend": bool(g["_recurring"]),
            "skills": skills,
            "uren_week": acties_week / kph if acties_week is not None else None, "per_actie": per_actie,
        })
    return sorted(rijen, key=lambda r: -r["netto"])


def k(x: float) -> str:
    if abs(x) >= 1_000_000:
        return f"{x / 1_000_000:.2f}m"
    if abs(x) >= 1000:
        return f"{x / 1000:.0f}k"
    return f"{x:.0f}"


def rapport(cfg, w, mon, rune_uitleg, uitgesloten, pp, sk, stand: str, ev=()) -> str:
    s = cfg["schattingen"]
    r = [
        "# Geldmethodes ironman (berekend)",
        "",
        f"Gegenereerd door `research/scripts/geldmethodes.py` op {datetime.date.today().isoformat()}, kennisbank: {stand}.",
        "**Niet met de hand bewerken**: pas `research/geldmethodes-config.json` aan en draai het script opnieuw.",
        "",
        "## Hoe het rekent",
        "",
        "- **Itemwaarde voor een ironman**: de hoogste van High Alchemy min een nature rune "
        f"({s['nature_rune_prijs']} coins uit een runewinkel), verkoop aan een winkel ({s['winkel_inkoop_fractie']:.0%} van de itemwaarde) of munten zelf. Geen GE.",
        "- **Monsters**: som van kans x gemiddeld aantal x itemwaarde per kill, maal kills per uur, min runes en food.",
        f"- **Kills per uur (geschat)**: {s['efficientie']:.0%} van het uur vechten, {s['schade_per_seconde']} schade per seconde en "
        f"{s['overhead_per_kill_s']} s overhead per kill, maximaal {s['max_kills_per_uur']} per uur. Multi-combat en AoE (Bursts) zitten er niet in, "
        "dus groepjes zwakke monsters scoren hier te laag. Zet je echte kills per uur onder `kph_override` in de config.",
        f"- **Runes (geschat)**: {rune_uitleg} = {k(mon[0]['runes'] if mon else 0)} per uur, voor elk monster gelijk.",
        f"- **Food (geschat)**: max hit x 50% x aanvallen per uur x {s['trefkans_monster']:.0%} trefkans, "
        f"{s['food_munten_per_1000_lp']} coins per 1000 LP.",
        "- **Drop rates zonder getal** (Common, Rare enz.) krijgen een standaardkans; de kolom 'geschat' laat zien welk deel van de opbrengst daarop leunt.",
        f"- **Filter**: Slayer {cfg['levels']['Slayer']}, monster-max-hit tot {s['max_monster_max_hit']}, LP tot {s['max_life_points']}; "
        "geen Dungeoneering-, minigame- of quest-only-monsters. Questeisen en gebiedseisen zijn niet gecontroleerd: kijk op de wikipagina.",
        "- **Niet meegeteld**: Slayer-punten, XP, en de waarde van herbs, seeds, botten en charms voor je eigen skills (die staan wel in de kolom 'ook').",
        "- 'In gids' = het monster komt voor in een wiki-geldgids. **Nee** betekent: zelf ontdekt, in geen enkele wiki-gids.",
        "",
        "## Monsters (top 30, netto per uur)",
        "",
        "| # | Monster | Cb | LP | Slayer | per kill | kills/u | bruto/u | netto/u | geschat | grootste opbrengst | ook | in gids |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    grens = s["max_geschat_aandeel"]
    mon = [m for m in mon if m["slayer"] <= cfg["levels"]["Slayer"]]
    zeker = [m for m in mon if m["geschat_aandeel"] <= grens]
    onzeker = [m for m in mon if m["geschat_aandeel"] > grens]
    for i, m in enumerate(zeker[:30], 1):
        kph = f"{m['kph']:.0f}" + (" (eigen)" if m["kph_bron"] == "eigen" else "")
        if m["wiki_kph"]:
            kph += f" (wiki {m['wiki_kph']})"
        top = ", ".join(f"{n} {k(v)}" for n, v in m["top"])
        r.append(f"| {i} | [{m['naam']}](https://runescape.wiki/w/{m['naam'].replace(' ', '_')}){' (boss)' if m['boss'] else ''} | {m['cb']} | {m['lp']} | {m['slayer']} | "
                 f"{k(m['per_kill'])} | {kph} | {k(m['bruto'])} | **{k(m['netto'])}** | {m['geschat_aandeel']:.0%} | {top} | "
                 f"{', '.join(m['voorraad']) or '-'} | {'ja' if m['in_gids'] else '**nee**'} |")
    r += ["", f"## Onzeker: meer dan {grens:.0%} van de opbrengst leunt op drop rates zonder getal (top 10)", "",
          "Deze monsters kunnen goud waard zijn, maar de wiki geeft alleen 'Common' of 'Rare'. Eerst zelf een uur testen.", "",
          "| Monster | Cb | Slayer | netto/u | geschat | grootste opbrengst |", "|---|---|---|---|---|---|"]
    for m in [m for m in onzeker if m["netto"] > 0][:10] or []:
        r.append(f"| {m['naam']} | {m['cb']} | {m['slayer']} | {k(m['netto'])} | {m['geschat_aandeel']:.0%} | "
                 f"{', '.join(f'{n} {k(v)}' for n, v in m['top'])} |")
    nieuw = [m for m in zeker if not m["in_gids"]][:15]
    r += ["", "## Zelf ontdekt: monsters die in geen wiki-geldgids staan (top 15)", "",
          "| Monster | Cb | Slayer | netto/u | grootste opbrengst |", "|---|---|---|---|---|"]
    for m in nieuw:
        r.append(f"| {m['naam']} | {m['cb']} | {m['slayer']} | {k(m['netto'])} | {', '.join(f'{n} {k(v)}' for n, v in m['top'])} |")
    r += ["", "Weggefilterd omdat de wikipagina ze in een minigame, boss-gevecht of tijdelijke plek zet "
          "(lijst `uitsluiten_als_intro_noemt` in de config):", ""]
    for reden, namen in sorted(uitgesloten.items()):
        r.append(f"- *{reden}*: {', '.join(sorted(namen)[:12])}{' …' if len(namen) > 12 else ''}")
    r += ["", "## Speciale opkopers (winkels die meer betalen dan alchen of een general store)", "",
          "Deze NPC's kopen een item voor meer dan 40% van de itemwaarde en meer dan High Alchemy min een nature rune. "
          "Opkopers zonder quest- of achievement-eis tellen al mee in de berekeningen hierboven; die met zo'n eis niet, "
          "omdat niet bekend is of je die hebt. Sommige opkopers betalen een vast deel van de marktprijs; dat bedrag is een momentopname van de kennisbank.", "",
          "| Item | Opkoper | Plek | Prijs | anders (alch/winkel) | eis |", "|---|---|---|---|---|---|"]
    rijen, gezien = [], set()
    for o in w.opkopers:
        r_item = w.item.get(o["item"], {})
        value = r_item.get("value") or 0
        ha = r_item.get("high_alchemy_value") or 0
        anders = max(ha - w.nature if w.alch else 0, int(value * w.fractie), 0)
        if o["prijs"] > 0.4 * value and o["prijs"] > anders * 1.2 and o["prijs"] >= 100:
            rijen.append((o["prijs"] - anders, o, anders))
    for _, o, anders in sorted(rijen, key=lambda x: -x[0]):
        if o["item"] in gezien:
            continue
        gezien.add(o["item"])
        if len(gezien) > 60:
            break
        eis = o["eis"]["tekst"] or "-"
        if not o["eis"]["haalbaar"]:
            eis += " (level te laag)"
        r.append(f"| {o['item']} | {o['winkel']} | {o['plek']} | {k(o['prijs'])} | {k(anders)} | {eis} |")
    if ev:
        r += ["", "## Evenementen zonder gevecht", "",
              "Waarde per actie uit de droptabel (ironman-kansen); het aantal acties per keer is een schatting.", "",
              "| Bron | per actie | per keer | uitleg |", "|---|---|---|---|"]
        for e in ev:
            r.append(f"| [{e['naam']}](https://runescape.wiki/w/{e['pagina'].replace(' ', '_')}) | {e['per_actie']:,.0f} | "
                     f"**{k(e['per_keer'])}** ({e['acties']} acties) | {e['uitleg']} |")
    r += ["", f"## Pickpocketen (Thieving {cfg['levels']['Thieving']}, {s['pickpocket_pogingen_per_uur']} pogingen per uur geschat)", "",
          "| # | NPC | Thieving | per poging | per uur | grootste opbrengst |", "|---|---|---|---|---|---|"]
    for i, p in enumerate(pp[:15], 1):
        r.append(f"| {i} | {p['naam']} | {p['eis']} | {p['per_poging']:.0f} | **{k(p['per_uur'])}** | "
                 f"{', '.join(f'{n} {v:.0f}' for n, v in p['top'])} |")
    ok = [x for x in sk if not x["tekort"]]
    def regel(i, x):
        naam = x["naam"] + (" (per keer)" if x["terugkerend"] else "")
        tempo = f"**{k(x['netto'])}**/u"
        uren = x["uren_week"]
        if uren is not None and uren < 1:
            tempo = f"**{k(x['netto'] * uren)}** per week (winkelvoorraad op na {uren * 60:.0f} min)"
        elif uren is not None and uren < 40:
            tempo += f", winkelvoorraad op na {uren:.1f} u per week"
        return (f"| {i} | [{naam}](https://runescape.wiki/w/{x['pagina'].replace(' ', '_')}) | {tempo} | "
                f"{', '.join(x['zelf']) or '-'} | {', '.join(x['quests']) or '-'} |")
    kop = ["| # | Methode | per uur | eigen grondstof | questeisen |", "|---|---|---|---|---|"]
    r += ["", "## Skilling A: zonder eigen grondstoffen (alleen winkels of niets)", "",
          "Wiki-geldgidsen herrekend naar ironman-waarde, alleen waar je de levels voor hebt. Grondstoffen tegen winkelprijs. "
          "Is de winkelvoorraad (alle winkels samen, bouwt in 7 dagen op) te klein voor een uur, dan staat er een weekbedrag. "
          "Terugkerende methodes zijn per keer.", ""] + kop
    for i, x in enumerate([x for x in ok if not x["zelf"]][:20], 1):
        r.append(regel(i, x))
    r += ["", "## Skilling B: waarde toevoegen aan grondstoffen die je zelf verzamelt", "",
          "Hier telt de eigen grondstof tegen zijn eigen ironman-waarde: het bedrag is wat het verwerken **extra** oplevert "
          "bovenop gewoon alchen of verkopen, als je de grondstof al hebt. Het verzamelen kost apart tijd.", ""] + kop
    for i, x in enumerate([x for x in ok if x["zelf"]][:15], 1):
        r.append(regel(i, x))
    def gat(x):
        skill, level = x["tekort"][0].rsplit(" ", 1)
        return int(level) - cfg["levels"][skill]
    bijna = sorted([x for x in sk if len(x["tekort"]) == 1 and gat(x) <= 10], key=lambda x: -x["netto"])[:10]
    r += ["", "## Bijna binnen bereik (één skill hooguit 10 levels te laag)", "", "| Methode | ironman/u | eigen grondstof | mist |", "|---|---|---|---|"]
    for x in bijna:
        r.append(f"| {x['naam']} | {k(x['netto'])} | {', '.join(x['zelf']) or '-'} | {x['tekort'][0]} |")
    r.append("")
    return "\n".join(r)


def evenementen(kb, cfg, w: Waarden):
    """Bronnen zonder gevecht (bijv. scarabs in Menaphos platstampen): waarde per actie uit de droptabel,
    aantal acties per keer is een schatting uit de config."""
    s = cfg["schattingen"]
    lijst = {e["bron"]: e for e in cfg.get("evenementen", [])}
    per, bronnen = defaultdict(float), defaultdict(lambda: defaultdict(float))
    for r in bucket(kb, "dropsline"):
        d = json.loads(r["drop_json"])
        bron = (d.get("Dropped from") or r.get("page_name") or "").split("#")[0]
        if bron not in lijst:
            continue
        noten = " ".join(n.get("content", "") for n in d.get("Rarity Notes") or [] if isinstance(n, dict))
        if "Non-Ironman only" in noten:
            continue
        p, _ = kans(d.get("Rarity"), s["zeldzaamheid_zonder_getal"])
        item = d.get("Dropped item") or ""
        stuk, _ = w.per_stuk(item, d.get("Drop Value"))
        per[bron] += p * gem_aantal(d) * stuk
        bronnen[bron][item] += p * gem_aantal(d) * stuk
    rijen = []
    for bron, e in lijst.items():
        if per[bron] <= 0:
            continue
        rijen.append({"naam": e.get("naam", bron), "pagina": bron, "per_actie": per[bron], "acties": e["acties_per_keer"],
                      "per_keer": per[bron] * e["acties_per_keer"], "uitleg": e.get("uitleg", ""), "eis": e.get("eisen", {}),
                      "int": e.get("tempo", "actief"), "top": sorted(bronnen[bron].items(), key=lambda x: -x[1])[:3]})
    return sorted(rijen, key=lambda r: -r["per_keer"])


def data_json(cfg, w, mon, rune_uitleg, pp, sk, stand, ev=()) -> dict:
    """Compacte data voor de interface (research/scripts/geld_ui.html)."""
    s = cfg["schattingen"]
    rond = lambda x: int(round(x))
    rijen = []
    for m in mon[:220]:
        rijen.append({"t": "monster", "n": m["naam"], "w": f"https://runescape.wiki/w/{m['naam'].replace(' ', '_')}",
                      "eis": {"Slayer": m["slayer"]}, "cb": m["cb"], "lp": m["lp"], "hit": m["max_hit"],
                      "pk": rond(m["per_kill"]), "kphEigen": m["kph"] if m["kph_bron"] == "eigen" else None,
                      "wikiKph": m["wiki_kph"], "food": rond(m["food"]), "geschat": round(m["geschat_aandeel"], 2),
                      "boss": m["boss"], "gids": m["in_gids"], "int": "actief",
                      "top": [[n, rond(v)] for n, v in m["top"]], "ook": m["voorraad"]})
    for p in pp:
        rijen.append({"t": "pickpocket", "n": p["naam"], "w": f"https://runescape.wiki/w/{p['naam'].replace(' ', '_')}",
                      "eis": {"Thieving": p["eis"]}, "uur": rond(p["per_uur"]), "pp": round(p["per_poging"], 1),
                      "int": "half", "geschat": 0, "gids": True, "top": [[n, round(v, 1)] for n, v in p["top"]]})
    for e in ev:
        rijen.append({"t": "event", "n": e["naam"], "w": f"https://runescape.wiki/w/{e['pagina'].replace(' ', '_')}",
                      "eis": e["eis"], "uur": rond(e["per_keer"]), "pa": rond(e["per_actie"]), "acties": e["acties"],
                      "uitleg": e["uitleg"], "keer": True, "int": e["int"], "geschat": 0, "gids": False,
                      "top": [[n, rond(v)] for n, v in e["top"]]})
    for x in sk:
        if x["netto"] <= 0:
            continue
        intensiteit = {"low": "afk", "moderate": "half", "high": "actief"}.get(x["intensiteit"].lower(), "half")
        rijen.append({"t": "skilling", "n": x["naam"], "w": f"https://runescape.wiki/w/{x['pagina'].replace(' ', '_')}",
                      "eis": x["skills"], "q": x["quests"], "uur": rond(x["netto"]),
                      "zelf": x["zelf"], "keer": x["terugkerend"], "int": intensiteit, "geschat": 0, "gids": True,
                      "urenWeek": round(x["uren_week"], 2) if x["uren_week"] is not None else None})
    opk = []
    gezien = set()
    for o in sorted(w.opkopers, key=lambda o: -o["prijs"]):
        it = w.item.get(o["item"], {})
        value, ha = it.get("value") or 0, it.get("high_alchemy_value") or 0
        anders = max(ha - w.nature if w.alch else 0, int(value * w.fractie), 0)
        if o["prijs"] > 0.4 * value and o["prijs"] > anders * 1.2 and o["prijs"] >= 100 and o["item"] not in gezien:
            gezien.add(o["item"])
            opk.append({"i": o["item"], "k": o["winkel"], "p": o["plek"], "prijs": rond(o["prijs"]), "anders": rond(anders),
                        "eis": o["eis"]["tekst"]})
    return {"stand": stand, "gemaakt": datetime.date.today().isoformat(), "levels": cfg["levels"],
            "s": {k: s[k] for k in ("schade_per_seconde", "overhead_per_kill_s", "max_kills_per_uur", "efficientie",
                                     "max_geschat_aandeel")},
            "runesUur": rond(rune_kosten_per_uur.cache[0]), "runeUitleg": rune_uitleg, "rijen": rijen, "opkopers": opk[:60]}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kennisbank", default="kennisbank")
    ap.add_argument("--config", default="research/geldmethodes-config.json")
    ap.add_argument("--uit", default="research/Geldmethodes ironman.md")
    ap.add_argument("--html", nargs="*", default=["research/Geldmethodes.html", "app/public/geld.html"],
                    help="waar de interface heen moet (leeg = geen)")
    a = ap.parse_args()
    kb = pathlib.Path(a.kennisbank)
    cfg = json.loads(pathlib.Path(a.config).read_text(encoding="utf-8"))
    w = Waarden(kb, cfg["schattingen"], cfg["levels"])
    gidsen = wiki_gidsen(kb)
    mon, rune_uitleg, uitgesloten = monsters(kb, cfg, w, gidsen)
    pp = pickpocket(kb, cfg, w)
    sk = skilling(cfg, w, gidsen)
    ev = evenementen(kb, cfg, w)
    stand = "onbekend"
    changes = kb / "CHANGES.md"
    if changes.exists():
        stand = next((l.strip() for l in changes.read_text(encoding="utf-8").splitlines() if l.startswith("Stand")), stand)
    pathlib.Path(a.uit).write_text(rapport(cfg, w, mon, rune_uitleg, uitgesloten, pp, sk, stand, ev), encoding="utf-8")
    sjabloon = pathlib.Path(__file__).with_name("geld_ui.html").read_text(encoding="utf-8")
    data = json.dumps(data_json(cfg, w, mon, rune_uitleg, pp, sk, stand, ev), ensure_ascii=False, separators=(",", ":"))
    html = sjabloon.replace("/*DATA*/null", data.replace("</", "<\\/"))
    for pad in a.html:
        pathlib.Path(pad).write_text(html, encoding="utf-8")
    print(f"{len(mon)} monsters, {len(pp)} pickpocket-NPC's, {len(sk)} skillingmethodes -> {a.uit}")


if __name__ == "__main__":
    main()
