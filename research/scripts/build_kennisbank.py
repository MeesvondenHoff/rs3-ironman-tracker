#!/usr/bin/env python3
"""Bouwt de interne RS3-kennisbank uit runescape.wiki.

Twee delen:
1. Alle Bucket-tabellen van de wiki (gestructureerde data: items, monsters,
   quests, winkels, enz.) als JSONL in <out>/buckets/.
2. Alle artikelen (namespace 0, geen redirects) als opgeschoonde wikitekst,
   één bestand per pagina in <out>/wiki/<letter>/<titel>.md, met een index
   (<out>/index.tsv) en een wijzigingsrapport (<out>/CHANGES.md).

Incrementeel: staat er al een vorige kennisbank in <out>, dan worden alleen
pagina's opgehaald waarvan de revisie veranderde.

Netjes voor de wiki: beschrijvende User-Agent, maxlag, ongeveer één verzoek per
seconde, terugvallen bij 429/5xx. Alleen standaardbibliotheek.

Licentie van de inhoud: CC BY-NC-SA 3.0 (runescape.wiki). Elke pagina houdt
haar bron-URL.

Gebruik:
    python -I research/scripts/build_kennisbank.py --out kb
    python -I research/scripts/build_kennisbank.py --out kb --limit-pages 200   # proefrun
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://runescape.wiki/api.php"
WIKI = "https://runescape.wiki/w/"
UA = "OnsPapTracker-kennisbank/0.1 (private RS3 ironman tracker; contact via github MeesvondenHoff)"
BUCKET_NS = 9592
DELAY = 1.0
BUCKET_PAGE = 1000
MAX_FILE_BYTES = 40 * 1024 * 1024

_last_call = 0.0


def log(msg: str) -> None:
    print(f"[{dt.datetime.now(dt.timezone.utc):%H:%M:%S}] {msg}", flush=True)


def api(params: dict, tries: int = 6) -> dict:
    """Eén API-verzoek, met pauze, maxlag en herhalen."""
    global _last_call
    params = {**params, "format": "json", "formatversion": "2", "maxlag": "5"}
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(tries):
        wait = _last_call + DELAY - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        _last_call = time.monotonic()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                retry = int(e.headers.get("Retry-After") or 0) or 5 * 2**attempt
                log(f"HTTP {e.code}, opnieuw over {retry}s")
                time.sleep(min(retry, 300))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            log(f"Fout {e!r}, opnieuw")
            time.sleep(5 * 2**attempt)
            continue
        err = data.get("error")
        if isinstance(err, dict) and err.get("code") == "maxlag":
            time.sleep(10)
            continue
        return data
    raise RuntimeError(f"API bleef falen: {url[:200]}")


# ---------------------------------------------------------------- buckets

def bucket_name(title: str) -> str:
    name = title.split(":", 1)[1] if ":" in title else title
    return name.strip().lower().replace(" ", "_")


def parse_bucket_fields(content: str) -> list[str]:
    """Veldnamen uit de definitie op een Bucket:-pagina (JSON)."""
    try:
        obj = json.loads(content)
    except (json.JSONDecodeError, TypeError):
        return re.findall(r'"([a-z0-9_]+)"\s*:\s*\{', content or "")
    if isinstance(obj, dict):
        return [k for k in obj.keys() if re.fullmatch(r"[a-z0-9_]+", k)]
    return []


def list_titles(ns: int) -> list[str]:
    titles, cont = [], {}
    while True:
        d = api({"action": "query", "list": "allpages", "apnamespace": ns, "aplimit": "max", **cont})
        titles += [p["title"] for p in d.get("query", {}).get("allpages", [])]
        if "continue" not in d:
            return titles
        cont = d["continue"]


def page_contents(titles: list[str]) -> dict[str, str]:
    out = {}
    for i in range(0, len(titles), 50):
        d = api({"action": "query", "titles": "|".join(titles[i:i + 50]), "prop": "revisions",
                 "rvprop": "content", "rvslots": "main"})
        for p in d.get("query", {}).get("pages", []):
            revs = p.get("revisions") or []
            if revs:
                out[p["title"]] = revs[0]["slots"]["main"].get("content", "")
    return out


def lua_str(s: str) -> str:
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"


def bucket_query(name: str, fields: list[str], offset: int) -> str:
    sel = ",".join(lua_str(f) for f in fields)
    return f"bucket({lua_str(name)}).select({sel}).limit({BUCKET_PAGE}).offset({offset}).run()"


def fetch_bucket(name: str, fields: list[str]) -> list[dict]:
    want = ["page_name"] + [f for f in fields if f != "page_name"]
    rows: list[dict] = []
    offset = 0
    while True:
        d = api({"action": "bucket", "query": bucket_query(name, want, offset)})
        if d.get("error") and "page_name" in want and offset == 0:
            log(f"  {name}: zonder page_name opnieuw ({str(d['error'])[:120]})")
            want = [f for f in want if f != "page_name"]
            continue
        if d.get("error"):
            raise RuntimeError(f"bucket {name}: {str(d['error'])[:300]}")
        batch = d.get("bucket") or []
        rows += batch
        if len(batch) < BUCKET_PAGE:
            return rows
        offset += BUCKET_PAGE


def write_jsonl(path_base: str, rows: list[dict]) -> list[str]:
    """Schrijft gesorteerde JSONL; boven MAX_FILE_BYTES in delen (.1, .2, ...)."""
    lines = sorted(json.dumps(r, sort_keys=True, ensure_ascii=False) + "\n" for r in rows)
    total = sum(len(l.encode()) for l in lines)
    if total <= MAX_FILE_BYTES:
        parts = [lines]
    else:
        parts, buf, size = [], [], 0
        for line in lines:
            b = len(line.encode())
            if buf and size + b > MAX_FILE_BYTES:
                parts.append(buf)
                buf, size = [], 0
            buf.append(line)
            size += b
        parts.append(buf)
    files = []
    for i, part in enumerate(parts, 1):
        name = f"{path_base}.jsonl" if len(parts) == 1 else f"{path_base}.{i}.jsonl"
        with open(name, "w", encoding="utf-8") as fh:
            fh.writelines(part)
        files.append(name)
    return files


def build_buckets(out: str, only: list[str] | None) -> list[tuple[str, int, int]]:
    bdir = os.path.join(out, "buckets")
    os.makedirs(bdir, exist_ok=True)
    for f in os.listdir(bdir):
        os.remove(os.path.join(bdir, f))
    titles = list_titles(BUCKET_NS)
    log(f"{len(titles)} Bucket-tabellen gevonden")
    defs = page_contents(titles)
    summary = []
    for title in sorted(titles):
        name = bucket_name(title)
        if only and name not in only:
            continue
        fields = parse_bucket_fields(defs.get(title, ""))
        if not fields:
            log(f"  {name}: geen velden gevonden, overgeslagen")
            summary.append((name, -1, 0))
            continue
        try:
            rows = fetch_bucket(name, fields)
        except Exception as e:  # één tabel mag de rest niet tegenhouden
            log(f"  {name}: FOUT {e}")
            summary.append((name, -1, len(fields)))
            continue
        write_jsonl(os.path.join(bdir, name), rows)
        log(f"  {name}: {len(rows)} rijen, {len(fields)} velden")
        summary.append((name, len(rows), len(fields)))
    with open(os.path.join(bdir, "_velden.json"), "w", encoding="utf-8") as fh:
        json.dump({bucket_name(t): parse_bucket_fields(defs.get(t, "")) for t in titles}, fh,
                  ensure_ascii=False, indent=1, sort_keys=True)
    return summary


# ---------------------------------------------------------------- pagina's

CAT_RE = re.compile(r"\[\[\s*Category\s*:\s*([^\]|]+)(?:\|[^\]]*)?\]\]", re.I)


def clean_wikitext(text: str) -> tuple[str, list[str]]:
    """Maakt wikitekst leesbaarder en geeft de categorieën terug."""
    cats = [c.strip() for c in CAT_RE.findall(text)]
    t = CAT_RE.sub("", text)
    t = re.sub(r"<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"<ref[^>/]*/>", "", t)
    t = re.sub(r"<ref[^>]*>.*?</ref>", "", t, flags=re.S | re.I)
    t = re.sub(r"<gallery[^>]*>.*?</gallery>", "", t, flags=re.S | re.I)
    t = re.sub(r"\[\[\s*(?:File|Image)\s*:[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]", "", t, flags=re.I)
    t = re.sub(r"\[\[[a-z]{2}(?:-[a-z]+)?:[^\]]*\]\]", "", t)  # interwiki-taallinks
    t = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", t)
    t = re.sub(r"\[\[([^\]]+)\]\]", r"\1", t)
    t = re.sub(r"\[(https?://[^\s\]]+)\s+([^\]]+)\]", r"\2 (\1)", t)
    t = re.sub(r"'''''(.*?)'''''", r"\1", t)
    t = re.sub(r"'''(.*?)'''", r"\1", t)
    t = re.sub(r"''(.*?)''", r"\1", t)
    t = re.sub(r"__[A-Z]+__", "", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip() + "\n", cats


def safe_name(title: str) -> str:
    s = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "_", title).strip(" .")
    return s[:150] or "_"


def assign_paths(titles: list[str]) -> dict[str, str]:
    """Stabiel pad per titel; botsingen (ook hoofdletterongevoelig, macOS) krijgen een hash."""
    seen: dict[str, list[str]] = {}
    for t in titles:
        seen.setdefault(safe_name(t).lower(), []).append(t)
    paths = {}
    for t in titles:
        base = safe_name(t)
        if len(seen[base.lower()]) > 1:
            base = f"{base}~{hashlib.sha1(t.encode()).hexdigest()[:6]}"
        first = base[0].lower()
        d = first if first.isascii() and first.isalnum() else "_"
        paths[t] = f"wiki/{d}/{base}.md"
    return paths


def read_prev_index(out: str) -> dict[str, dict]:
    p = os.path.join(out, "index.tsv")
    prev = {}
    if os.path.exists(p):
        with open(p, encoding="utf-8") as fh:
            header = fh.readline().rstrip("\n").split("\t")
            for line in fh:
                row = dict(zip(header, line.rstrip("\n").split("\t")))
                prev[row["titel"]] = row
    return prev


def build_pages(out: str, namespaces: list[int], limit: int | None, full: bool) -> dict:
    prev = {} if full else read_prev_index(out)
    pages = []  # (title, pageid, lastrevid, touched)
    for ns in namespaces:
        cont = {}
        while True:
            d = api({"action": "query", "generator": "allpages", "gapnamespace": ns,
                     "gapfilterredir": "nonredirects", "gaplimit": "max", "prop": "info", **cont})
            for p in d.get("query", {}).get("pages", []):
                pages.append((p["title"], p["pageid"], str(p.get("lastrevid", "")), p.get("touched", "")))
            if "continue" not in d or (limit and len(pages) >= limit):
                break
            cont = d["continue"]
    if limit:
        pages = pages[:limit]
    log(f"{len(pages)} pagina's in de wiki")
    titles = [p[0] for p in pages]
    paths = assign_paths(titles)

    todo = [p for p in pages if full or prev.get(p[0], {}).get("revisie") != p[2]
            or prev.get(p[0], {}).get("pad") != paths[p[0]]
            or not os.path.exists(os.path.join(out, paths[p[0]]))]
    log(f"{len(todo)} pagina's op te halen (nieuw of gewijzigd)")

    meta: dict[str, dict] = {t: dict(prev[t]) for t in titles if t in prev}
    done = 0
    for i in range(0, len(todo), 50):
        chunk = todo[i:i + 50]
        d = api({"action": "query", "pageids": "|".join(str(p[1]) for p in chunk), "prop": "revisions",
                 "rvprop": "content|ids|timestamp", "rvslots": "main"})
        for p in d.get("query", {}).get("pages", []):
            revs = p.get("revisions") or []
            title = p.get("title")
            if not revs or title not in paths:
                continue
            rev = revs[0]
            body, cats = clean_wikitext(rev["slots"]["main"].get("content", ""))
            path = paths[title]
            full_path = os.path.join(out, path)
            os.makedirs(os.path.dirname(full_path), exist_ok=True)
            url = WIKI + urllib.parse.quote(title.replace(" ", "_"), safe="/:'(),!")
            head = (f"# {title}\n\nBron: {url} (runescape.wiki, CC BY-NC-SA 3.0) · revisie {rev['revid']}"
                    f" · {rev['timestamp'][:10]}\n")
            if cats:
                head += "Categorieën: " + ", ".join(cats) + "\n"
            with open(full_path, "w", encoding="utf-8") as fh:
                fh.write(head + "\n" + body)
            meta[title] = {"titel": title, "pad": path, "revisie": str(rev["revid"]),
                           "datum": rev["timestamp"][:10], "categorieen": "; ".join(cats)}
        done += len(chunk)
        if done % 2000 < 50:
            log(f"  {done}/{len(todo)} opgehaald")

    # Verdwenen pagina's en verweesde bestanden opruimen.
    current = set(titles)
    removed = sorted(t for t in prev if t not in current)
    keep = {os.path.normpath(os.path.join(out, meta[t]["pad"])) for t in titles if t in meta}
    wdir = os.path.join(out, "wiki")
    if os.path.isdir(wdir):
        for root, _, files in os.walk(wdir):
            for f in files:
                fp = os.path.normpath(os.path.join(root, f))
                if fp not in keep:
                    os.remove(fp)

    header = ["titel", "pad", "revisie", "datum", "categorieen"]
    with open(os.path.join(out, "index.tsv"), "w", encoding="utf-8") as fh:
        fh.write("\t".join(header) + "\n")
        for t in sorted(meta):
            if t in current:
                fh.write("\t".join(str(meta[t].get(h, "")).replace("\t", " ") for h in header) + "\n")

    new = sorted(t for t, *_ in todo if t not in prev)
    changed = sorted(t for t, *_ in todo if t in prev)
    return {"totaal": len(pages), "nieuw": new, "gewijzigd": changed, "verdwenen": removed,
            "eerste_run": not prev}


# ---------------------------------------------------------------- rapport

README = """# RS3-kennisbank (data)

Automatisch gebouwd door `research/scripts/build_kennisbank.py` (workflow
`.github/workflows/kennisbank.yml`) uit runescape.wiki. Niet met de hand bewerken.
Inhoud: runescape.wiki, licentie CC BY-NC-SA 3.0; elke pagina noemt haar bron.

- `wiki/<letter>/<titel>.md`: elk artikel als opgeschoonde wikitekst (infobox-sjablonen blijven staan).
- `index.tsv`: titel, pad, revisie, datum, categorieën.
- `buckets/<tabel>.jsonl`: gestructureerde wiki-data (items, monsters, quests, winkels...), één JSON-object per regel. Velden per tabel: `buckets/_velden.json`.
- `CHANGES.md`: wat er bij de laatste run nieuw, gewijzigd of verdwenen is.

Zoeken (vanuit de repo, na `research/scripts/haal_kennisbank.sh`):

    grep -ril "war's grimoire" kennisbank/wiki | head
    grep -i "^War's Grimoire\\t" kennisbank/index.tsv
    grep -i '"War'"'"'s Grimoire"' kennisbank/buckets/*.jsonl | head
"""


def write_report(out: str, stand: str, pages: dict | None, buckets: list | None) -> None:
    lines = [f"# Wijzigingen kennisbank\n", f"Stand: {stand}\n"]
    if pages:
        lines.append(f"\nPagina's: {pages['totaal']} in totaal"
                     + (" (eerste volledige run)" if pages["eerste_run"] else "")
                     + f"; {len(pages['nieuw'])} nieuw, {len(pages['gewijzigd'])} gewijzigd,"
                       f" {len(pages['verdwenen'])} verdwenen.\n")
        if not pages["eerste_run"]:
            for label in ("nieuw", "gewijzigd", "verdwenen"):
                items = pages[label]
                if items:
                    lines.append(f"\n## {label.capitalize()} ({len(items)})\n\n")
                    lines += [f"- {t}\n" for t in items[:500]]
                    if len(items) > 500:
                        lines.append(f"- ... en nog {len(items) - 500}\n")
    if buckets:
        lines.append("\n## Bucket-tabellen\n\n| Tabel | Rijen | Velden |\n|---|---|---|\n")
        lines += [f"| {n} | {'FOUT' if r < 0 else r} | {f} |\n" for n, r, f in buckets]
    with open(os.path.join(out, "CHANGES.md"), "w", encoding="utf-8") as fh:
        fh.writelines(lines)
    with open(os.path.join(out, "README.md"), "w", encoding="utf-8") as fh:
        fh.write(README)
    with open(os.path.join(out, "STAND.json"), "w", encoding="utf-8") as fh:
        json.dump({"stand": stand,
                   "paginas": pages["totaal"] if pages else None,
                   "buckets": {n: r for n, r, _ in buckets} if buckets else None}, fh, indent=1)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True, help="map van de kennisbank (vorige stand mag er al staan)")
    ap.add_argument("--ns", default="0,10", help="namespaces, komma-gescheiden (standaard 0 = artikelen, 10 = sjablonen; veel tabellen zoals ringvoordelen staan in sjablonen)")
    ap.add_argument("--limit-pages", type=int, help="alleen de eerste N pagina's (proefrun)")
    ap.add_argument("--buckets", help="alleen deze Bucket-tabellen, komma-gescheiden")
    ap.add_argument("--skip-pages", action="store_true")
    ap.add_argument("--skip-buckets", action="store_true")
    ap.add_argument("--full", action="store_true", help="alles opnieuw ophalen, niet incrementeel")
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)
    stand = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    buckets = None if a.skip_buckets else build_buckets(a.out, a.buckets.split(",") if a.buckets else None)
    pages = None if a.skip_pages else build_pages(a.out, [int(x) for x in a.ns.split(",")], a.limit_pages, a.full)
    write_report(a.out, stand, pages, buckets)
    log("Klaar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
