# Money making guide/Making Saradomin brews

Bron: https://runescape.wiki/w/Money_making_guide/Making_Saradomin_brews (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37293032 · 2026-11-24
Categorieën: MMG/Skilling

{{Mmgtable
|Activity = Making Saradomin brews
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Saradomin brew (3)|4/3}}>{{GEP|Saradomin brew (4)}}|3|4}}}}
|Image = {{Inventory|align=center|Saradomin brew (3)|Saradomin brew (4)|Saradomin brew (3)|Saradomin brew (3)|Saradomin brew (3)|Toadflax potion (unfinished)|Toadflax potion (unfinished)|Toadflax potion (unfinished)|Toadflax potion (unfinished)|Toadflax potion (unfinished)|Toadflax potion (unfinished)|Toadflax potion (unfinished)|Toadflax potion (unfinished)|Toadflax potion (unfinished)||||||Crushed nest|Crushed nest|Crushed nest|Crushed nest|Crushed nest|Crushed nest|Crushed nest|Crushed nest|Crushed nest}}
|Skill =
* {{mmgreq|Herblore|81}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 180}}
|Input1 = Toadflax potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Crushed nest
|Input2num = {{#expr:{{#var:rate}} * (1 - (0.10 + 0.05)) }}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Saradomin brew ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}}* (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Details =
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps.

Saradomin brew (3) sells for {{coins|{{GEP|Saradomin brew (3)}}}} and Saradomin brew (4) sells for {{coins|{{GEP|Saradomin brew (4)}}}}, so it is currently best to sell as Saradomin brew ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|Crushed nest|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Crushed nest|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Saradomin brew ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Saradomin brew ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Saradomin brew ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).
}}
