# Money making guide/Making prayer potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_prayer_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292975 · 2026-11-24
Categorieën: MMG/Skilling

{{Mmgtable
|Activity = Making prayer potions
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Prayer potion (3)|4/3}}>{{GEP|Prayer potion (4)}}|3|4}}}}
|Image = {{Inventory|align=center|Prayer potion (3)|Prayer potion (4)|Prayer potion (3)|Prayer potion (3)|Prayer potion (3)|Ranarr potion (unfinished)|Ranarr potion (unfinished)|Ranarr potion (unfinished)|Ranarr potion (unfinished)|Ranarr potion (unfinished)|Ranarr potion (unfinished)|Ranarr potion (unfinished)|Ranarr potion (unfinished)|Ranarr potion (unfinished)|||||||Snape grass|Snape grass|Snape grass|Snape grass|Snape grass|Snape grass|Snape grass|Snape grass|Snape grass}}
|Skill =
* {{mmgreq|Herblore|38}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 87.5}}
|Input1 = Ranarr potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Snape grass
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Prayer potion ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Details =
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps.

Prayer potion (3) sells for {{coins|{{GEP|Prayer potion (3)}}}} and Prayer potion (4) sells for {{coins|{{GEP|Prayer potion (4)}}}}, so it is currently best to sell as Prayer potion ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|Snape grass|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Snape grass|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Prayer potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Prayer potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Prayer potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).
}}
