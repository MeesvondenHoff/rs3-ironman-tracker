"""Bouwt de data voor de hub-pagina's (ironman-pad, collectielog) uit de kennisbank.

    python -I research/scripts/hub_data.py [--kennisbank kennisbank]

Schrijft app/public/hub-data.js (window.HUB_DATA). Niet met de hand bewerken.
- quests: naam, lengte, moeilijkheid, members, questpunten, skill-eisen (quest-bucket), ironman-noot
  (|ironman = in Quest details), XP-beloningen en de belangrijkste unlock-regels (quest_rewards).
  Quest-voorwaarden (andere quests) staan niet in de kennisbank; de pagina zegt dat erbij.
- klaar: quests die redjohndeere af heeft (RuneMetrics-snapshot 2026-11-04 plus meldingen daarna).
- collectie: boss_collection_log (per boss de unieke items).
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re

# Quests met een grote ironman-waarde (CLAUDE.md, ironman-guides op de wiki): unlocks, gear, Slayer, magic.
KERN = {
    "Smoking Kills": "full Slayer points and Sumona",
    "Priest in Peril": "access to Morytania",
    "Lunar Diplomacy": "Lunar spellbook, astral altar, Livid Farm",
    "Desert Treasure": "Ancient Magicks",
    "The Fremennik Trials": "Rellekka, Fremennik gear",
    "Animal Magnetism": "Ava's devices (ammo saving)",
    "Rune Mysteries": "Runecrafting and the Rune Essence mine",
    "Dragon Slayer": "rune platebody, green d'hide body, anti-dragon shield",
    "Lost City": "dragon longsword and dagger, Zanaris",
    "Heroes' Quest": "dragon battleaxe, Heroes' Guild",
    "Legends' Quest": "Legends' Guild",
    "Roving Elves": "crystal equipment",
    "Plague's End": "Prifddinas",
    "Eadgar's Ruse": "Herblore XP, Trollheim teleport",
    "Evil Dave's Big Day Out": "Herblore and Agility lamp",
    "Ghosts Ahoy": "Ectophial, Prayer XP",
    "The Blood Pact": "Caitlin's staff (free air runes), Kayle's chargebow",
    "Eclipse of the Heart": "Gift of Friendship",
    "The Spirit of War": "tier 70 Necromancy gear",
    "Necromancy!": "Necromancy",
    "Kili Row": "Necromancy tiers",
    "Rune Mythos": "necromantic runes",
    "Visions of Havenhythe": "Ivar, King of Bones",
    "Nomad's Requiem": "Soul Wars rewards, Nomad",
    "The Lord of Vampyrium": "blisterwood weapons",
    "Carnillean Rising": "treasure chest, XP",
    "Recipe for Disaster": "Culinaromancer's gloves and chest",
    "Monkey Madness": "dragon scimitar, Ape Atoll",
    "Fairy Tale I - Growing Pains": "magic secateurs",
    "Fairy Tale II - Cure a Queen": "fairy rings",
    "Love Story": "POH portal room options",
    "Ritual of the Mahjarrat": "Mahjarrat series",
    "While Guthix Sleeps": "Dragon kiteshield, Guthix",
    "Underground Pass": "Iban's staff",
    "Temple of Ikov": "Armadyl pendant",
    "Swept Away": "Broomstick, Magic XP",
    "Shilo Village": "Shilo Village gem mine",
    "Druidic Ritual": "Herblore",
    "Wolf Whistle": "Summoning",
    "Ghosts from the Past": "Mahjarrat series",
}
# Na de RuneMetrics-snapshot van 2026-11-04 afgeronde quests (meldingen Hoff, project-geheugen).
OOK_KLAAR = ["Desert Treasure", "The Fremennik Trials", "Lost City", "Sea Slug", "Beneath Cursed Tides",
             "Fishing Contest", "Eadgar's Ruse"]


def jsonl(pad: pathlib.Path):
    with pad.open(encoding="utf-8") as f:
        for regel in f:
            if regel.strip():
                yield json.loads(regel)


def getal(x):
    try:
        return float(str(x).replace(",", ""))
    except (TypeError, ValueError):
        return None


def kaal(t: str) -> str:
    """Wikitekst naar platte tekst."""
    t = re.sub(r"<span class=\"xpreward\"[^>]*data-skill=\"([^\"]+)\"[^>]*data-xp=\"([^\"]+)\"[^>]*>.*?</span>", r"\2 \1 XP", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\[\[File:[^]]*\]\]", "", t)
    t = re.sub(r"\[\[[^]|]*\|\[Name\],?\s*([^]]*)\]\]", r"\1", t)
    t = re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", t)
    t = re.sub(r"\{\{[^{}]*\}\}", "", t)
    t = re.sub(r"'''?", "", t)
    return re.sub(r"\s+", " ", t).strip()


def ironman_noot(kb: pathlib.Path, naam: str) -> str:
    letter = naam[0].lower() if naam[0].isalpha() else "_"
    pad = kb / "wiki" / letter / (naam.replace("/", "_").replace(":", "_") + ".md")
    if not pad.exists():
        return ""
    t = pad.read_text(encoding="utf-8")
    m = re.search(r"\n\|ironman\s*=(.*?)\n\|[a-z_]+\s*=", t, re.S)
    if not m:
        return ""
    tekst = m.group(1)
    tekst = re.sub(r"\{\{Skillreq\|([^|}]+)\|(\d+)[^}]*\}\}", r"\1 \2", tekst)
    return kaal(tekst.replace("\n*", "; ").strip("; \n"))[:300]


def quests(kb: pathlib.Path) -> list:
    beloning = {r["page_name"]: r for r in jsonl(kb / "buckets" / "quest_rewards.jsonl")}
    info = {r["page_name"]: r for r in jsonl(kb / "buckets" / "infobox_quest.jsonl")}
    uit = []
    for r in jsonl(kb / "buckets" / "quest.jsonl"):
        naam = r["page_name"]
        j = json.loads(r.get("json") or "{}")
        if (j.get("league_region_req") or "").lower() == "impossible" and "can't be completed" in (j.get("league_region") or ""):
            pass  # alleen een League-noot; de quest zelf bestaat gewoon
        ib = info.get(naam, {})
        if ib.get("removal_date") or (ib.get("quest_type") not in (None, "quest", "miniquest", "saga")):
            continue
        skills = {}
        for sk, lv in re.findall(r'data-skill="([^"]+)" data-level="(\d+)"', j.get("requirements") or ""):
            skills[sk] = max(skills.get(sk, 0), int(lv))
        b = beloning.get(naam, {})
        xp = {}
        for regel in b.get("rewards_skill_xp") or []:
            sk, _, rest = str(regel).partition(":")
            v = getal(re.sub(r"[^\d,.]", "", rest.split(" ")[0]))
            if sk and v:
                xp[sk] = xp.get(sk, 0) + int(v)
        unlocks = []
        for regel in (b.get("rewards") or "").split("\n"):
            if regel.startswith("* ") and not regel.startswith("**") and "xpreward" not in regel:
                t = kaal(regel[2:])
                if t and len(unlocks) < 5:
                    unlocks.append(t[:140])
        uit.append({
            "n": naam, "mq": ib.get("quest_type") == "miniquest", "m": bool(ib.get("is_members_only", True)),
            "len": r.get("official_length") or j.get("length") or "", "dif": ib.get("official_difficulty") or "",
            "qp": int(b.get("quest_points") or 0), "sk": skills, "xp": xp, "un": unlocks,
            "iron": ironman_noot(kb, naam), "kern": KERN.get(naam, ""),
            "serie": ib.get("official_series") or "",
        })
    return sorted(uit, key=lambda q: q["n"].lower())


def collectie(kb: pathlib.Path) -> dict:
    uit = {}
    for r in jsonl(kb / "buckets" / "boss_collection_log.jsonl"):
        j = json.loads(r.get("json") or "{}")
        items = [j[k] for k in sorted(j, key=lambda k: (re.sub(r"\d", "", k), int(re.sub(r"\D", "", k) or 0)))
                 if re.fullmatch(r"(item|drop)\d+", k) and j[k]]
        if items:
            uit[r.get("id") or r["page_name"]] = items
    return uit


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--kennisbank", default="kennisbank")
    ap.add_argument("--uit", default="app/public/hub-data.js")
    a = ap.parse_args()
    kb = pathlib.Path(a.kennisbank)
    snap = json.loads(pathlib.Path("app/src/data/quests-snapshot.json").read_text(encoding="utf-8"))
    klaar = sorted({q["title"] for q in snap["quests"] if q.get("status") == "COMPLETED"} | set(OOK_KLAAR))
    data = {"gemaakt": datetime.date.today().isoformat(), "quests": quests(kb), "klaar": {"redjohndeere": klaar},
            "collectie": collectie(kb),
            "levels": json.loads(pathlib.Path("research/geldmethodes-config.json").read_text(encoding="utf-8"))["levels"]}
    tekst = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    pathlib.Path(a.uit).write_text("// Gegenereerd door research/scripts/hub_data.py uit de kennisbank. Niet met de hand bewerken.\n"
                                   f"window.HUB_DATA = {tekst};\n", encoding="utf-8")
    print(f"{a.uit}: {len(data['quests'])} quests, {len(klaar)} af (redjohndeere), {len(data['collectie'])} collectielogs, "
          f"{len(tekst) // 1024} KB")


if __name__ == "__main__":
    main()
