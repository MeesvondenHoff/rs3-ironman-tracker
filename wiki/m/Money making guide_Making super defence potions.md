# Money making guide/Making super defence potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_super_defence_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292986 · 2026-11-24
Categorieën: MMG/Skilling

{{Mmgtable
|Activity = Making super defence potions
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Super defence (3)|4/3}}>{{GEP|Super defence (4)}}|3|4}}}}
|Image = {{Inventory|align=center|Super defence (3)|Super defence (4)|Super defence (3)|Super defence (3)|Super defence (3)|Cadantine potion (unfinished)|Cadantine potion (unfinished)|Cadantine potion (unfinished)|Cadantine potion (unfinished)|Cadantine potion (unfinished)|Cadantine potion (unfinished)|Cadantine potion (unfinished)|Cadantine potion (unfinished)|Cadantine potion (unfinished)|||||||White berries|White berries|White berries|White berries|White berries|White berries|White berries|White berries|White berries}}
|Skill =
* {{mmgreq|Herblore|66}}
* {{mmgreq|Dungeoneering|49}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 150}}
|Input1 = Cadantine potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = White berries
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Super defence ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Details =
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps.

Super defence (3) sells for {{coins|{{GEP|Super defence (3)}}}} and super defence (4) sells for {{coins|{{GEP|Super defence (4)}}}}, so it is currently best to sell as super defence ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|White berries|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|White berries|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Super defence ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Super defence ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Super defence ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).
}}
