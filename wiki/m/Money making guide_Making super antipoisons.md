# Money making guide/Making super antipoisons

Bron: https://runescape.wiki/w/Money_making_guide/Making_super_antipoisons (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292993 · 2026-11-24
Categorieën: MMG/Skilling

{{Mmgtable
|Activity = Making super antipoisons
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Super antipoison (3)|4/3}}>{{GEP|Super antipoison (4)}}|3|4}}}}
|Image = {{Inventory|align=center|Super antipoison (3)|Super antipoison (4)|Super antipoison (3)|Super antipoison (3)|Super antipoison (3)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|Irit potion (unfinished)|||||||Unicorn horn dust|Unicorn horn dust|Unicorn horn dust|Unicorn horn dust|Unicorn horn dust|Unicorn horn dust|Unicorn horn dust|Unicorn horn dust|Unicorn horn dust}}
|Skill =
* {{mmgreq|Herblore|48}}
* {{mmgreq|Dungeoneering|49}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 106.3}}
|Input1 = Irit potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Unicorn horn dust
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Super antipoison ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Details =
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps.

Super antipoison (3) sells for {{coins|{{GEP|Super antipoison (3)}}}} and super antipoison (4) sells for {{coins|{{GEP|Super antipoison (4)}}}}, so it is currently best to sell as super antipoison ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|Unicorn horn dust|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Unicorn horn dust|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Super antipoison ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Super antipoison ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Super antipoison ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).

The varanusaur envenomed perk also gives a 10% chance to make 4 doses instead of 3 doses when mixing these potions.
}}
