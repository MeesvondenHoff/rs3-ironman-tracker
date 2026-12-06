# Partial potion producer DX

Bron: https://runescape.wiki/w/Partial_potion_producer_DX (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37267692 · 2026-11-13

{{Infobox Scenery
|name = Partial potion producer DX
|image = Partial potion producer DX.png
|release = 18 September 2017
|update = Invention Batch 2 Launch
|members = Yes
|quest = No
|location = Invention Guild
|options = Manage, Withdraw products, Modify, Remove
|examine = Produces unfinished potions. Not to be confused with the far less useful potion unfinisher.
|map = no
|configname = invent_machine_unf_2
|id = 109770
}}
The partial potion producer DX is a machine that can be built in the Invention Guild basement at level 114 Invention. It is an upgraded version of the partial potion producer. It automatically adds clean herbs into vials of water, creating unfinished potions even while the player is offline.

Every hour, on the hour, the partial potion producer DX will process up to 40 items deposited in it, consuming up to 210 machine charge. It also requires 1 vial of water for each herb. This includes vine herbs, which require a juju vial of water when processed manually. Building it requires 50 of the power allotment supplied by the generator. It can hold up to 13,000 items over the three input slots. Researching the partial potion producer DX blueprint awards 238,780 Invention experience.

Once the partial potion producer DX has processed some items, the resulting unfinished potions may be withdrawn via the machine management interface. 

The partial potion producer DX does not benefit from the scroll of cleansing.

==Analysis==
The partial potion producer DX processes 40 items per hour at a cost of 210 machine charge. Thus, each item costs {{#expr: 210 / 40 round 1}} machine charge to process - an equivalent of {{NoCoins|{{GEP|Divine charge}}/3000 * 210 / 40 round 1|c}} per item. Each herb also requires a vial of water, making the total cost per herb {{NoCoins|{{GEP|Divine charge}}/3000 * 210 / 40 + {{GEP|Vial of water}} round 1|c}}.

The partial potion producer DX processes {{#expr: 24 * 40}} items per day at a cost of {{fe|210 * 24}} machine charge (approximately {{#expr: 210 * 24 / 3000 round 1}} divine charges). When completely filled, it will take 13 days 13 hours to process the 13,000 input items, using {{fe| 210 * (24 * 13 + 13)}} machine charges (approximately {{#expr: 225 * (24 * 13 + 13) / 3000 round 1}} divine charges).

===Profit===
:For full details on normal unfinished potion making (with scroll of cleansing, etc.), see Calculator:Herblore/Unfinished potions#Clean herb to unfinished potion
{{#vardefine:ph|40}}{{#vardefine:mc|210}}{{#vardefine:mce|{{#expr:{{GEP|Divine charge}}/3000 * {{#var:mc}} / {{#var:ph}} }}}}
{| class="wikitable sortable align-left-1 align-left-2" style="text-align:right;"
! rowspan="2" | Herb<br/>(Value)
! rowspan="2" | Partial potion<br/>(Value)
! rowspan="2" | Profit via<br/>manual
! colspan="5" | Profit via machine
|-
! Per potion
! ROI
! Hourly
! Daily
! Weekly
|-
| {{plink|Clean guam}}<br />({{coins|{{GEP|Clean guam}}}})
| {{plink|Guam potion (unfinished)}}<br />({{coins|{{GEP|Guam potion (unfinished)}}}})
| {{coins|{{GEP|Guam potion (unfinished)}} - {{GEP|Clean guam}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|Guam potion (unfinished)}} - {{GEP|Clean guam}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|Guam potion (unfinished)}}/({{GEP|Clean guam}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}% 
| {{coins|{{#var:ph}} * ({{GEP|Guam potion (unfinished)}} - {{GEP|Clean guam}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|Guam potion (unfinished)}} - {{GEP|Clean guam}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|Guam potion (unfinished)}} - {{GEP|Clean guam}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean tarromin}}<br />({{coins|{{GEP|Clean tarromin}}}})
| {{plink|Tarromin potion (unfinished)}}<br />({{coins|{{GEP|Tarromin potion (unfinished)}}}})
| {{coins|{{GEP|tarromin potion (unfinished)}} - {{GEP|Clean tarromin}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|tarromin potion (unfinished)}} - {{GEP|Clean tarromin}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|tarromin potion (unfinished)}}/({{GEP|Clean tarromin}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|tarromin potion (unfinished)}} - {{GEP|Clean tarromin}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|tarromin potion (unfinished)}} - {{GEP|Clean tarromin}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|tarromin potion (unfinished)}} - {{GEP|Clean tarromin}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean marrentill}}<br />({{coins|{{GEP|Clean marrentill}}}})
| {{plink|Marrentill potion (unfinished)}}<br />({{coins|{{GEP|Marrentill potion (unfinished)}}}})
| {{coins|{{GEP|marrentill potion (unfinished)}} - {{GEP|Clean marrentill}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|marrentill potion (unfinished)}} - {{GEP|Clean marrentill}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|marrentill potion (unfinished)}}/({{GEP|Clean marrentill}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|marrentill potion (unfinished)}} - {{GEP|Clean marrentill}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|marrentill potion (unfinished)}} - {{GEP|Clean marrentill}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|marrentill potion (unfinished)}} - {{GEP|Clean marrentill}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean harralander}}<br />({{coins|{{GEP|Clean harralander}}}})
| {{plink|Harralander potion (unfinished)}}<br />({{coins|{{GEP|Harralander potion (unfinished)}}}})
| {{coins|{{GEP|harralander potion (unfinished)}} - {{GEP|Clean harralander}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|harralander potion (unfinished)}} - {{GEP|Clean harralander}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|harralander potion (unfinished)}}/({{GEP|Clean harralander}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|harralander potion (unfinished)}} - {{GEP|Clean harralander}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|harralander potion (unfinished)}} - {{GEP|Clean harralander}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|harralander potion (unfinished)}} - {{GEP|Clean harralander}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean ranarr}}<br />({{coins|{{GEP|Clean ranarr}}}})
| {{plink|Ranarr potion (unfinished)}}<br />({{coins|{{GEP|Ranarr potion (unfinished)}}}})
| {{coins|{{GEP|ranarr potion (unfinished)}} - {{GEP|Clean ranarr}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|ranarr potion (unfinished)}} - {{GEP|Clean ranarr}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|ranarr potion (unfinished)}}/({{GEP|Clean ranarr}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|ranarr potion (unfinished)}} - {{GEP|Clean ranarr}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|ranarr potion (unfinished)}} - {{GEP|Clean ranarr}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|ranarr potion (unfinished)}} - {{GEP|Clean ranarr}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean toadflax}}<br />({{coins|{{GEP|Clean toadflax}}}})
| {{plink|Toadflax potion (unfinished)}}<br />({{coins|{{GEP|Toadflax potion (unfinished)}}}})
| {{coins|{{GEP|toadflax potion (unfinished)}} - {{GEP|Clean toadflax}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|toadflax potion (unfinished)}} - {{GEP|Clean toadflax}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|toadflax potion (unfinished)}}/({{GEP|Clean toadflax}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|toadflax potion (unfinished)}} - {{GEP|Clean toadflax}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|toadflax potion (unfinished)}} - {{GEP|Clean toadflax}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|toadflax potion (unfinished)}} - {{GEP|Clean toadflax}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean spirit weed}}<br />({{coins|{{GEP|Clean spirit weed}}}})
| {{plink|Spirit weed potion (unfinished)}}<br />({{coins|{{GEP|Spirit weed potion (unfinished)}}}})
| {{coins|{{GEP|spirit weed potion (unfinished)}} - {{GEP|Clean spirit weed}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|spirit weed potion (unfinished)}} - {{GEP|Clean spirit weed}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|spirit weed potion (unfinished)}}/({{GEP|Clean spirit weed}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|spirit weed potion (unfinished)}} - {{GEP|Clean spirit weed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|spirit weed potion (unfinished)}} - {{GEP|Clean spirit weed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|spirit weed potion (unfinished)}} - {{GEP|Clean spirit weed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean wergali}}<br />({{coins|{{GEP|Clean wergali}}}})
| {{plink|Wergali potion (unfinished)}}<br />({{coins|{{GEP|Wergali potion (unfinished)}}}})
| {{coins|{{GEP|wergali potion (unfinished)}} - {{GEP|Clean wergali}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|wergali potion (unfinished)}} - {{GEP|Clean wergali}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|wergali potion (unfinished)}}/({{GEP|Clean wergali}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|wergali potion (unfinished)}} - {{GEP|Clean wergali}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|wergali potion (unfinished)}} - {{GEP|Clean wergali}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|wergali potion (unfinished)}} - {{GEP|Clean wergali}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean irit}}<br />({{coins|{{GEP|Clean irit}}}})
| {{plink|Irit potion (unfinished)}}<br />({{coins|{{GEP|Irit potion (unfinished)}}}})
| {{coins|{{GEP|irit potion (unfinished)}} - {{GEP|Clean irit}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|irit potion (unfinished)}} - {{GEP|Clean irit}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|irit potion (unfinished)}}/({{GEP|Clean irit}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|irit potion (unfinished)}} - {{GEP|Clean irit}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|irit potion (unfinished)}} - {{GEP|Clean irit}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|irit potion (unfinished)}} - {{GEP|Clean irit}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean avantoe}}<br />({{coins|{{GEP|Clean avantoe}}}})
| {{plink|Avantoe potion (unfinished)}}<br />({{coins|{{GEP|Avantoe potion (unfinished)}}}})
| {{coins|{{GEP|avantoe potion (unfinished)}} - {{GEP|Clean avantoe}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|avantoe potion (unfinished)}} - {{GEP|Clean avantoe}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|avantoe potion (unfinished)}}/({{GEP|Clean avantoe}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|avantoe potion (unfinished)}} - {{GEP|Clean avantoe}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|avantoe potion (unfinished)}} - {{GEP|Clean avantoe}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|avantoe potion (unfinished)}} - {{GEP|Clean avantoe}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean kwuarm}}<br />({{coins|{{GEP|Clean kwuarm}}}})
| {{plink|Kwuarm potion (unfinished)}}<br />({{coins|{{GEP|Kwuarm potion (unfinished)}}}})
| {{coins|{{GEP|kwuarm potion (unfinished)}} - {{GEP|Clean kwuarm}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|kwuarm potion (unfinished)}} - {{GEP|Clean kwuarm}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|kwuarm potion (unfinished)}}/({{GEP|Clean kwuarm}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|kwuarm potion (unfinished)}} - {{GEP|Clean kwuarm}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|kwuarm potion (unfinished)}} - {{GEP|Clean kwuarm}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|kwuarm potion (unfinished)}} - {{GEP|Clean kwuarm}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean bloodweed}}<br />({{coins|{{GEP|Clean bloodweed}}}})
| {{plink|Bloodweed potion (unfinished)}}<br />({{coins|{{GEP|Bloodweed potion (unfinished)}}}})
| {{coins|{{GEP|bloodweed potion (unfinished)}} - {{GEP|Clean bloodweed}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|bloodweed potion (unfinished)}} - {{GEP|Clean bloodweed}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|bloodweed potion (unfinished)}}/({{GEP|Clean bloodweed}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|bloodweed potion (unfinished)}} - {{GEP|Clean bloodweed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|bloodweed potion (unfinished)}} - {{GEP|Clean bloodweed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|bloodweed potion (unfinished)}} - {{GEP|Clean bloodweed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean snapdragon}}<br />({{coins|{{GEP|Clean snapdragon}}}})
| {{plink|Snapdragon potion (unfinished)}}<br />({{coins|{{GEP|Snapdragon potion (unfinished)}}}})
| {{coins|{{GEP|snapdragon potion (unfinished)}} - {{GEP|Clean snapdragon}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|snapdragon potion (unfinished)}} - {{GEP|Clean snapdragon}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|snapdragon potion (unfinished)}}/({{GEP|Clean snapdragon}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|snapdragon potion (unfinished)}} - {{GEP|Clean snapdragon}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|snapdragon potion (unfinished)}} - {{GEP|Clean snapdragon}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|snapdragon potion (unfinished)}} - {{GEP|Clean snapdragon}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean cadantine}}<br />({{coins|{{GEP|Clean cadantine}}}})
| {{plink|Cadantine potion (unfinished)}}<br />({{coins|{{GEP|Cadantine potion (unfinished)}}}})
| {{coins|{{GEP|cadantine potion (unfinished)}} - {{GEP|Clean cadantine}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|cadantine potion (unfinished)}} - {{GEP|Clean cadantine}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|cadantine potion (unfinished)}}/({{GEP|Clean cadantine}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|cadantine potion (unfinished)}} - {{GEP|Clean cadantine}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|cadantine potion (unfinished)}} - {{GEP|Clean cadantine}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|cadantine potion (unfinished)}} - {{GEP|Clean cadantine}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean lantadyme}}<br />({{coins|{{GEP|Clean lantadyme}}}})
| {{plink|Lantadyme potion (unfinished)}}<br />({{coins|{{GEP|Lantadyme potion (unfinished)}}}})
| {{coins|{{GEP|lantadyme potion (unfinished)}} - {{GEP|Clean lantadyme}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|lantadyme potion (unfinished)}} - {{GEP|Clean lantadyme}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|lantadyme potion (unfinished)}}/({{GEP|Clean lantadyme}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|lantadyme potion (unfinished)}} - {{GEP|Clean lantadyme}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|lantadyme potion (unfinished)}} - {{GEP|Clean lantadyme}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|lantadyme potion (unfinished)}} - {{GEP|Clean lantadyme}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean dwarf weed}}<br />({{coins|{{GEP|Clean dwarf weed}}}})
| {{plink|Dwarf weed potion (unfinished)}}<br />({{coins|{{GEP|Dwarf weed potion (unfinished)}}}})
| {{coins|{{GEP|dwarf weed potion (unfinished)}} - {{GEP|Clean dwarf weed}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|dwarf weed potion (unfinished)}} - {{GEP|Clean dwarf weed}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|dwarf weed potion (unfinished)}}/({{GEP|Clean dwarf weed}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|dwarf weed potion (unfinished)}} - {{GEP|Clean dwarf weed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|dwarf weed potion (unfinished)}} - {{GEP|Clean dwarf weed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|dwarf weed potion (unfinished)}} - {{GEP|Clean dwarf weed}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean torstol}}<br />({{coins|{{GEP|Clean torstol}}}})
| {{plink|Torstol potion (unfinished)}}<br />({{coins|{{GEP|Torstol potion (unfinished)}}}})
| {{coins|{{GEP|torstol potion (unfinished)}} - {{GEP|Clean torstol}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|torstol potion (unfinished)}} - {{GEP|Clean torstol}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|torstol potion (unfinished)}}/({{GEP|Clean torstol}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|torstol potion (unfinished)}} - {{GEP|Clean torstol}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|torstol potion (unfinished)}} - {{GEP|Clean torstol}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|torstol potion (unfinished)}} - {{GEP|Clean torstol}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean arbuck}}<br />({{coins|{{GEP|Clean arbuck}}}})
| {{plink|Arbuck potion (unfinished)}}<br />({{coins|{{GEP|Arbuck potion (unfinished)}}}})
| {{coins|{{GEP|arbuck potion (unfinished)}} - {{GEP|Clean arbuck}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|arbuck potion (unfinished)}} - {{GEP|Clean arbuck}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|arbuck potion (unfinished)}}/({{GEP|Clean arbuck}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|arbuck potion (unfinished)}} - {{GEP|Clean arbuck}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|arbuck potion (unfinished)}} - {{GEP|Clean arbuck}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|arbuck potion (unfinished)}} - {{GEP|Clean arbuck}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|-
| {{plink|Clean fellstalk}}<br />({{coins|{{GEP|Clean fellstalk}}}})
| {{plink|Fellstalk potion (unfinished)}}<br />({{coins|{{GEP|Fellstalk potion (unfinished)}}}})
| {{coins|{{GEP|fellstalk potion (unfinished)}} - {{GEP|Clean fellstalk}} - {{GEP|Vial of water}}}}
| {{coins|{{GEP|fellstalk potion (unfinished)}} - {{GEP|Clean fellstalk}} - {{GEP|Vial of water}} - {{#var:mce}} round 1}}
| {{#expr:{{GEP|fellstalk potion (unfinished)}}/({{GEP|Clean fellstalk}} + {{GEP|Vial of water}} + {{#var:mce}}) * 100 - 100 round 0}}%
| {{coins|{{#var:ph}} * ({{GEP|fellstalk potion (unfinished)}} - {{GEP|Clean fellstalk}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24 * {{#var:ph}} * ({{GEP|fellstalk potion (unfinished)}} - {{GEP|Clean fellstalk}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
| {{coins|24*7 * {{#var:ph}} * ({{GEP|fellstalk potion (unfinished)}} - {{GEP|Clean fellstalk}} - {{GEP|Vial of water}} - {{#var:mce}}) round 1}}
|}

==Creation==
{{Infobox Recipe
|members = Yes
|ticks = 
|skill1 = Invention
|skill1lvl = 114
|skill1boostable = Yes
|skill1exp = 6950
|discovery = Partial potion producer DX
|misc1 =  Power required: 50
|mat1 = Partial potion producer
|mat1img = Partial potion producer (icon).png
|mat1cost = calcvalue
|mat2 = Healthy components
|mat2qty = 30
|mat2cost = mat
|mat3 = Living components
|mat3qty = 30
|mat3cost = mat
|mat4 = Base parts
|mat4qty = 100
|mat4cost = mat
|mat5 = Clear parts
|mat5qty = 250
|mat5cost = mat
|output1 = Partial potion producer DX
|output1img = Partial potion producer DX (icon).png
|output1cost = no
}}

==Money making guide==
{{Mmgsection|Partial potion producer}}

==Update history==
{{UH|
* {{UL|type=ninja|update=TWIR - Violet is Blue Too, Yak Track And More!|date=14 December 2020}}
** Players will now receive log in and update messages whenever their Invention machines have finished processing their inputs, run out of secondary inputs, or run out of charges.
*** These messages can be toggled in the Login Messages or Notification Messages option menus.

* {{UL|type=update|update=Invention Batch 2 Launch|date=18 September 2017}}
** Added to game.
}}

{{Machines}}
