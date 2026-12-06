# Money making guide/Making super attack potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_super_attack_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292985 · 2026-11-24

{{Mmgtable
|Activity = Making super attack potions
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Super attack (3)|4/3}}>{{GEP|Super attack (4)}}|3|4}}}}
|Image = {{Inventory|align=center|Super attack (3)|Super attack (4)|Super attack (3)|Super attack (3)|Super attack (3)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|||||||Eye of newt|Eye of newt|Eye of newt|Eye of newt|Eye of newt|Eye of newt|Eye of newt|Eye of newt|Eye of newt}}
|Skill =
* {{mmgreq|Herblore|45}}
* {{mmgreq|Dungeoneering|49}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 100}}
|Input1 = Irit potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Eye of newt
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Super attack ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Details =
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps.

Super attack (3) sells for {{coins|{{GEP|Super attack (3)}}}} and super attack (4) sells for {{coins|{{GEP|Super attack (4)}}}}, so it is currently best to sell as super attack ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|Eye of newt|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Eye of newt|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Super attack ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Super attack ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Super attack ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).
}}
