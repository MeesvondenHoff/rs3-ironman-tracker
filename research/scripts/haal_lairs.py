"""Haalt per boss een plaatje van zijn lair van de RS3-wiki, als achtergrond voor de schadecalculator.

Draait in de GitHub Action `lairs.yml` (de cloudcontainer kan de wiki niet bereiken).
Invoer: research/lairs-lijst.json, per boss een lijst wiki-bestanden (eerste die bestaat wint).
Uitvoer in --out: lair/<boss>.webp (max 1600 px breed), lairs.json {boss: bestand}, LOG.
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
UA = "OnsPapTracker-lairs/0.1 (private RS3 ironman tracker; contact via github MeesvondenHoff)"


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


def url_van(bestand: str) -> str | None:
    q = urllib.parse.urlencode({"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size",
                                "redirects": 1, "maxlag": 5, "titles": bestand})
    for p in json.loads(haal(f"{API}?{q}")).get("query", {}).get("pages", {}).values():
        if p.get("imageinfo"):
            return p["imageinfo"][0]["url"]
    return None


def zoek(term: str, n: int = 12) -> list[str]:
    """Bestandsnamen (File:) op de wiki die bij een zoekterm passen."""
    q = urllib.parse.urlencode({"action": "query", "format": "json", "list": "search", "srnamespace": 6,
                                "srlimit": n, "maxlag": 5, "srsearch": term})
    return [r["title"] for r in json.loads(haal(f"{API}?{q}")).get("query", {}).get("search", [])]


def zoekronde(termen: dict, out: pathlib.Path):
    """Schrijft per boss kleine voorbeelden van zoektreffers naar zoek/, plus zoek.json, om met de hand te kiezen."""
    (out / "zoek").mkdir(parents=True, exist_ok=True)
    gezien, res, i = {}, {}, 0
    for boss, ts in termen.items():
        res[boss] = []
        for t in ts:
            for b in zoek(t):
                time.sleep(0.3)
                if b in gezien:
                    res[boss].append(gezien[b])
                    continue
                u = url_van(b)
                if not u or not u.lower().split("?")[0].endswith((".png", ".jpg", ".jpeg")):
                    continue
                try:
                    img = Image.open(io.BytesIO(haal(u))).convert("RGB")
                except Exception as e:  # noqa: BLE001
                    print(f"zoek {b}: {e}", flush=True)
                    continue
                w, h = img.size
                img.thumbnail((320, 320))
                i += 1
                naam = f"zoek/{i:03d}.webp"
                img.save(out / naam, quality=70)
                gezien[b] = {"bestand": b, "plaatje": naam, "maat": f"{w}x{h}"}
                res[boss].append(gezien[b])
                print(f"zoek {boss} [{t}]: {b} ({w}x{h}) -> {naam}", flush=True)
    (out / "zoek.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lijst", default="research/lairs-lijst.json")
    ap.add_argument("--out", default="lairs")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    (out / "lair").mkdir(parents=True, exist_ok=True)
    lijst = json.loads(pathlib.Path(a.lijst).read_text(encoding="utf-8"))
    termen = lijst.pop("_zoek", None)
    if termen:
        zoekronde(termen, out)
    klaar, per_bestand = {}, {}
    for boss, kandidaten in lijst.items():
        for b in kandidaten:
            if b in per_bestand:
                klaar[boss] = per_bestand[b]
                print(f"{boss}: {b} (al opgehaald)", flush=True)
                break
            u = url_van(b)
            time.sleep(0.3)
            if not u:
                print(f"{boss}: {b} bestaat niet", flush=True)
                continue
            img = Image.open(io.BytesIO(haal(u))).convert("RGB")
            img.thumbnail((1600, 1600), Image.LANCZOS)
            naam = "lair/" + "".join(c if c.isalnum() else "-" for c in boss.lower()).strip("-") + ".webp"
            img.save(out / naam, quality=78)
            klaar[boss] = per_bestand[b] = naam
            print(f"{boss}: {b} -> {naam} ({img.width}x{img.height})", flush=True)
            break
        else:
            print(f"{boss}: geen plaatje gevonden", flush=True)
    (out / "lairs.json").write_text(json.dumps(klaar, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"klaar: {len(klaar)}/{len(lijst)} lairs")


if __name__ == "__main__":
    main()
