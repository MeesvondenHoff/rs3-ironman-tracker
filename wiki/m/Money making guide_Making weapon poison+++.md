# Money making guide/Making weapon poison+++

Bron: https://runescape.wiki/w/Money_making_guide/Making_weapon_poison%2B%2B%2B (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292998 · 2026-11-24
Categorieën: MMG/Skilling

{{Mmgtable
|Activity = Making weapon poison+++
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Weapon poison+++ (3)|4/3}}>{{GEP|Weapon poison+++ (4)}}|3|4}}}}
|Image = <div class="center" style="width:auto; margin-left:auto; margin-right:auto;">{{Inventory|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Weapon poison++ (3)|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Primal extract|Poison slime}}</div>
|Skill = 
* {{mmgreq|Herblore|100}}
* {{mmgreq|Dungeoneering|49}} 
|Item = 
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Quest = 
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 700}}
|Input1 = Weapon poison++ (3)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Poison slime
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.075)}}
|Input3 = Primal extract
|Input3num = {{#expr:{{#var:rate}} * (1 - 0.075)}}
|Input4 = Botanist's amulet (new)
|Input4num = {{#expr:{{#var:rate}}/100}}
|Output1 = Weapon poison+++ ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Output2 = 
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Output2num = 
|Details = 
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps. 

Weapon poison+++ (3) sells for {{coins|{{GEP|Weapon poison+++ (3)}}}} and weapon poison+++ (4) sells for {{coins|{{GEP|Weapon poison+++ (4)}}}}, so it is currently best to sell as weapon poison+++ ({{#var:dose}}).

If you are missing any of the required items or inputs profits will be affected by the following amounts:

* Scroll of cleansing - {{coins|{{GEP|Poison slime|{{#var:rate}}*-0.075}}+{{GEP|Primal extract|{{#var:rate}}*-0.075}}}}
* Brooch of the Gods - {{coins|{{GEP|Poison slime|{{#var:rate}}*-0.025}}+{{GEP|Primal extract|{{#var:rate}}*-0.025}}}}
* Modified botanist's mask - {{coins|{{GEP|Weapon poison+++ ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of factory outfit - {{coins|{{GEP|Weapon poison+++ ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Weapon poison+++ ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}} (should this be a positive number then using amulets will lose you money and therefore you shouldn't use them).
}}
