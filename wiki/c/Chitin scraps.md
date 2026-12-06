# Chitin scraps

Bron: https://runescape.wiki/w/Chitin_scraps (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37248917 · 2026-11-13

{{otheruses|def=no|other uses|Scrap}}
{{Infobox Item
|name = Chitin scraps
|image = 
|release = 14 January 2013
|update = The Kalphite King
|members = Yes
|quest = No
|tradeable = Yes
|equipable = No
|stackable = Yes
|disassembly = Yes
|value = 100
|destroy = Drop
|kept = reclaimable
|exchange = gemw
|examine = Broken-down kalphite chitin, which can be used to repair Drygore weapons.
|weight = 0
|configname = kk_repair
|id = 26578
}}

Chitin scraps are used to repair drygore weaponry, and may be obtained by using a damaged chitin on an anvil, awarding 10 Smithing experience per damaged chitin. Each damaged chitin gives 21-46 chitin scraps depending on the player's Smithing level. More than 46 scraps can be obtained if the Smithing level is boosted higher. For example, at level 105, the player receives additional 3 scraps for 43 total. Damaged chitin is obtained as a 100% drop from all exiled kalphites except exiled kalphite workers.

100 scraps repair 1% of a mainhand weapon; thus 10,000 scraps are needed to repair the weapon at 0%. 50 scraps repair 1% of an off-hand weapon; thus 5,000 scraps are needed to repair the weapon at 0%. Alternatively, drygore weapons can be repaired for coins by Bob in Lumbridge or at the armour stand of a player-owned house.

When comparing using chitin scraps to repairing at an armour stand, the Smithing level at which the cost is equal is {{#ifexpr: {{#vardefineecho:lv|{{#expr: ((1 - {{GEP|Chitin scraps|10000}}/3000000)/0.005) round 1}}}} > 105 | beyond the armour stand's price reduction cap of level 105 | {{#var:lv}} }}. Thus, {{#ifexpr: {{#var:lv}} <= 105|using chitin is cheaper for level {{#expr:floor({{#var:lv}})}} Smithing and lower, and using an armour stand is cheaper for level {{#expr:ceil({{#var:lv}})}} Smithing and higher.|it is cheaper to repair drygore weaponry with chitin.}}

Chitin scraps can be smithed at any Burial Anvil, including the ones in the Artisans' Workshop. Due to the close proximity to the nearby bank chest, this is the fastest way to break down multiple inventories of damaged chitins.

==Calculator==
{{Calculator:Chitin}}

==Item sources==
{{Drop sources}}

==Disassembly==
{{Disassembly
|level=1
|category=default
}}

==Update history==
{{UH|
* {{UL|type=update|update=The Kalphite King|date=14 January 2013}}
** Added to game.
}}
