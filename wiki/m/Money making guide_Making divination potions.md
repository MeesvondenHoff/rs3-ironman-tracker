# Money making guide/Making divination potions

Bron: https://runescape.wiki/w/Money_making_guide/Making_divination_potions (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37292971 · 2026-11-24
Categorieën: MMG/Skilling

{{MMGWarning|Very low trading volumes}}
{{Mmgtable
|Activity = Making Divination potions
|Define variables = {{#vardefine:dose|{{#ifexpr:{{GEP|Divination potion (3)|4/3}}>{{GEP|Divination potion (4)}}|3|4}}}}
|Image = <div class="center" style="width:auto; margin-left:auto; margin-right:auto;">{{Inventory|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Spirit weed potion (unfinished)|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot|Rabbit foot}}</div>
|Skill = 
* {{mmgreq|Herblore|43}}
|Item = 
* {{mmgreq|Scroll of cleansing}}
* {{mmgreq|Modified botanist's mask}}
* {{mmgreq|Factory top}}
* {{mmgreq|Factory gloves}}
* {{mmgreq|Factory boots}}
* {{mmgreq|Brooch of the Gods}}
|Experience1 = Herblore
|Experience1num = {{#expr:{{#var:rate}} * 97.5}}
|Input1 = Spirit weed potion (unfinished)
|Input1num = {{#vardefineecho:rate|2500}}
|Input2 = Rabbit foot
|Input2num = {{#expr:{{#var:rate}} * (1 - 0.15)}}
|Input3 = Botanist's amulet (new)
|Input3num = {{#expr:{{#var:rate}}/100}}
|Output1 = Divination potion ({{#var:dose}})
|Output1num = {{#expr:{{#var:rate}} * (1 + 0.05) * (1 + (0.125 + 0.875 * 0.05) / 3) * 3/{{#var:dose}}}}
|Location = Any bank
|Category = Processing
|Members = Yes
|Intensity = Moderate
|Exclude = Yes
|Details = The rates assume {{#var:rate}} potions are mixed per hour with the scroll of cleansing, modified botanist mask, 3 pieces of the factory outfit and botanist's amulets. Always make sure to check prices before you invest heavily into the method.

It is possible to obtain rates of up to 3000 potions per hour with bank presets and menu entry swaps. 

Divination potion (3) sells for {{coins|{{GEP|Divination potion (3)}}}} and Divination potion (4) sells for {{coins|{{GEP|Divination potion (4)}}}}, so it is currently best to sell as Divination potion ({{#var:dose}}).

Each item that is missing will result in less profit. 
Rates are as follows:
* Scroll of Cleansing - {{coins|{{GEP|Rabbit foot|{{#var:rate}}*-0.15}}}}
* Brooch of the Gods - {{coins|{{GEP|Rabbit foot|{{#var:rate}}*-0.05}}}}
* Modified botanist's mask - {{coins|{{GEP|Divination potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.047619}}}}
* 3 pieces of Factory outfit - {{coins|{{GEP|Divination potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.037475}}}}
* Botanist's amulets - {{coins|{{GEP|Divination potion ({{#var:dose}})|{{#var:rate}}*3/{{#var:dose}}*-0.013807}} + {{GEP|Botanist's amulet (new)|{{#var:rate}}/100}}}}

Should Botanist's amulet be a positive number then using it will lose you money and therefore you shouldn't use it.
}}
