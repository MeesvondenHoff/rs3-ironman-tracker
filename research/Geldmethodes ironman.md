# Geldmethodes ironman (berekend)

Gegenereerd door `research/scripts/geldmethodes.py` op 2026-12-09, kennisbank: Stand: 2026-12-06 15:10 UTC.
**Niet met de hand bewerken**: pas `research/geldmethodes-config.json` aan en draai het script opnieuw.

## Hoe het rekent

- **Itemwaarde voor een ironman**: de hoogste van High Alchemy min een nature rune (372 coins uit een runewinkel), verkoop aan een winkel (30% van de itemwaarde) of munten zelf. Geen GE.
- **Monsters**: som van kans x gemiddeld aantal x itemwaarde per kill, maal kills per uur, min runes en food.
- **Kills per uur (geschat)**: 80% van het uur vechten, 400 schade per seconde en 6 s overhead per kill, maximaal 400 per uur. Multi-combat en AoE (Bursts) zitten er niet in, dus groepjes zwakke monsters scoren hier te laag. Zet je echte kills per uur onder `kph_override` in de config.
- **Runes (geschat)**: Smoke Burst: 2 death rune à 310 = 620 per cast; 300 casts per uur kosten runes (2000 aanvallen x 15%) = 186k per uur, voor elk monster gelijk.
- **Food (geschat)**: max hit x 50% x aanvallen per uur x 30% trefkans, 150 coins per 1000 LP.
- **Drop rates zonder getal** (Common, Rare enz.) krijgen een standaardkans; de kolom 'geschat' laat zien welk deel van de opbrengst daarop leunt.
- **Filter**: Slayer 50, monster-max-hit tot 2500, LP tot 60000; geen Dungeoneering-, minigame- of quest-only-monsters. Questeisen en gebiedseisen zijn niet gecontroleerd: kijk op de wikipagina.
- **Niet meegeteld**: Slayer-punten, XP, en de waarde van herbs, seeds, botten en charms voor je eigen skills (die staan wel in de kolom 'ook').
- 'In gids' = het monster komt voor in een wiki-geldgids. **Nee** betekent: zelf ontdekt, in geen enkele wiki-gids.

## Monsters (top 30, netto per uur)

| # | Monster | Cb | LP | Slayer | per kill | kills/u | bruto/u | netto/u | geschat | grootste opbrengst | ook | in gids |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [Enlightened Sotapanna](https://runescape.wiki/w/Enlightened_Sotapanna) | 105 | 15000 | 1 | 12k | 66 | 812k | **607k** | 0% | Reef relic (rare) 2k, Reef relic (common) 2k, Coins 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 2 | [Elite Sotapanna](https://runescape.wiki/w/Elite_Sotapanna) | 105 | 15000 | 1 | 11k | 66 | 698k | **482k** | 0% | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 3 | [Eastern mercenary](https://runescape.wiki/w/Eastern_mercenary) | 105 | 17000 | 1 | 11k | 59 | 675k | **459k** | 0% | Huge spiky rune salvage 5k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 4 | [Cloaked zealot](https://runescape.wiki/w/Cloaked_zealot) | 105 | 16000 | 1 | 11k | 63 | 661k | **446k** | 0% | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 5 | [Iorwerth scout](https://runescape.wiki/w/Iorwerth_scout) | 122 | 10000 | 1 | 6k | 93 | 595k | **387k** | 0% | Coins 3k, Huge plated rune salvage 2k, Large bladed rune salvage 1k | Attuned crystal armour seed, Attuned crystal weapon seed, Blue charm, Ciku seed | ja |
| 6 | [Iorwerth guard](https://runescape.wiki/w/Iorwerth_guard) | 122 | 10000 | 1 | 6k | 93 | 595k | **375k** | 0% | Coins 3k, Huge plated rune salvage 2k, Large bladed rune salvage 1k | Attuned crystal armour seed, Attuned crystal weapon seed, Blue charm, Ciku seed | **nee** |
| 7 | [Exiled Kalphite Queen](https://runescape.wiki/w/Exiled_Kalphite_Queen) | 356 | 50000 | 1 | 27k | 22 | 585k | **369k** | 0% | Large plated rune salvage 8k, Small spiky rune salvage 5k, Blood rune 2k | Blue charm, Ciku seed, Crimson charm, Dragon bones | **nee** |
| 8 | [Hanto sellsword](https://runescape.wiki/w/Hanto_sellsword) | 105 | 20000 | 1 | 11k | 51 | 549k | **327k** | 0% | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 9 | [Elite Sakadagami](https://runescape.wiki/w/Elite_Sakadagami) | 105 | 20000 | 1 | 11k | 51 | 541k | **324k** | 0% | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 10 | [Lava spider](https://runescape.wiki/w/Lava_spider) | 98 | 15000 | 1 | 8k | 66 | 533k | **311k** | 0% | Laboratory relic (rare) 2k, Laboratory relic (common) 2k, Laboratory relic (uncommon) 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 11 | [Kalphite Queen](https://runescape.wiki/w/Kalphite_Queen) (boss) | 333 | 40000 | 1 | 18k | 27 | 494k | **281k** | 0% | Large plated rune salvage 4k, Medium spiky rune salvage 4k, Dragon 2h sword 2k | Blue charm, Ciku seed, Crimson charm, Dragon bones | **nee** |
| 12 | [Mithril dragon](https://runescape.wiki/w/Mithril_dragon) | 112 | 17800 | 1 | 8k | 57 | 466k | **252k** | 0% | Large bladed rune salvage 3k, Large plated mithril salvage 2k, Chewed bones 2k | Blue charm, Chewed bones, Ciku seed, Crimson charm | ja |
| 13 | [Cadarn ranger](https://runescape.wiki/w/Cadarn_ranger) | 122 | 10000 | 1 | 5k | 93 | 455k | **249k** | 0% | Coins 3k, Small spiky rune salvage 1k, Magic logs 110 | Attuned crystal armour seed, Attuned crystal weapon seed, Blue charm, Ciku seed | **nee** |
| 14 | [Throwing muspah](https://runescape.wiki/w/Throwing_muspah) | 150 | 20000 | 1 | 9k | 51 | 447k | **248k** | 0% | Large plated rune salvage 2k, Coins 2k, Medium plated rune salvage 2k | Ciku seed, Dragon bones, Elder charm, Golden dragonfruit seed | **nee** |
| 15 | [Bladed muspah](https://runescape.wiki/w/Bladed_muspah) | 150 | 20000 | 1 | 9k | 51 | 443k | **244k** | 0% | Large plated rune salvage 2k, Coins 2k, Medium plated rune salvage 2k | Ciku seed, Dragon bones, Elder charm, Golden dragonfruit seed | **nee** |
| 16 | [Force muspah](https://runescape.wiki/w/Force_muspah) | 150 | 20000 | 1 | 9k | 51 | 443k | **244k** | 0% | Large plated rune salvage 2k, Coins 2k, Medium plated rune salvage 2k | Ciku seed, Dragon bones, Elder charm, Golden dragonfruit seed | **nee** |
| 17 | [Cadarn magus](https://runescape.wiki/w/Cadarn_magus) | 122 | 10000 | 1 | 5k | 93 | 419k | **214k** | 0% | Coins 3k, Battlestaff 720, Blood rune 232 | Attuned crystal armour seed, Attuned crystal weapon seed, Blue charm, Ciku seed | **nee** |
| 18 | [Laboratory slime](https://runescape.wiki/w/Laboratory_slime) | 90 | 20000 | 1 | 8k | 51 | 414k | **210k** | 0% | Laboratory relic (rare) 2k, Laboratory relic (common) 2k, Laboratory relic (uncommon) 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 19 | [Tormented demon](https://runescape.wiki/w/Tormented_demon) | 119 | 20000 | 1 | 8k | 51 | 401k | **197k** | 0% | Medium plated rune salvage 3k, Large plated rune salvage 1k, Tiny blunt rune salvage 626 | Avantoe seed, Blue charm, Cadantine seed, Ciku seed | ja |
| 20 | [Shadow nihil](https://runescape.wiki/w/Shadow_nihil) | 160 | 15000 | 1 | 6k | 66 | 404k | **197k** | 0% | Coins 3k, Onyx bolt tips 2k, Death rune 367 | Ciku seed, Dragon bones, Elder charm, Golden dragonfruit seed | **nee** |
| 21 | [Steel dragon](https://runescape.wiki/w/Steel_dragon) | 100 | 10000 | 1 | 4k | 93 | 375k | **176k** | 0% | Tiny spiky rune salvage 1k, Huge plated steel salvage 828, Fire battlestaff 558 | Blue charm, Ciku seed, Crimson charm, Dragon bones | ja |
| 22 | [Living rock patriarch](https://runescape.wiki/w/Living_rock_patriarch) (boss) | 95 | 25000 | 1 | 9k | 42 | 387k | **174k** | 0% | Blood rune 8k, Uncut diamond 480, Mud rune 300 | - | **nee** |
| 23 | [Renegade Menaphite soldier](https://runescape.wiki/w/Renegade_Menaphite_soldier) | 101 | 30000 | 1 | 10k | 36 | 357k | **148k** | 0% | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 24 | [Sea crocodile](https://runescape.wiki/w/Sea_crocodile) | 77 | 15500 | 1 | 5k | 64 | 347k | **136k** | 0% | Huge spiky rune salvage 3k, Relic of aminishi (rare) 750, Relic of aminishi (common) 590 | Blue charm, Ciku seed, Dragon bones, Gold charm | **nee** |
| 25 | [Ice nihil](https://runescape.wiki/w/Ice_nihil) | 160 | 20000 | 1 | 7k | 51 | 337k | **124k** | 0% | Coins 3k, Onyx bolt tips 2k, Law rune 446 | Ciku seed, Dragon bones, Elder charm, Golden dragonfruit seed | **nee** |
| 26 | [Smoke nihil](https://runescape.wiki/w/Smoke_nihil) | 160 | 20000 | 1 | 7k | 51 | 337k | **124k** | 0% | Coins 3k, Onyx bolt tips 2k, Law rune 446 | Ciku seed, Dragon bones, Elder charm, Golden dragonfruit seed | **nee** |
| 27 | [Revenant dragon](https://runescape.wiki/w/Revenant_dragon) | 126 | 10350 | 1 | 4k | 90 | 343k | **124k** | 0% | Ancient statuette 917, Dragon scimitar 621, Coins 542 | Bloodweed seed | **nee** |
| 28 | [Revenant demon](https://runescape.wiki/w/Revenant_demon) | 84 | 7500 | 1 | 3k | 116 | 330k | **120k** | 0% | Ancient statuette 750, Coins 445, Medium bladed rune salvage 246 | Bloodweed seed | **nee** |
| 29 | [Adamant dragon](https://runescape.wiki/w/Adamant_dragon) | 116 | 32812 | 1 | 10k | 33 | 327k | **111k** | 0% | Medium plated adamant salvage 6k, Medium bladed rune salvage 1k, Huge plated adamant salvage 752 | Blue charm, Ciku seed, Crimson charm, Dragon bones | ja |
| 30 | [Revenant icefiend](https://runescape.wiki/w/Revenant_icefiend) | 37 | 4050 | 1 | 2k | 179 | 302k | **102k** | 0% | Ancient statuette 500, Coins 268, Seren statuette 100 | Bloodweed seed | **nee** |

## Onzeker: meer dan 40% van de opbrengst leunt op drop rates zonder getal (top 10)

Deze monsters kunnen goud waard zijn, maar de wiki geeft alleen 'Common' of 'Rare'. Eerst zelf een uur testen.

| Monster | Cb | Slayer | netto/u | geschat | grootste opbrengst |
|---|---|---|---|---|---|
| Hellhound Hunter | 111 | 1 | 4.77m | 96% | Large blunt rune salvage 32k, Huge bladed rune salvage 21k, Chaos relic (rare) 4k |
| Hellhound Alpha | 113 | 1 | 2.98m | 96% | Large blunt rune salvage 32k, Huge bladed rune salvage 21k, Chaos relic (rare) 4k |

## Zelf ontdekt: monsters die in geen wiki-geldgids staan (top 15)

| Monster | Cb | Slayer | netto/u | grootste opbrengst |
|---|---|---|---|---|
| Enlightened Sotapanna | 105 | 1 | 607k | Reef relic (rare) 2k, Reef relic (common) 2k, Coins 2k |
| Elite Sotapanna | 105 | 1 | 482k | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k |
| Eastern mercenary | 105 | 1 | 459k | Huge spiky rune salvage 5k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k |
| Cloaked zealot | 105 | 1 | 446k | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k |
| Iorwerth guard | 122 | 1 | 375k | Coins 3k, Huge plated rune salvage 2k, Large bladed rune salvage 1k |
| Exiled Kalphite Queen | 356 | 1 | 369k | Large plated rune salvage 8k, Small spiky rune salvage 5k, Blood rune 2k |
| Hanto sellsword | 105 | 1 | 327k | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k |
| Elite Sakadagami | 105 | 1 | 324k | Huge spiky rune salvage 3k, Relic of aminishi (rare) 2k, Relic of aminishi (common) 2k |
| Lava spider | 98 | 1 | 311k | Laboratory relic (rare) 2k, Laboratory relic (common) 2k, Laboratory relic (uncommon) 2k |
| Kalphite Queen | 333 | 1 | 281k | Large plated rune salvage 4k, Medium spiky rune salvage 4k, Dragon 2h sword 2k |
| Cadarn ranger | 122 | 1 | 249k | Coins 3k, Small spiky rune salvage 1k, Magic logs 110 |
| Throwing muspah | 150 | 1 | 248k | Large plated rune salvage 2k, Coins 2k, Medium plated rune salvage 2k |
| Bladed muspah | 150 | 1 | 244k | Large plated rune salvage 2k, Coins 2k, Medium plated rune salvage 2k |
| Force muspah | 150 | 1 | 244k | Large plated rune salvage 2k, Coins 2k, Medium plated rune salvage 2k |
| Cadarn magus | 122 | 1 | 214k | Coins 3k, Battlestaff 720, Blood rune 232 |

Weggefilterd omdat de wikipagina ze in een minigame, boss-gevecht of tijdelijke plek zet (lijst `uitsluiten_als_intro_noemt` in de config):

- *Boss minions*: Anima eruption, Baby Dinosaur Skeleton, Balfrug Kreeyath, Black hand, Bladed spider, Blightbound lasher, Bolstered Glacyte, Bree, Capsarius, Chainwarden mage akh, Chaos Demon, Charger …
- *Castle Wars*: Jubbly bird, Skogre, Zogre
- *Christmas*: Jeff, Kraka, Snowverload, Stag
- *Daemonheim*: Adept deathslinger, Adept skinweaver, Adept stormbringer, Brave deathslinger, Cave slime, Cub stormbringer, Cub worldbearer, Keen deathslinger, Keen skinweaver, Keen stormbringer, Little worldbearer, Naabe skinweaver …
- *Dominion Tower*: Count Draynor, Dominion wizard, Evil Chicken
- *Dungeoneering*: Adept bloodrager, Adept hoardstalker, Adept worldbearer, Animated book, Brah bloodrager, Brah deathslinger, Brah hoardstalker, Brah skinweaver, Brah stormbringer, Brah worldbearer, Brave bloodrager, Brave hoardstalker …
- *Fight Cave*: Tok-Xil, TzHaar-Xil, TzekHaar-Yt-Mejkot
- *Fight Caves*: TzHaar-Hur
- *Fight Kiln*: TzHaar-Ket, TzekHaar-Jad, Volatile TzekHaar-Hur
- *Halloween*: Holy Defender, Infernal Invader, Skeleton ranger
- *Pest Control*: Spinner
- *Shattered Worlds*: Treasure goebie
- *Soul Wars*: Crawling hand
- *TokHaar*: Ice strykewyrm, TzHaar-Mej, TzekHaar-Tok-Xil, Unbreakable TzekHaar-Ket
- *TzekHaar Front*: Fatal TzekHaar-Yt-HurKot, Igneous TzekHaar-Hur, Igneous TzekHaar-Mej, Igneous TzekHaar-Xil, TzekHaar-Xil
- *Uncharted Isles*: Armoured zombie, Crassian scout, Crassian warrior, Death Lotus rogue, Eastern soldier, Gu ronin, Pekin, Seasinger priestess, Tormented soul
- *Zamorak, Lord of Chaos*: Dark wizard master
- *boss fight*: Chaos witch channeler, Cywir Alpha, Devoured mage, Devoured ranger, Ghost healer, Shadow clone, Shadowsands feline akh, Skeletal juggernaut
- *during the quest*: Angry bear, Angry giant rat, Angry goblin, Angry unicorn, Bandit looter, Black unicorn, Celestial dragon, Experiment, Fenris wolf, Flight Kilisa, Freygerd, Goblin statue …
- *minion*: Fred
- *summoned by*: Animated Steel Armour, Armoured phantom, Black Knight champion, Blood amalgamation, Bork, Champion of Infernus, Durable Jellyfish, Enduring glacyte, Explosive scarab akh, Hellhound Hunter (summoned), Ice amalgamation, Image of Hati …

## Speciale opkopers (winkels die meer betalen dan alchen of een general store)

Deze NPC's kopen een item voor meer dan 40% van de itemwaarde en meer dan High Alchemy min een nature rune. Opkopers zonder quest- of achievement-eis tellen al mee in de berekeningen hierboven; die met zo'n eis niet, omdat niet bekend is of je die hebt. Sommige opkopers betalen een vast deel van de marktprijs; dat bedrag is een momentopname van de kennisbank.

| Item | Opkoper | Plek | Prijs | anders (alch/winkel) | eis |
|---|---|---|---|---|---|
| Ancient statuette | Mandrith | Wilderness | 5.00m | 3.00m | - |
| Blast fusion hammer | Blast Furnace Foreman | Keldagrim | 1.00m | 0 | While Guthix Sleeps |
| Seren statuette | Mandrith | Wilderness | 1.00m | 600k | - |
| Armadyl statuette | Mandrith | Wilderness | 750k | 450k | - |
| Zamorak statuette | Mandrith | Wilderness | 500k | 300k | - |
| Saradomin statuette | Mandrith | Wilderness | 400k | 240k | - |
| Bandos statuette | Mandrith | Wilderness | 300k | 180k | - |
| Ruby chalice | Mandrith | Wilderness | 250k | 150k | - |
| Guthixian brazier | Mandrith | Wilderness | 200k | 120k | - |
| Armadyl totem | Mandrith | Wilderness | 150k | 90k | - |
| Zamorak medallion | Mandrith | Wilderness | 100k | 60k | - |
| Antique painting | Darren Lightfinger | Thieves' Guild | 38k | 3 | - |
| Collectors coin | Darren Lightfinger | Thieves' Guild | 38k | 3 | - |
| Shiny amulet | Darren Lightfinger | Thieves' Guild | 38k | 3 | - |
| Shiny bracelet | Darren Lightfinger | Thieves' Guild | 38k | 3 | - |
| Shiny gem | Darren Lightfinger | Thieves' Guild | 38k | 3 | - |
| Shiny necklace | Darren Lightfinger | Thieves' Guild | 38k | 3 | - |
| Shiny ring | Darren Lightfinger | Thieves' Guild | 38k | 3 | - |
| Shiny tiara | Darren Lightfinger | Thieves' Guild | 38k | 3 | - |
| Saradomin carving | Mandrith | Wilderness | 75k | 45k | - |
| Tall box hedge (bagged) | Garden Centre | Falador Park | 30k | 0 | - |
| Bandos scrimshaw | Mandrith | Wilderness | 50k | 30k | - |
| Saradomin amphora | Mandrith | Wilderness | 40k | 24k | - |
| Tall fancy hedge (bagged) | Garden Centre | Falador Park | 15k | 0 | - |
| Jewelled diamond statuette | Simon Templeton | Agility Pyramid | 12k | 9 | - |
| Ancient psaltery bridge | Mandrith | Wilderness | 30k | 18k | - |
| Bronzed dragon claw | Mandrith | Wilderness | 20k | 12k | - |
| Fancy hedge (bagged) | Garden Centre | Falador Park | 8k | 0 | - |
| Jewelled golden statuette | Simon Templeton | Agility Pyramid | 8k | 9 | - |
| Black prism | Yanni Salika | Shilo Village | 5k | 0 | - |
| Small box hedge (bagged) | Garden Centre | Falador Park | 4k | 0 | - |
| Third age carafe | Mandrith | Wilderness | 10k | 6k | - |
| Special mahogany log | Plank maker | Rimmington | 4k | 30 | - |
| Broken statue headdress | Mandrith | Wilderness | 5k | 3k | - |
| Granite (5kg) | Aligra Nite | Desert Quarry | 2k | 0 | Elite Desert achievements |
| Curved bone | Barlak | Dorgesh-Kaan | 2k | 0 | Construction 30 |
| Old tooth | Tooth Fairy | Fairy Resistance Hideout, later Zanaris throne room | 2k | 0 | A Fairy Tale III - Battle at Ork's Rift |
| Suqah tooth | Tooth Fairy | Fairy Resistance Hideout, later Zanaris throne room | 2k | 6 | A Fairy Tale III - Battle at Ork's Rift |
| Special teak log | Plank maker | Rimmington | 1k | 18 | - |
| Golden statuette | Simon Templeton | Agility Pyramid | 1k | 9 | - |
| Granite (2kg) | Aligra Nite | Desert Quarry | 1k | 0 | Elite Desert achievements |
| Diamond demon statuette | Xenia | Lumbridge cemetery | 1k | 0 | - |
| Beads of the dead | Yanni Salika | Shilo Village | 1k | 0 | - |
| Long bone | Barlak | Dorgesh-Kaan | 1k | 1 | Construction 30 |
| Golden scarab | Simon Templeton | Agility Pyramid | 1k | 9 | - |
| Gold seal | Simon Templeton | Agility Pyramid | 750 | 9 | - |
| Limestone | Meredith | Arandar mining site | 738 | 3 | easy Tirannwn achievements |
| Snail shell | Barlak | Dorgesh-Kaan | 600 | 0 | - |
| Ruby demon statuette | Xenia | Lumbridge cemetery | 500 | 0 | - |
| Locating crystal | Yanni Salika | Shilo Village | 500 | 0 | - |
| Granite (500g) | Aligra Nite | Desert Quarry | 418 | 0 | Elite Desert achievements |
| Emerald demon statuette | Xenia | Lumbridge cemetery | 400 | 0 | - |
| Sapphire demon statuette | Xenia | Lumbridge cemetery | 300 | 0 | - |
| Perfect shell | Barlak | Dorgesh-Kaan | 600 | 300 | - |
| Perfect snail shell | Barlak | Dorgesh-Kaan | 600 | 300 | - |
| Tortoise shell | Barlak | Dorgesh-Kaan | 600 | 300 | - |
| Trousers (blue) | Agmundi Quality Clothes | Keldagrim | 292 | 0 | - |
| Trousers (lilac) | Agmundi Quality Clothes | Keldagrim | 273 | 0 | - |
| Woven top (blue) | Agmundi Quality Clothes | Keldagrim | 253 | 0 | - |
| Shirt (lilac) | Agmundi Quality Clothes | Keldagrim | 243 | 0 | - |

## Evenementen zonder gevecht

Waarde per actie uit de droptabel (ironman-kansen); het aantal acties per keer is een schatting.

| Bron | per actie | per keer | uitleg |
|---|---|---|---|
| [Scarabs platstampen in Menaphos](https://runescape.wiki/w/Corrupted_Scarab_(Menaphos)) | 1,214 | **97k** (80 acties) | Event van 5 minuten per wereld, elke 60-120 min, bij de Shifting Tombs-ingangen, de sandstone-mijn in het Worker district en bij de Sophanem Slayer Dungeon. Elke stamp kost ~1/16 van je LP; de wiki noemt 70-90 stamps per event. Coins nemen niet af per dag, alleen XP en reputatie. |

## Pickpocketen (Thieving 81, 1300 pogingen per uur geschat)

| # | NPC | Thieving | per poging | per uur | grootste opbrengst |
|---|---|---|---|---|---|
| 1 | Hero | 80 | 233 | **303k** | Coins 205, Death rune 12, Diamond 6 |
| 2 | Paladin | 70 | 164 | **213k** | Chaos rune 84, Coins 80, Court summons 0 |
| 3 | Gnome woman | 75 | 80 | **104k** | Coins 73, Gold stone spirit 3, Fire orb 1 |
| 4 | Rogue | 32 | 49 | **63k** | Wilderness hilt 32, Adrenaline crystal 14, Fremennik equipment patch 2 |
| 5 | Al Kharid warrior | 25 | 48 | **62k** | Coins 48, Court summons 0, Flame fragment (warrior) 0 |
| 6 | Warrior woman | 25 | 48 | **62k** | Coins 48, Flame fragment (warrior) 0 |
| 7 | Brigand | 45 | 40 | **52k** | Coins 40 |
| 8 | Farmer | 10 | 21 | **27k** | Coins 10, Yanillian seed 4, Hammerstone seed 1 |

## Skilling A: zonder eigen grondstoffen (alleen winkels of niets)

Wiki-geldgidsen herrekend naar ironman-waarde, alleen waar je de levels voor hebt. Grondstoffen tegen winkelprijs. Is de winkelvoorraad (alle winkels samen, bouwt in 7 dagen op) te klein voor een uur, dan staat er een weekbedrag. Terugkerende methodes zijn per keer.

| # | Methode | per uur | eigen grondstof | questeisen |
|---|---|---|---|---|
| 1 | [Making Stone wall segments](https://runescape.wiki/w/Money_making_guide/Making_stone_wall_segments) | **448k**/u, winkelvoorraad op na 2.1 u per week | - | - |
| 2 | [Picking cabbages](https://runescape.wiki/w/Money_making_guide/Picking_cabbages) | **110k**/u | - | - |
| 3 | [Collecting memory shards](https://runescape.wiki/w/Money_making_guide/Collecting_memory_shards) | **85k**/u | - | - |
| 4 | [Making wooden frames (from logs) in Fort Forinthry](https://runescape.wiki/w/Money_making_guide/Constructing_frames_from_logs_at_Fort_Forinthry) | **1k** per week (winkelvoorraad op na 1 min) | - | - |
| 5 | [Excavating Castra debris](https://runescape.wiki/w/Money_making_guide/Excavating_Castra_debris) | **41k**/u | - | - |
| 6 | [Stealing from Vegetable Stalls](https://runescape.wiki/w/Money_making_guide/Stealing_from_vegetable_stalls) | **29k**/u | - | - |
| 7 | [Excavating Venator remains](https://runescape.wiki/w/Money_making_guide/Excavating_Venator_remains) | **28k**/u | - | - |
| 8 | [Claiming all daily area task rewards (per keer)](https://runescape.wiki/w/Money_making_guide/Claiming_all_daily_area_task_rewards) | **27k**/u | - | - |
| 9 | [Excavating material cache (Third Age iron)](https://runescape.wiki/w/Money_making_guide/Excavating_material_cache_(Third_Age_iron)) | **21k**/u | - | - |
| 10 | [Mining adamantite ore](https://runescape.wiki/w/Money_making_guide/Mining_adamantite_ore) | **20k**/u | - | - |
| 11 | [Mining mithril ore](https://runescape.wiki/w/Money_making_guide/Mining_mithril_ore) | **15k**/u | - | - |
| 12 | [Mining limestone and crafting into limestone bricks](https://runescape.wiki/w/Money_making_guide/Mining_limestone_and_crafting_into_limestone_bricks) | **5k**/u | - | Rag and Bone Man/Wish list |
| 13 | [Picking potatoes](https://runescape.wiki/w/Money_making_guide/Picking_potatoes) | **3k**/u | - | - |
| 14 | [Stealing cave goblin wire](https://runescape.wiki/w/Money_making_guide/Stealing_cave_goblin_wire) | **2k**/u | - | Death to the Dorgeshuun |
| 15 | [Collecting honeycomb](https://runescape.wiki/w/Money_making_guide/Collecting_honeycomb) | **1k**/u | - | - |
| 16 | [Shearing sheep](https://runescape.wiki/w/Money_making_guide/Shearing_sheep) | **1k**/u | - | - |
| 17 | [Shearing sheep and spinning balls of wool](https://runescape.wiki/w/Money_making_guide/Shear_Sheep_To_Balls_Of_Wool) | **672**/u | - | - |
| 18 | [Collecting limpwurt roots](https://runescape.wiki/w/Money_making_guide/Collecting_limpwurt_roots) | **580**/u | - | - |
| 19 | [Cutting logs](https://runescape.wiki/w/Money_making_guide/Cutting_logs) | **550**/u | - | - |
| 20 | [Picking up eggs at Fred's Farm](https://runescape.wiki/w/Money_making_guide/Picking_up_eggs_at_Fred's_Farm) | **450**/u | - | - |

## Skilling B: waarde toevoegen aan grondstoffen die je zelf verzamelt

Hier telt de eigen grondstof tegen zijn eigen ironman-waarde: het bedrag is wat het verwerken **extra** oplevert bovenop gewoon alchen of verkopen, als je de grondstof al hebt. Het verzamelen kost apart tijd.

| # | Methode | per uur | eigen grondstof | questeisen |
|---|---|---|---|---|
| 1 | [Crafting earth battlestaves](https://runescape.wiki/w/Money_making_guide/Crafting_battlestaves) | **463k** per week (winkelvoorraad op na 6 min) | Earth orb | - |
| 2 | [Opening muddy chests in free-to-play worlds](https://runescape.wiki/w/Money_making_guide/Opening_muddy_chests) | **3.36m**/u | Muddy key | - |
| 3 | [Opening muddy chests without a Beast of Burden](https://runescape.wiki/w/Money_making_guide/Opening_muddy_chests) | **2.49m**/u | Muddy key | - |
| 4 | [Making mahogany planks in Fort Forinthry](https://runescape.wiki/w/Money_making_guide/Making_planks_in_Fort_Forinthry) | **1.28m**/u | Mahogany logs | New Foundations |
| 5 | [Turning extra fine sand into blessed sand](https://runescape.wiki/w/Money_making_guide/Blessing_extra_fine_sand) | **336k**/u | Extra fine sand | - |
| 6 | [Making acadia planks in Fort Forinthry](https://runescape.wiki/w/Money_making_guide/Making_planks_in_Fort_Forinthry) | **312k**/u | Acadia logs | New Foundations |
| 7 | [Stringing maple longbows](https://runescape.wiki/w/Money_making_guide/Stringing_maple_longbows) | **291k**/u | Maple longbow (unstrung) | - |
| 8 | [Making maple frames (from logs) in Fort Forinthry](https://runescape.wiki/w/Money_making_guide/Constructing_frames_from_logs_at_Fort_Forinthry) | **279k**/u | Maple logs | - |
| 9 | [Making teak frames (from logs) in Fort Forinthry](https://runescape.wiki/w/Money_making_guide/Constructing_frames_from_logs_at_Fort_Forinthry) | **266k**/u | Teak logs | - |
| 10 | [Making mahogany frames (from logs) in Fort Forinthry](https://runescape.wiki/w/Money_making_guide/Constructing_frames_from_logs_at_Fort_Forinthry) | **258k**/u | Mahogany logs | - |
| 11 | [Making acadia frames (from logs) in Fort Forinthry](https://runescape.wiki/w/Money_making_guide/Constructing_frames_from_logs_at_Fort_Forinthry) | **243k**/u | Acadia logs | - |
| 12 | [Fletching arrow shafts](https://runescape.wiki/w/Money_making_guide/Fletching_arrow_shafts) | **206k**/u | Maple logs | - |
| 13 | [Smithing rune arrowheads](https://runescape.wiki/w/Money_making_guide/Smithing_rune_arrowheads) | **191k**/u | Rune bar | - |
| 14 | [Cutting jade](https://runescape.wiki/w/Money_making_guide/Cutting_jade) | **181k**/u | Uncut jade | - |
| 15 | [Making oak planks in Fort Forinthry](https://runescape.wiki/w/Money_making_guide/Making_planks_in_Fort_Forinthry) | **172k**/u | Oak logs | New Foundations |

## Bijna binnen bereik (één skill hooguit 10 levels te laag)

| Methode | ironman/u | eigen grondstof | mist |
|---|---|---|---|
| Crafting Royal dragonhide bodies | 19.86m | Royal dragon leather | Crafting 65 |
| Crafting fire battlestaves | 4.59m | Fire orb | Crafting 62 |
| Making yew planks in Fort Forinthry | 1.20m | Yew logs | Construction 70 |
| Making yew frames (from logs) in Fort Forinthry | 210k | Yew logs | Construction 70 |
| Making super antipoisons | 164k | Botanist's amulet (new), Irit potion (unfinished) | Herblore 48 |
| Making super attack potions | 101k | Botanist's amulet (new), Irit potion (unfinished) | Herblore 45 |
| Crafting infernal urns (no rune) | 87k | Soft clay | Crafting 62 |
| Cleaning Grimy irit | 60k | Grimy irit | Herblore 48 |
| Stringing maple shortbows | 56k | Maple shortbow (unstrung) | Fletching 50 |
| Excavating material cache (cadmium red) | 15k | - | Archaeology 24 |
