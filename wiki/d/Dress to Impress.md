# Dress to Impress

Bron: https://runescape.wiki/w/Dress_to_Impress (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37275286 · 2026-11-14

{{Infobox Achievement
|configname = cheevo_atfrem_hard_armourhonour
|id = 718
|name = Dress to Impress
|description = Wear rockshell, spined or skeletal armour and have the locals use an honorific with your Fremennik name.
|image = Fremennik - Hard achievement icon.png
|release = 9 December 2008
|update = Fremennik Province Achievement Diary
|members = Yes
|score = 15
|maincategory = Area Tasks
|subcategory = Hard Fremennik
|requirements = 
* {{Skillreq|Defence|50}}
* The Fremennik Trials
}}
Dress to Impress is an achievement that requires the player to {{Achievement notes|notes=wear rock-shell, spined, or skeletal armour and have the locals in Rellekka use an honorific with one's Fremennik name.

The core three components of the full set (helm, body, legs) are needed in order to complete this achievement. The superior version of the armours does not work. Simply talk to a local in Rellekka.

It might be easier and cheaper to buy raw materials needed for the armour sets and then have them made by Skulgrimen for the rock-shell armour, Peer the Seer for the skeletal armour, or Sigli the Huntsman for the spined armour.}}

{| class="wikitable"
! Armour
! Requirements
|-
| Rock-shell
| {{Skillreq|Defence|50}}
|-
| Spined
| {{Skillreq|Defence|50}} and {{Skillreq|Ranged|50}}
|-
| Skeletal
| {{Skillreq|Defence|50}} and {{Skillreq|Magic|50}}
|}

==Cost analysis==
The tables below show the cost breakdown for each of the three types of armours.
<tabber>
Rock-shell armour=
{| class="wikitable"
|-
! Armour Piece
! colspan="2" | Raw Materials
! colspan="2" | Finished Item
|-
| rowspan="4" | {{GEIcon|Rock-shell helm}} Rock-shell helm
| 1 {{GEIcon|dagannoth hide}} dagannoth hide
| {{Coins|{{GEP|dagannoth hide}}}}
| rowspan="4" | {{Coins|{{GEP|Rock-shell helm}}}}
|-
| 1 {{GEIcon|rock-shell chunk}} rock-shell chunk
| {{Coins|{{GEP|rock-shell chunk}}}}
|-
| Skulgrimen's fee
| {{Coins|5000}}
|-
| Total
| {{Coins|{{#vardefineecho:rockHelmRaw|{{#expr:{{GEP|dagannoth hide}} + {{GEP|rock-shell chunk}} + 5000}}}}}}
|-
| rowspan="4" | {{GEIcon|Rock-shell plate}} Rock-shell plate
| 3 {{GEIcon|dagannoth hide}} dagannoth hides
| {{Coins|{{GEP|dagannoth hide|3}}}}
| rowspan="4" | {{Coins|{{GEP|Rock-shell plate}}}}
|-
| 1 {{GEIcon|rock-shell shard}} rock-shell shard
| {{Coins|{{GEP|rock-shell shard}}}}
|-
| Skulgrimen's fee
| {{Coins|10000}}
|-
| Total
| {{Coins|{{#vardefineecho:rockPlateRaw|{{#expr:{{GEP|dagannoth hide|3}} + {{GEP|rock-shell shard}} + 10000}}}}}}
|-
| rowspan="4" | {{GEIcon|Rock-shell legs}} Rock-shell legs
| 2 {{GEIcon|dagannoth hide}} dagannoth hides
| {{Coins|{{GEP|dagannoth hide|2}}}}
| rowspan="4" | {{Coins|{{GEP|Rock-shell legs}}}}
|-
| 1 {{GEIcon|rock-shell splinter}} rock-shell splinter
| {{Coins|{{GEP|rock-shell splinter}}}}
|-
| Skulgrimen's fee
| {{Coins|7500}}
|-
| Total
| {{Coins|{{#vardefineecho:rockLegsRaw|{{#expr:{{GEP|dagannoth hide|2}} + {{GEP|rock-shell splinter}} + 7500}}}}}}
|-
! Grand Totals
| colspan="2" style="text-align: center" | {{Coins|{{#vardefineecho:rockRaw|{{#expr:{{#var:rockHelmRaw}} + {{#var:rockPlateRaw}} + {{#var:rockLegsRaw}}}}}}}}
| {{Coins|{{#vardefineecho:rockGE|{{#expr:{{GEP|Rock-shell helm}} + {{GEP|Rock-shell plate}} + {{GEP|Rock-shell legs}}}}}}}}
|}
{{#vardefine:rockCheapest|{{#ifexpr:{{#var:rockRaw}} < {{#var:rockGE}}|Raw|GE}}}}
{{#vardefine:cheapestType|rock}}

|-|
Spined armour=
{| class="wikitable"
|-
! Armour Piece
! colspan="2" | Raw Materials
! colspan="2" | Finished Item
|-
| rowspan="4" | {{GEIcon|Spined helm}} Spined helm
| 1 {{GEIcon|dagannoth hide}} dagannoth hide
| {{Coins|{{GEP|dagannoth hide}}}}
| rowspan="4" | {{Coins|{{GEP|Spined helm}}}}
|-
| 1 {{GEIcon|Circular hide}} Circular hide
| {{Coins|{{GEP|Circular hide}}}}
|-
| Sigli the Huntsman's fee
| {{Coins|5000}}
|-
| Total
| {{Coins|{{#vardefineecho:spinedHelmRaw|{{#expr:{{GEP|dagannoth hide}} + {{GEP|Circular hide}} + 5000}}}}}}
|-
| rowspan="4" | {{GEIcon|Spined body}} Spined body
| 3 {{GEIcon|dagannoth hide}} dagannoth hides
| {{Coins|{{GEP|dagannoth hide|3}}}}
| rowspan="4" | {{Coins|{{GEP|Spined body}}}}
|-
| 1 {{GEIcon|Flattened hide}} Flattened hide
| {{Coins|{{GEP|Flattened hide}}}}
|-
| Sigli the Huntsman's fee
| {{Coins|10000}}
|-
| Total
| {{Coins|{{#vardefineecho:spinedBodyRaw|{{#expr:{{GEP|dagannoth hide|3}} + {{GEP|Flattened hide}} + 10000}}}}}}
|-
| rowspan="4" | {{GEIcon|Spined chaps}} Spined chaps
| 2 {{GEIcon|dagannoth hide}} dagannoth hides
| {{Coins|{{GEP|dagannoth hide|2}}}}
| rowspan="4" | {{Coins|{{GEP|Spined chaps}}}}
|-
| 1 {{GEIcon|Stretched hide}} Stretched hide
| {{Coins|{{GEP|Stretched hide}}}}
|-
| Sigli the Huntsman's fee
| {{Coins|7500}}
|-
| Total
| {{Coins|{{#vardefineecho:spinedChapsRaw|{{#expr:{{GEP|dagannoth hide|2}} + {{GEP|Stretched hide}} + 7500}}}}}}
|-
! Grand Totals
| colspan="2" style="text-align: center" | {{Coins|{{#vardefineecho:spinedRaw|{{#expr:{{#var:spinedHelmRaw}} + {{#var:spinedBodyRaw}} + {{#var:spinedChapsRaw}}}}}}}}
| {{Coins|{{#vardefineecho:spinedGE|{{#expr:{{GEP|Spined helm}} + {{GEP|Spined body}} + {{GEP|Spined chaps}}}}}}}}
|}
{{#vardefine:spinedCheapest|{{#ifexpr:{{#var:spinedRaw}} < {{#var:spinedGE}}|Raw|GE}}}}
{{#vardefine:cheapestType|{{#ifexpr:{{#var:{{#var:cheapestType}}{{#var:{{#var:cheapestType}}Cheapest}}}} > {{#var:spined{{#var:spinedCheapest}}}} | spined | {{#var:cheapestType}}}}}}

|-|
Skeletal armour=
{| class="wikitable"
|-
! Armour Piece
! colspan="2" | Raw Materials
! colspan="2" | Finished Item
|-
| rowspan="4" | {{GEIcon|Skeletal helm}} Skeletal helm
| 1 {{GEIcon|dagannoth hide}} dagannoth hide
| {{Coins|{{GEP|dagannoth hide}}}}
| rowspan="4" | {{Coins|{{GEP|Skeletal helm}}}}
|-
| 1 {{GEIcon|skull piece}} skull piece
| {{Coins|{{GEP|skull piece}}}}
|-
| Peer the Seer's fee
| {{Coins|5000}}
|-
| Total
| {{Coins|{{#vardefineecho:skelHelmRaw|{{#expr:{{GEP|dagannoth hide}} + {{GEP|skull piece}} + 5000}}}}}}
|-
| rowspan="4" | {{GEIcon|Skeletal top}} Skeletal top
| 3 {{GEIcon|dagannoth hide}} dagannoth hides
| {{Coins|{{GEP|dagannoth hide|3}}}}
| rowspan="4" | {{Coins|{{GEP|Skeletal top}}}}
|-
| 1 {{GEIcon|ribcage piece}} ribcage piece
| {{Coins|{{GEP|ribcage piece}}}}
|-
| Peer the Seer's fee
| {{Coins|10000}}
|-
| Total
| {{Coins|{{#vardefineecho:skelBodyRaw|{{#expr:{{GEP|dagannoth hide|3}} + {{GEP|ribcage piece}} + 10000}}}}}}
|-
| rowspan="4" | {{GEIcon|Skeletal bottoms}} Skeletal bottoms
| 2 {{GEIcon|dagannoth hide}} dagannoth hides
| {{Coins|{{GEP|dagannoth hide|2}}}}
| rowspan="4" | {{Coins|{{GEP|Skeletal bottoms}}}}
|-
| 1 {{GEIcon|fibula piece}} fibula piece
| {{Coins|{{GEP|fibula piece}}}}
|-
| Peer the Seer's fee
| {{Coins|7500}}
|-
| Total
| {{Coins|{{#vardefineecho:skelChapsRaw|{{#expr:{{GEP|dagannoth hide|2}} + {{GEP|fibula piece}} + 7500}}}}}}
|-
! Grand Totals
| colspan="2" style="text-align: center" | {{Coins|{{#vardefineecho:skelRaw|{{#expr:{{#var:skelHelmRaw}} + {{#var:skelBodyRaw}} + {{#var:skelChapsRaw}}}}}}}}
| {{Coins|{{#vardefineecho:skelGE|{{#expr:{{GEP|Skeletal helm}} + {{GEP|Skeletal top}} + {{GEP|Skeletal bottoms}}}}}}}}
|}
{{#vardefine:skelCheapest|{{#ifexpr:{{#var:skelRaw}} < {{#var:skelGE}}|Raw|GE}}}}
{{#vardefine:cheapestType|{{#ifexpr:{{#var:{{#var:cheapestType}}{{#var:{{#var:cheapestType}}Cheapest}}}} > {{#var:skel{{#var:skelCheapest}}}} | skel | {{#var:cheapestType}}}}}}
</tabber>

{{#vardefine:cheapestArmour|{{#switch:{{#var:cheapestType}}|rock = rock-shell|spined = spined|skel = skeletal|{{error|Unknown type}}}}}}{{#vardefine:cheapestMethod|{{#switch:{{#var:{{#var:cheapestType}}Cheapest}}|Raw=raw materials|GE=Grand Exchange|{{error|Unknown method}}}}}}{{#vardefine:cheapestCost|{{#var:{{#var:cheapestType}}{{#var:{{#var:cheapestType}}Cheapest}}}}}}The overall cheapest set of armour to complete this achievement is the {{#var:cheapestArmour}} armour assembled from {{#var:cheapestMethod}} for a total cost of: {{NoCoins|{{#var:cheapestCost}}}}.

==Update history==
{{UH|
* {{UL|type=patch|update=This Week In RuneScape - 27/07/20#patch-notes|date=27 July 2020}}
** Fixed an issue that made the Dress to Impress achievement trigger incorrectly.

* {{UL|type=patch|update=Patch Notes (12 March 2013)|date=12 March 2013}}
** The dressed to impress task now lists the correct Defence level to wear the armour

* {{UL|type=update|update=Fremennik Province Achievement Diary|date=9 December 2008}}
** Added to game.
}}

==Trivia==
* This achievement used to be a task prior to the release of the Achievements System on 18 April 2017.
