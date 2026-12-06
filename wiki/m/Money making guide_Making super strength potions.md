# Money making guide/Making super strength potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_super_strength_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292989 · 2026-11-24

{{Mmgtable
|Activity = Making super strength potions
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Super strength (3)|4/3}}>{{GEP|Super strength (4)}}|3|4}}}}
|Image = {{Inventory|align=center|Super strength (3)|Super strength (4)|Super strength (3)|Super strength (3)|Super strength (3)|Kwuarm potion (unfinished)|Kwuarm potion (unfinished)|Kwuarm potion (unfinished)|Kwuarm potion (unfinished)|Kwuarm potion (unfinished)|Kwuarm potion (unfinished)|Kwuarm potion (unfinished)|Kwuarm potion (unfinished)|Kwuarm potion (unfinished)|||||||Limpwurt root|Limpwurt root|Limpwurt root|Limpwurt root|Limpwurt root|Limpwurt root|Limpwurt root|Limpwurt root|Limpwurt root}}
|Skill =
* {{mmgreq|Herblore|55}}
* {{mmgreq|Dungeoneering|49}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 125}}
|Input1 = Kwuarm potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Limpwurt root
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Super strength ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Details =
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps.

Super strength (3) sells for {{coins|{{GEP|Super strength (3)}}}} and super strength (4) sells for {{coins|{{GEP|Super strength (4)}}}}, so it is currently best to sell as super strength ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|Limpwurt root|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Limpwurt root|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Super strength ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Super strength ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Super strength ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).
}}
