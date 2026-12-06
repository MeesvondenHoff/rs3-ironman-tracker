# Money making guide/Charging dinarrows

Bron: https://runescape.wiki/w/Money_making_guide/Charging_dinarrows (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37311139 · 2026-12-01
Categorieën: MMG/Skilling

{{MMGWarning|The items may not trade exactly at listed GE prices and may be subject to heavy market fluctuations. Confirm the price before investing heavily.<br>
Due to the Dead and Buried update the prices are extremely unstable at the moment.}}
{{#vardefine:arrowInputAmount|12500}} {{#vardefine:animaInputAmount|37500}} {{#vardefine:baseOutputAmount|12500}} {{#vardefine:arrowInputCost|{{#expr:{{#var:arrowInputAmount}} * {{GEP|Dinarrow}}}}}} 
<tabber>
Jas=
{{Mmgtable
|Activity         = Charging {{#var:arrowType}} arrows
|Version          = Jas
|Image            = 
|Define variables =

{{#vardefine:arrowType|Jas dragonbane}}
{{#vardefine:animaType|Jas}}

{{#vardefine:animaInputCost|{{#expr:{{#var:animaInputAmount}} * {{GEP|Resonant anima of {{#var:animaType}} (tradeable)}}}}}}
{{#vardefine:totalInputCost|{{#expr:{{#var:arrowInputCost}} + {{#var:animaInputCost}}}}}}

{{#vardefine:baseOutputProfit|{{#expr:{{#var:baseOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:fenshellOutputAmount|{{#expr:{{#var:baseOutputAmount}} * 0.07}}}}
{{#vardefine:fenshellOutputProfit|{{#expr:{{#var:fenshellOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:capeOutputAmount|{{#expr:{{#var:baseOutputAmount}} * 0.0075}}}}
{{#vardefine:capeOutputProfit|{{#expr:{{#var:capeOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:totalOutputAmount|{{#expr:{{#var:baseOutputAmount}} + {{#var:fenshellOutputAmount}} + {{#var:capeOutputAmount}}}}}}
{{#vardefine:totalOutputProfit|{{#expr:{{#var:totalOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
|Skill           = {{mmgreq|Fletching|95}} ({{mmgreq|fletching|99|required=recommended}})
|Item            =
*  Needed:
* {{mmgreq|Fenshell knife}}

*   Recommended:
* {{mmgreq|Fletching cape|required=recommended}} for perk
|Experience1     = Fletching
|Experience1num  = (({{#var:totalOutputAmount}}) / 15) * 285
|Input1          = Dinarrow
|Input1num       = {{#var:arrowInputAmount}}
|Input2          = Resonant anima of {{#var:animaType}} (tradeable)
|Input2num       = {{#var:animaInputAmount}}
|Output1         = {{#var:arrowType}} arrow
|Output1num      = {{#var:totalOutputAmount}}
|Location        = Fort Forinthry
|Category        = Processing
|Members         = Yes
|Intensity       = Low
|Details         =
==Profit==
The table below shows the profit depending on what items you are using when charging the arrows.

<table class="wikitable sortable">
  <tr>
    <th>Conditions</th>
    <th>Profit per hour</th>
  </tr>
  <tr>
    <td>Nothing</td>
    <td>{{Coins|{{#var:baseOutputProfit}} - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fenshell knife}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:fenshellOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fletching cape}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:capeOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fenshell knife}} + {{plink|Fletching cape}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:fenshellOutputProfit}} + {{#var:capeOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
</table>
}}

|-|

Wen=
{{Mmgtable
|Activity         = Charging {{#var:arrowType}} arrows
|Version          = Wen
|Image            = 
|Define variables =

{{#vardefine:arrowType|Wen}}
{{#vardefine:animaType|Wen}}

{{#vardefine:animaInputCost|{{#expr:{{#var:animaInputAmount}} * {{GEP|Resonant anima of {{#var:animaType}} (tradeable)}}}}}}
{{#vardefine:totalInputCost|{{#expr:{{#var:arrowInputCost}} + {{#var:animaInputCost}}}}}}

{{#vardefine:baseOutputProfit|{{#expr:{{#var:baseOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:fenshellOutputAmount|{{#expr:{{#var:baseOutputAmount}} * 0.07}}}}
{{#vardefine:fenshellOutputProfit|{{#expr:{{#var:fenshellOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:capeOutputAmount|{{#expr:{{#var:baseOutputAmount}} * 0.0075}}}}
{{#vardefine:capeOutputProfit|{{#expr:{{#var:capeOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:totalOutputAmount|{{#expr:{{#var:baseOutputAmount}} + {{#var:fenshellOutputAmount}} + {{#var:capeOutputAmount}}}}}}
{{#vardefine:totalOutputProfit|{{#expr:{{#var:totalOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
|Skill           = {{mmgreq|Fletching|95}} ({{mmgreq|fletching|99|required=recommended}})
|Item            =
*  Needed:
* {{mmgreq|Fenshell knife}}

*   Recommended:
* {{mmgreq|Fletching cape|required=recommended}} for perk
|Experience1     = Fletching
|Experience1num  = (({{#var:totalOutputAmount}}) / 15) * 285
|Input1          = Dinarrow
|Input1num       = {{#var:arrowInputAmount}}
|Input2          = Resonant anima of {{#var:animaType}} (tradeable)
|Input2num       = {{#var:animaInputAmount}}
|Output1         = {{#var:arrowType}} arrow
|Output1num      = {{#var:totalOutputAmount}}
|Location        = Fort Forinthry
|Category        = Processing
|Members         = Yes
|Intensity       = Low
|Details         =
==Profit==
The table below shows the profit depending on what items you are using when charging the arrows.

<table class="wikitable sortable">
  <tr>
    <th>Conditions</th>
    <th>Profit per hour</th>
  </tr>
  <tr>
    <td>Nothing</td>
    <td>{{Coins|{{#var:baseOutputProfit}} - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fenshell knife}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:fenshellOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fletching cape}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:capeOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fenshell knife}} + {{plink|Fletching cape}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:fenshellOutputProfit}} + {{#var:capeOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
</table>
}}

|-|

Bik=
{{Mmgtable
|Activity         = Charging {{#var:arrowType}} arrows
|Version          = Bik
|Image            = 
|Define variables =

{{#vardefine:arrowType|Bik}}
{{#vardefine:animaType|Bik}}

{{#vardefine:animaInputCost|{{#expr:{{#var:animaInputAmount}} * {{GEP|Resonant anima of {{#var:animaType}} (tradeable)}}}}}}
{{#vardefine:totalInputCost|{{#expr:{{#var:arrowInputCost}} + {{#var:animaInputCost}}}}}}

{{#vardefine:baseOutputProfit|{{#expr:{{#var:baseOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:fenshellOutputAmount|{{#expr:{{#var:baseOutputAmount}} * 0.07}}}}
{{#vardefine:fenshellOutputProfit|{{#expr:{{#var:fenshellOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:capeOutputAmount|{{#expr:{{#var:baseOutputAmount}} * 0.0075}}}}
{{#vardefine:capeOutputProfit|{{#expr:{{#var:capeOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:totalOutputAmount|{{#expr:{{#var:baseOutputAmount}} + {{#var:fenshellOutputAmount}} + {{#var:capeOutputAmount}}}}}}
{{#vardefine:totalOutputProfit|{{#expr:{{#var:totalOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
|Skill           = {{mmgreq|Fletching|95}} ({{mmgreq|fletching|99|required=recommended}})
|Item            =
*  Needed:
* {{mmgreq|Fenshell knife}}

*   Recommended:
* {{mmgreq|Fletching cape|required=recommended}} for perk
|Experience1     = Fletching
|Experience1num  = (({{#var:totalOutputAmount}}) / 15) * 285
|Input1          = Dinarrow
|Input1num       = {{#var:arrowInputAmount}}
|Input2          = Resonant anima of {{#var:animaType}} (tradeable)
|Input2num       = {{#var:animaInputAmount}}
|Output1         = {{#var:arrowType}} arrow
|Output1num      = {{#var:totalOutputAmount}}
|Location        = Fort Forinthry
|Category        = Processing
|Members         = Yes
|Intensity       = Low
|Details         =
==Profit==
The table below shows the profit depending on what items you are using when charging the arrows.

<table class="wikitable sortable">
  <tr>
    <th>Conditions</th>
    <th>Profit per hour</th>
  </tr>
  <tr>
    <td>Nothing</td>
    <td>{{Coins|{{#var:baseOutputProfit}} - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fenshell knife}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:fenshellOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fletching cape}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:capeOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fenshell knife}} + {{plink|Fletching cape}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:fenshellOutputProfit}} + {{#var:capeOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
</table>
}}

|-|

Ful=
{{Mmgtable
|Activity         = Charging {{#var:arrowType}} arrows
|Version          = Ful
|Image            = 
|Define variables =

{{#vardefine:arrowType|Ful}}
{{#vardefine:animaType|Ful}}

{{#vardefine:animaInputCost|{{#expr:{{#var:animaInputAmount}} * {{GEP|Resonant anima of {{#var:animaType}} (tradeable)}}}}}}
{{#vardefine:totalInputCost|{{#expr:{{#var:arrowInputCost}} + {{#var:animaInputCost}}}}}}

{{#vardefine:baseOutputProfit|{{#expr:{{#var:baseOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:fenshellOutputAmount|{{#expr:{{#var:baseOutputAmount}} * 0.07}}}}
{{#vardefine:fenshellOutputProfit|{{#expr:{{#var:fenshellOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:capeOutputAmount|{{#expr:{{#var:baseOutputAmount}} * 0.0075}}}}
{{#vardefine:capeOutputProfit|{{#expr:{{#var:capeOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
{{#vardefine:totalOutputAmount|{{#expr:{{#var:baseOutputAmount}} + {{#var:fenshellOutputAmount}} + {{#var:capeOutputAmount}}}}}}
{{#vardefine:totalOutputProfit|{{#expr:{{#var:totalOutputAmount}} * {{GEP|{{#var:arrowType}} arrow}}}}}}
|Skill           = {{mmgreq|Fletching|95}} ({{mmgreq|fletching|99|required=recommended}})
|Item            =
*  Needed:
* {{mmgreq|Fenshell knife}}

*   Recommended:
* {{mmgreq|Fletching cape|required=recommended}} for perk
|Experience1     = Fletching
|Experience1num  = (({{#var:totalOutputAmount}}) / 15) * 285
|Input1          = Dinarrow
|Input1num       = {{#var:arrowInputAmount}}
|Input2          = Resonant anima of {{#var:animaType}} (tradeable)
|Input2num       = {{#var:animaInputAmount}}
|Output1         = {{#var:arrowType}} arrow
|Output1num      = {{#var:totalOutputAmount}}
|Location        = Fort Forinthry
|Category        = Processing
|Members         = Yes
|Intensity       = Low
|Details         =
==Profit==
The table below shows the profit depending on what items you are using when charging the arrows.

<table class="wikitable sortable">
  <tr>
    <th>Conditions</th>
    <th>Profit per hour</th>
  </tr>
  <tr>
    <td>Nothing</td>
    <td>{{Coins|{{#var:baseOutputProfit}} - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fenshell knife}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:fenshellOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fletching cape}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:capeOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
  <tr>
    <td>{{plink|Fenshell knife}} + {{plink|Fletching cape}}</td>
    <td>{{Coins|({{#var:baseOutputProfit}} + {{#var:fenshellOutputProfit}} + {{#var:capeOutputProfit}}) - {{#var:totalInputCost}} round 0}}</td>
  </tr>
</table>
}}
</tabber>

==Tips==
* Due to the buy limit being lower than what you can produce in an hour, you may need to buy from other players or leave in GE offers overnight or longer.
* The table below shows the profit per charge Elder god arrow assuming you have the best item setup.
{| class="wikitable sortable"
! Arrow Type
! Profit per charge
|-
| 15 {{x}} {{plink|Jas dragonbane arrow}}
| {{Coins|({{#expr:((({{#var:totalOutputAmount}} * {{GEP|Jas dragonbane arrow}}) - ({{#var:arrowInputCost}} + ({{GEP|Resonant anima of Jas (tradeable)}} * 37500))) / {{#var:totalOutputAmount}})}}) * 15 round 0}}
|-
| 15 {{x}} {{plink|Wen arrow}}
| {{Coins|({{#expr:((({{#var:totalOutputAmount}} * {{GEP|Wen arrow}}) - ({{#var:arrowInputCost}} + ({{GEP|Resonant anima of Wen (tradeable)}} * 37500))) / {{#var:totalOutputAmount}})}}) * 15 round 0}}
|-
| 15 {{x}} {{plink|Bik arrow}}
| {{Coins|({{#expr:((({{#var:totalOutputAmount}} * {{GEP|Bik arrow}}) - ({{#var:arrowInputCost}} + ({{GEP|Resonant anima of Bik (tradeable)}} * 37500))) / {{#var:totalOutputAmount}})}}) * 15 round 0}}
|-
| 15 {{x}} {{plink|Ful arrow}}
| {{Coins|({{#expr:((({{#var:totalOutputAmount}} * {{GEP|Ful arrow}}) - ({{#var:arrowInputCost}} + ({{GEP|Resonant anima of Ful (tradeable)}} * 37500))) / {{#var:totalOutputAmount}})}}) * 15 round 0}}
|}

{{'Accidental' Fletching and Firemaking}}
