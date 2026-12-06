# Money making guide/Making aggression potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_aggression_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292114 · 2026-11-24
Categorieën: MMG/Skilling

{{Mmgtable
|Activity = Making Aggression potions
|Image = <div class="center" style="width:auto; margin-left:auto; margin-right:auto;">{{Inventory|Aggression potion (3)|Aggression potion (4)|Aggression potion (3)|Aggression potion (3)|Aggression potion (3)|Bloodweed  potion (unfinished)|Bloodweed potion (unfinished)|Bloodweed potion (unfinished)|Bloodweed potion (unfinished)|Bloodweed potion (unfinished)|Bloodweed potion (unfinished)|Bloodweed potion (unfinished)|Bloodweed potion (unfinished)|Bloodweed potion (unfinished)|Searing ashes|Searing ashes|Searing ashes|Searing ashes|Searing ashes|Searing ashes|Searing ashes|Searing ashes|Searing ashes}}</div>
|Skill =
* {{mmgreq|Herblore|82}}
|Item =
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods|required=recommended}}
|Experience1 = Herblore
|Experience1num = 462500
|Input1 = Bloodweed potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Searing ashes
|Input2num = {{#expr:0.85*{{#var:rate}}}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Input4 = Pack yak pouch
|Input4num = 1
|Output1 = Aggression potion (4)
|Output1num = {{#expr:{{#var:rate}}*(1+0.16875*1/3)*1.05*3/4}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Details = 
This guide assumes that {{#var:rate}} potions are mixed per hour. It is possible to obtain rates of up to 2800 potions per hour by using a beast of burden such as a pack yak along with bank presets to optimise time spent potion making. This will require a higher intensity in order to manage both inventories.

When selling potions it is generally best to decant to 4-dose potions first for the better price. However it may be more profitable to sell in 3-dose. Check current prices, and keep in mind that 4 3-dose potions decant into 3 4-dose potions.

If you are missing any of the required items or inputs, profits will be affected by the following amounts:
* Scroll of cleansing - {{coins|{{GEP|Searing ashes|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Searing ashes|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Aggression potion (4)|{{#var:rate}}*(1+0.16875*1/3)*(3/4)*0.98*-0.05}} round 0}}
* 3 pieces of factory outfit - {{coins|{{GEP|Aggression potion (4)|{{#var:rate}}*((0.05-0.16875)*1/3)*(3/4)*1.05*0.98}} round 0}}
* Botanist's amulets - {{coins|{{GEP|Aggression potion (4)|{{#var:rate}}*((0.125-0.16875)*1/3)*(3/4)*1.05*0.98}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}} round 0}} (should this be a positive number, then using amulets will lose you money and therefore you shouldn't use them).
}}
