# Money making guide/Making runecrafting potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_runecrafting_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292976 · 2026-11-24
Categorieën: MMG/Skilling

{{MMGWarning|Very low trading volumes}}
{{Mmgtable
|Activity = Making runecrafting potions
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Runecrafting potion (3)|4/3}}>{{GEP|Runecrafting potion (4)}}|3|4}}}}
|Image = {{Inventory|align=center|Runecrafting potion (3)|Runecrafting potion (4)|Runecrafting potion (3)|Runecrafting potion (3)|Runecrafting potion (3)|Wergali potion (unfinished)|Wergali potion (unfinished)|Wergali potion (unfinished)|Wergali potion (unfinished)|Wergali potion (unfinished)|Wergali potion (unfinished)|Wergali potion (unfinished)|Wergali potion (unfinished)|Wergali potion (unfinished)|||||||Fallfaced wool|Fallfaced wool|Fallfaced wool|Fallfaced wool|Fallfaced wool|Fallfaced wool|Fallfaced wool|Fallfaced wool|Fallfaced wool}}
|Skill =
* {{mmgreq|Herblore|54}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 122.5}}
|Input1 = Wergali potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Fallfaced wool
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Runecrafting potion ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Exclude = Yes
|Details =
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps.

Runecrafting potion (3) sells for {{coins|{{GEP|Runecrafting potion (3)}}}} and runecrafting potion (4) sells for {{coins|{{GEP|Runecrafting potion (4)}}}}, so it is currently best to sell as runecrafting potion ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|Fallfaced wool|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Fallfaced wool|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Runecrafting potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Runecrafting potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Runecrafting potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).
}}
