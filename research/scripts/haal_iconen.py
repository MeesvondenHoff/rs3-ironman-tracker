"""Haalt de itemiconen en bossplaatjes voor de schadecalculator van de RS3-wiki.

Draait in de GitHub Action `iconen.yml` (de cloudcontainer kan de wiki niet bereiken).
Invoer: research/iconen-lijst.json (geschreven door schade_data.py): per item het
wiki-bestand, plus een bestand per boss. Uitvoer in --out:
  sheet-<n>.png   spritesheets van 64 x 64 vakjes van 32 x 32 pixels
  index.json      {"cel": 32, "kolommen": 64, "items": {naam: [sheet, vak]}, "bosses": {naam: bestand}}
  boss/<n>.webp   bossplaatjes, maximaal 480 pixels hoog
  ONTBREEKT.txt   bestanden die de wiki niet kent

Netjes voor de wiki: beschrijvende User-Agent, maxlag, één verzoek tegelijk.
"""
from __future__ import annotations

import argparse
import io
import json
import pathlib
import time
import urllib.parse
import urllib.request

from PIL import Image

API = "https://runescape.wiki/api.php"
UA = "OnsPapTracker-iconen/0.1 (private RS3 ironman tracker; contact via github MeesvondenHoff)"
CEL, KOL = 32, 64


def haal(url: str) -> bytes:
    for poging in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - netwerk: opnieuw proberen
            wacht = 5 * 2 ** poging
            print(f"  fout {e} bij {url[:90]}, opnieuw over {wacht}s", flush=True)
            time.sleep(wacht)
    raise RuntimeError(f"kon {url} niet ophalen")


def urls(bestanden: list[str]) -> dict[str, str]:
    """Bestandsnaam -> download-URL, via imageinfo in groepjes van 50."""
    uit: dict[str, str] = {}
    for i in range(0, len(bestanden), 50):
        groep = bestanden[i:i + 50]
        q = urllib.parse.urlencode({"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url",
                                    "redirects": 1, "maxlag": 5, "titles": "|".join(groep)})
        d = json.loads(haal(f"{API}?{q}"))
        terug = {}
        for n in d.get("query", {}).get("normalized", []) + d.get("query", {}).get("redirects", []):
            terug[n["to"]] = terug.get(n["from"], n["from"])
        for p in d.get("query", {}).get("pages", {}).values():
            info = p.get("imageinfo")
            if info:
                bron = p["title"]
                while bron in terug:
                    bron = terug[bron]
                uit[bron] = info[0]["url"]
        if i % 1000 == 0:
            print(f"imageinfo {i}/{len(bestanden)}", flush=True)
        time.sleep(0.2)
    return uit


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lijst", default="research/iconen-lijst.json")
    ap.add_argument("--out", default="iconen")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    (out / "boss").mkdir(parents=True, exist_ok=True)
    lijst = json.loads(pathlib.Path(a.lijst).read_text(encoding="utf-8"))

    bestanden = sorted(set(lijst["items"].values()) | set(lijst["bosses"].values()))
    print(f"{len(bestanden)} bestanden", flush=True)
    url = urls(bestanden)
    ontbreekt = [b for b in bestanden if b not in url]

    # Itemiconen in spritesheets; gelijke bestanden delen een vak.
    vak_van: dict[str, int] = {}
    vellen: list[Image.Image] = []
    for n, b in enumerate(sorted(set(lijst["items"].values()))):
        if b not in url:
            continue
        try:
            img = Image.open(io.BytesIO(haal(url[b]))).convert("RGBA")
        except Exception as e:  # noqa: BLE001 - kapot plaatje: overslaan
            print(f"  overslaan {b}: {e}", flush=True)
            ontbreekt.append(b)
            continue
        img.thumbnail((CEL, CEL), Image.LANCZOS)
        vak = len(vak_van)
        vel, plek = divmod(vak, KOL * KOL)
        if vel == len(vellen):
            vellen.append(Image.new("RGBA", (CEL * KOL, CEL * KOL), (0, 0, 0, 0)))
        x, y = (plek % KOL) * CEL + (CEL - img.width) // 2, (plek // KOL) * CEL + (CEL - img.height) // 2
        vellen[vel].paste(img, (x, y), img)
        vak_van[b] = vak
        if n % 500 == 0:
            print(f"iconen {n}", flush=True)
        time.sleep(0.05)
    for i, v in enumerate(vellen):
        v.save(out / f"sheet-{i}.png", optimize=True)

    bosses = {}
    for naam, b in lijst["bosses"].items():
        if b not in url:
            continue
        img = Image.open(io.BytesIO(haal(url[b]))).convert("RGBA")
        img.thumbnail((480, 480), Image.LANCZOS)
        bestand = "boss/" + "".join(c if c.isalnum() else "-" for c in naam.lower()).strip("-") + ".webp"
        img.save(out / bestand, quality=82)
        bosses[naam] = bestand

    items = {naam: divmod(vak_van[b], KOL * KOL) for naam, b in lijst["items"].items() if b in vak_van}
    (out / "index.json").write_text(json.dumps({"cel": CEL, "kolommen": KOL, "items": items, "bosses": bosses},
                                               ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (out / "ONTBREEKT.txt").write_text("\n".join(sorted(set(ontbreekt))), encoding="utf-8")
    print(f"klaar: {len(items)} items in {len(vellen)} vellen, {len(bosses)} bosses, {len(set(ontbreekt))} ontbreken")


if __name__ == "__main__":
    main()
