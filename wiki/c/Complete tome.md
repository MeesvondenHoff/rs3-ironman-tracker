# Complete tome

Bron: https://runescape.wiki/w/Complete_tome (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37260488 · 2026-11-13

{{Infobox Item
|name = Complete tome
|image = 
|release = 30 March 2020
|update = Game Update: The New Skill Archaeology is here!
|members = Yes
|quest = No
|restriction = surface
|tradeable = No
|bankable = No
|equipable = No
|stackable = No
|disassembly = No
|actions = Read, Destroy
|value = 100
|alchable = No
|destroy = Your item will be destroyed permanently and it may not be reclaimable.
|kept = never
|examine = A tome containing ancient writings. This can be studied at your desk in the Archaeology Guild.
|weight = 0.453
|configname = arch_experience_book
|id = 49976
}}

A complete tome grants Archaeology experience based on level when studied at the desk upstairs in the Archaeology Guild. This book can be obtained rarely while excavating at excavation hotspots and material caches. It may also be obtained from ancient caskets. In addition, having at least tier 2 luck increases the chance of obtaining one.

Multiple tomes can be owned, but they cannot be stored in the bank. Temporary skill boost do not affect the experience given by a tome, as it is calculated using only the player's base Archaeology level.

==Formula==
The formula to determine the chance of receiving a complete tome was revealed during the 30 April 2020 Jagex data livestream. The effect of having at least tier 3 luck is unknown and has not been incorporated into the current formula.

:<math>\frac{L_{archaeology} + L_{excavation}}{250,000}</math>

{{JSCalculator}}
{{Calc use|Template:Complete tome chances calc}}
<pre class="jcConfig">
template = Complete tome chances calc
form = calcForm
result = calcResult
param = name|Player Name||hs|archaeologyLevel,28,1
param = archaeologyLevel|Archaeology Level|1|int|1-120
param = excavationLevel|Excavation hotspot Level|1|int|1-120
</pre>
{| class="wikitable"
!Experience
|-
|<span id="calcForm">Calculator failed to load.</span>
|-
!Result
|-
| align="center" |<span id="calcResult">Please submit the form</span>
|}

For example, a player with level 101 Archaeology excavating Culinarum debris, a level 100 excavation hotspot, would have a ~1/1,244 [201/250,000] chance of receiving a complete tome upon every successful material gathered or artefact discovered.

==Experience==

{{Complete tome XP}}

==Sources==
{{Drop sources|limit=500|hidenotes=true}}

==Net cost per tome==
The value of a tome can be calculated because they can indirectly be given from certain Archaeology collections. These collections always grant a tetracompass piece, meaning that each collection's total cost of materials and chronotes awarded in the table below can be used to calculate the value of a tome. Note that these values are as if the player completed the collection four times to acquire four tetracompass pieces and includes the creation cost of the tetracompass; one completed tetracompass awards 1.5 tomes on average.

{| class="wikitable sortable"
|+
!{{skill clickpic|archaeology}} Level
!Collection
!Net Cost per Tome
|-
|72
|Saradominist II
|{{Coins|floor((4 * ({{GEPrice|Chronotes|5202*2}} - {{GEPrice|Silver bar|1}} - {{GEPrice|Keramos|102}} - {{GEPrice|Sapphire|2}} - {{GEPrice|Everlight silvthril|122}} - {{GEPrice|White marble|36}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Third Age iron|30}} - {{GEPrice|Orthenglass|48}} - {{GEPrice|Goldrune|42}} - {{GEPrice|Samite silk|28}} - {{GEPrice|Bronze bar|1}} - {{GEPrice|Star of Saradomin|132}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|81
|Zamorakian II
|{{Coins|floor((4 * ({{GEPrice|Chronotes|5146*2}} - {{GEPrice|Chaotic brimstone|88}} - {{GEPrice|Animal furs|84}} - {{GEPrice|Goldrune|24}} - {{GEPrice|Orthenglass|26}} - {{GEPrice|Hellfire metal|56}} - {{GEPrice|Leather scraps|24}} - {{GEPrice|Vellum|10}} - {{GEPrice|Third Age iron|68}} - {{GEPrice|Ruby|1}} - {{GEPrice|Eye of Dagon|50}} - {{GEPrice|Samite silk|10}} - {{GEPrice|Cadmium red|88}} - {{GEPrice|White oak|36}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|83
|Green Gobbo Goodies I
|{{Coins|floor((4 * ({{GEPrice|Chronotes|3252*2}} - {{GEPrice|Leather scraps|26}} - {{GEPrice|Weapon poison (3)}} - {{GEPrice|Malachite green|42}} - {{GEPrice|Vellum|24}} - {{GEPrice|Vulcanised rubber|118}} - {{GEPrice|Yu'biusk clay|38}} - {{GEPrice|Samite silk|20}} - {{GEPrice|Warforged bronze|20}} - {{GEPrice|Mark of the Kyzaj|48}} - {{GEPrice|White oak|16}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|94
|Red Rum Relics I
|{{Coins|floor((4 * ({{GEPrice|Chronotes|2884*2}} - {{GEPrice|Vulcanised rubber|24}} - {{GEPrice|Animal furs|20}} - {{GEPrice|Yu'biusk clay|30}} - {{GEPrice|Warforged bronze|110}} - {{GEPrice|Mark of the Kyzaj|20}} - {{GEPrice|Malachite green|24}} - {{GEPrice|Fossilised bone|84}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|97
|Green Gobbo Goodies II
|{{Coins|floor((4 * ({{GEPrice|Chronotes|3758*2}} - {{GEPrice|Vulcanised rubber|44}} - {{GEPrice|Third Age iron|30}} - {{GEPrice|Goldrune|56}} - {{GEPrice|Yu'biusk clay|40}} - {{GEPrice|Warforged bronze|32}} - {{GEPrice|Samite silk|28}} - {{GEPrice|Mark of the Kyzaj|104}} - {{GEPrice|Malachite green|72}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|100
|Saradominist III
|{{Coins|floor((4 * ({{GEPrice|Chronotes|4548*2}} - {{GEPrice|White marble|30}} - {{GEPrice|Leather scraps|88}} - {{GEPrice|Keramos|68}} - {{GEPrice|Goldrune|48}} - {{GEPrice|Star of Saradomin|46}} - {{GEPrice|Clockwork|1}} - {{GEPrice|Third Age iron|52}} - {{GEPrice|Everlight silvthril|160}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|104
|Zamorakian III
|{{Coins|floor((4 * ({{GEPrice|Chronotes|6608*2}} - {{GEPrice|Leather scraps|60}} - {{GEPrice|Hellfire metal|262}} - {{GEPrice|Chaotic brimstone|60}} - {{GEPrice|Vellum|12}} - {{GEPrice|Third Age iron|110}} - {{GEPrice|Orthenglass|26}} - {{GEPrice|Eye of Dagon|74}} - {{GEPrice|Samite silk|12}} - {{GEPrice|Cadmium red|66}} - {{GEPrice|White oak|38}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|110
|Red Rum Relics II
|{{Coins|floor((4 * ({{GEPrice|Chronotes|3468*2}} - {{GEPrice|Leather scraps|42}} - {{GEPrice|Fossilised bone|46}} - {{GEPrice|Malachite green|22}} - {{GEPrice|Emerald|1}} - {{GEPrice|Third Age iron|26}} - {{GEPrice|Yu'biusk clay|42}} - {{GEPrice|Orthenglass|26}} - {{GEPrice|Warforged bronze|116}} - {{GEPrice|Mark of the Kyzaj|20}} - {{GEPrice|White oak|40}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|113
|Dragonkin VII
|{{Coins|floor((4 * ({{GEPrice|Chronotes|5772*2}} - {{GEPrice|Soapstone|30}} - {{GEPrice|Orthenglass|134}} - {{GEPrice|Carbon black|40}} - {{GEPrice|Orgone|62}} - {{GEPrice|Compass rose|66}} - {{GEPrice|Goldrune|128}} - {{GEPrice|Dragon metal|180}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|116
|Zamorakian IV
|{{Coins|floor((4 * ({{GEPrice|Chronotes|5434*2}} - {{GEPrice|Demonhide|44}} - {{GEPrice|Third Age iron|40}} - {{GEPrice|Orthenglass|34}} - {{GEPrice|Goldrune|90}} - {{GEPrice|Eye of Dagon|120}} - {{GEPrice|Chaotic brimstone|52}} - {{GEPrice|Hellfire metal|170}} - {{GEPrice|White oak|64}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|117
|Saradominist IV
|{{Coins|floor((4 * ({{GEPrice|Chronotes|7022*2}} - {{GEPrice|Cobalt blue|156}} - {{GEPrice|Vellum|108}} - {{GEPrice|Goldrune|50}} - {{GEPrice|Everlight silvthril|140}} - {{GEPrice|White marble|60}} - {{GEPrice|Samite silk|110}} - {{GEPrice|Star of Saradomin|50}} - {{GEPrice|White oak|110}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|119
|Green Gobbo Goodies III
|{{Coins|floor((4 * ({{GEPrice|Chronotes|6044*2}} - {{GEPrice|Fossilised bone|32}} - {{GEPrice|Malachite green|114}} - {{GEPrice|Soapstone|84}} - {{GEPrice|Third Age iron|68}} - {{GEPrice|Yu'biusk clay|110}} - {{GEPrice|Eye of Dagon|20}} - {{GEPrice|Warforged bronze|182}} - {{GEPrice|Star of Saradomin|20}} - {{GEPrice|White oak|42}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|-
|119
|Red Rum Relics III
|{{Coins|floor((4 * ({{GEPrice|Chronotes|4540*2}} - {{GEPrice|Vulcanised rubber|86}} - {{GEPrice|Animal furs|100}} - {{GEPrice|Third Age iron|44}} - {{GEPrice|Yu'biusk clay|116}} - {{GEPrice|Soapstone|44}} - {{GEPrice|Fossilised bone|82}} - {{GEPrice|Malachite green|44}}) - {{GEPrice|Tyrian purple|30}} - {{GEPrice|Malachite green|30}} - {{GEPrice|Cobalt blue|30}} - {{GEPrice|Cadmium red|30}} - {{GEPrice|Armadylean yellow|30}})/1.5)}}
|}

==Dialogue==
{{Hasdialogue|item}}

== Update history ==
{{UH|
* {{UL|type=hotfix|update=|date=1 April 2020}}
** The complete tome can no longer be banked, and banked books have been placed in the players' inventory.
* {{UL|type=update|update=Game Update: The New Skill Archaeology is here!|date=30 March 2020}}
** Added to game.
}}

==Trivia==
* Complete tomes could originally be banked, but in a hotfix on 1 April 2020, players received a message telling them that all existing books have been placed into their inventory: {{RSFont|Your Archaeology Complete tome have been removed from your bank and placed in your inventory to prevent saving them for greater experience later on.|color=green|shadow=no}}{{sic}}

{{Archaeology}}
{{Experience book}}
