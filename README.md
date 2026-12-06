# RS3-kennisbank (data)

Automatisch gebouwd door `research/scripts/build_kennisbank.py` (workflow
`.github/workflows/kennisbank.yml`) uit runescape.wiki. Niet met de hand bewerken.
Inhoud: runescape.wiki, licentie CC BY-NC-SA 3.0; elke pagina noemt haar bron.

- `wiki/<letter>/<titel>.md`: elk artikel als opgeschoonde wikitekst (infobox-sjablonen blijven staan).
- `index.tsv`: titel, pad, revisie, datum, categorieën.
- `buckets/<tabel>.jsonl`: gestructureerde wiki-data (items, monsters, quests, winkels...), één JSON-object per regel. Velden per tabel: `buckets/_velden.json`.
- `CHANGES.md`: wat er bij de laatste run nieuw, gewijzigd of verdwenen is.

Zoeken (vanuit de repo, na `research/scripts/haal_kennisbank.sh`):

    grep -ril "war's grimoire" kennisbank/wiki | head
    grep -i "^War's Grimoire\t" kennisbank/index.tsv
    grep -i '"War'"'"'s Grimoire"' kennisbank/buckets/*.jsonl | head
