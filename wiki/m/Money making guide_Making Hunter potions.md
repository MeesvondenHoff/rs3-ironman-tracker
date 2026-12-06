# Money making guide/Making Hunter potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_Hunter_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292974 · 2026-11-24
Categorieën: MMG/Skilling

{{MMGWarning|Very low trading volumes}}
{{Mmgtable
|Activity = Making Hunter potions
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Hunter potion (3)|4/3}}>{{GEP|Hunter potion (4)}}|3|4}}}}
|Image = {{Inventory|align=center|Hunter potion (3)|Hunter potion (4)|Hunter potion (3)|Hunter potion (3)|Hunter potion (3)|Avantoe potion (unfinished)|Avantoe potion (unfinished)|Avantoe potion (unfinished)|Avantoe potion (unfinished)|Avantoe potion (unfinished)|Avantoe potion (unfinished)|Avantoe potion (unfinished)|Avantoe potion (unfinished)|Avantoe potion (unfinished)|||||||Kebbit teeth dust|Kebbit teeth dust|Kebbit teeth dust|Kebbit teeth dust|Kebbit teeth dust|Kebbit teeth dust|Kebbit teeth dust|Kebbit teeth dust|Kebbit teeth dust}}
|Skill =
* {{mmgreq|Herblore|53}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 120}}
|Input1 = Avantoe potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Kebbit teeth dust
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Hunter potion ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Exclude = Yes
|Details =
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps.

Hunter potion (3) sells for {{coins|{{GEP|Hunter potion (3)}}}} and Hunter potion (4) sells for {{coins|{{GEP|Hunter potion (4)}}}}, so it is currently best to sell as Hunter potion ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|Kebbit teeth dust|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Kebbit teeth dust|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Hunter potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Hunter potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Hunter potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).
}}
