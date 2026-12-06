# Plank maker (machine)

Bron: https://runescape.wiki/w/Plank_maker_(machine) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37291634 · 2026-11-23
Categorieën: Invention

{{otheruses|the machine|the NPC|Plank maker|the upgraded version|high capacity plank maker}}
{{Infobox Scenery
|name = Plank maker
|image = Plank maker (machine).png
|release = 18 September 2017
|update = Invention Batch 2 Launch
|members = Yes
|quest = No
|location = Invention Guild
|actions = Manage, Withdraw products, Modify, Remove
|examine = It's like a unportable sawmill, portable sawmill.
|map = no
|configname = invent_machine_sawmill_1
|id = 109771
}}
{{Calcvalue|set={#expr:{GEP¦Saw¦10}+{matcost¦Direct components¦raw}*10+{matcost¦Simple parts¦raw}*150+{matcost¦Crafted parts¦raw}*150} }}
The plank maker is a machine that can be built in the Invention Guild basement at level 99 Invention. It automatically converts logs into planks, even while the player is offline. The plank maker does not incur the normal coin cost for converting logs to planks.

Every hour, on the hour, the plank maker will process up to 13 items deposited in it, consuming up to 225 machine charge. Building it requires 30 of the power allotment supplied by the generator. It can hold up to 2,500 items over the three input slots. Researching the plank maker blueprint awards 153,526 Invention experience.

Once the plank maker has processed some logs, the resulting planks may be withdrawn via the machine management interface.

At level 117 Invention, the plank maker can be upgraded to the high capacity plank maker.

==Profit==
{{See also|Calculator:Construction/Plank making}}
{{#vardefine:mce|{{#expr:{{GEP|Divine charge}} / 3000 * 225 / 13}}}}
The plank maker processes 13 items per hour at a cost of 225 machine charge. Thus, each item costs {{#expr: 225 / 13 round 1}} machine charge to process - an equivalent of {{NoCoins|{{GEP|Divine charge}}/3000 * 225 / 13 round 1|c}} per item.

The plank maker processes {{#expr: 24 * 13}} items per day at a cost of {{fe|225 * 24}} machine charge (approximately {{#expr: 225 * 24 / 3000 round 1}} divine charges). When completely filled, it will take 8 days 1 hour to process the 2,500 input items, using {{fe| 225 * (24 * 8 + 1)}} machine charges (approximately {{#expr: 225 * (24 * 8 + 1) / 3000 round 1}} divine charges).
{| class="wikitable sortable align-left-1 align-left-2" style="text-align:right;"
! rowspan="2" | Log<br/>(Value)
! rowspan="2" | Plank<br/>(Value)
! rowspan="2" | Profit via<br/>sawmill
! colspan="4" | Profit via machine
|-
! Per plank
! Hourly
! Daily
! Weekly
|-
| {{plink|Logs}}<br/>({{coins|{{GEP|Logs}}}})
| {{plink|Plank}}<br/>({{coins|{{GEP|Plank}}}})
| {{coins|{{GEP|Plank}} - {{GEP|Logs}}}}
| {{coins|{{GEP|Plank}} - {{GEP|Logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Plank}} - {{GEP|Logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Plank}} - {{GEP|Logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Plank}} - {{GEP|Logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Oak logs}}<br/>({{coins|{{GEP|Oak logs}}}})
| {{plink|Oak plank}}<br/>({{coins|{{GEP|Oak plank}}}})
| {{coins|{{GEP|Oak plank}} - {{GEP|Oak logs}}}}
| {{coins|{{GEP|Oak plank}} - {{GEP|Oak logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Oak plank}} - {{GEP|Oak logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Oak plank}} - {{GEP|Oak logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Oak plank}} - {{GEP|Oak logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Willow logs}}<br/>({{coins|{{GEP|Willow logs}}}})
| {{plink|Willow plank}}<br/>({{coins|{{GEP|Willow plank}}}})
| {{coins|{{GEP|Willow plank}} - {{GEP|Willow logs}}}}
| {{coins|{{GEP|Willow plank}} - {{GEP|Willow logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Willow plank}} - {{GEP|Willow logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Willow plank}} - {{GEP|Willow logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Willow plank}} - {{GEP|Willow logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Teak logs}}<br/>({{coins|{{GEP|Teak logs}}}})
| {{plink|Teak plank}}<br/>({{coins|{{GEP|Teak plank}}}})
| {{coins|{{GEP|Teak plank}} - {{GEP|Teak logs}}}}
| {{coins|{{GEP|Teak plank}} - {{GEP|Teak logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Teak plank}} - {{GEP|Teak logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Teak plank}} - {{GEP|Teak logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Teak plank}} - {{GEP|Teak logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Maple logs}}<br/>({{coins|{{GEP|Maple logs}}}})
| {{plink|Maple plank}}<br/>({{coins|{{GEP|Maple plank}}}})
| {{coins|{{GEP|Maple plank}} - {{GEP|Maple logs}}}}
| {{coins|{{GEP|Maple plank}} - {{GEP|Maple logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Maple plank}} - {{GEP|Maple logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Maple plank}} - {{GEP|Maple logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Maple plank}} - {{GEP|Maple logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Acadia logs}}<br/>({{coins|{{GEP|Acadia logs}}}})
| {{plink|Acadia plank}}<br/>({{coins|{{GEP|Acadia plank}}}})
| {{coins|{{GEP|Acadia plank}} - {{GEP|Acadia logs}}}}
| {{coins|{{GEP|Acadia plank}} - {{GEP|Acadia logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Acadia plank}} - {{GEP|Acadia logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Acadia plank}} - {{GEP|Acadia logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Acadia plank}} - {{GEP|Acadia logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Mahogany logs}}<br/>({{coins|{{GEP|Mahogany logs}}}})
| {{plink|Mahogany plank}}<br/>({{coins|{{GEP|Mahogany plank}}}})
| {{coins|{{GEP|Mahogany plank}} - {{GEP|Mahogany logs}}}}
| {{coins|{{GEP|Mahogany plank}} - {{GEP|Mahogany logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Mahogany plank}} - {{GEP|Mahogany logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Mahogany plank}} - {{GEP|Mahogany logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Mahogany  plank}} - {{GEP|Mahogany logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Yew logs}}<br/>({{coins|{{GEP|Yew logs}}}})
| {{plink|Yew plank}}<br/>({{coins|{{GEP|Yew plank}}}})
| {{coins|{{GEP|Yew plank}} - {{GEP|Yew logs}}}}
| {{coins|{{GEP|Yew plank}} - {{GEP|Yew logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Yew plank}} - {{GEP|Yew logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Yew plank}} - {{GEP|Yew logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Yew plank}} - {{GEP|Yew logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Magic logs}}<br/>({{coins|{{GEP|Magic logs}}}})
| {{plink|Magic plank}}<br/>({{coins|{{GEP|Magic plank}}}})
| {{coins|{{GEP|Magic plank}} - {{GEP|Magic logs}}}}
| {{coins|{{GEP|Magic plank}} - {{GEP|Magic logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Magic plank}} - {{GEP|Magic logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Magic plank}} - {{GEP|Magic logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Magic plank}} - {{GEP|Magic logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Elder logs}}<br/>({{coins|{{GEP|Elder logs}}}})
| {{plink|Elder plank}}<br/>({{coins|{{GEP|Elder plank}}}})
| {{coins|{{GEP|Elder plank}} - {{GEP|Elder logs}}}}
| {{coins|{{GEP|Elder plank}} - {{GEP|Elder logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Elder plank}} - {{GEP|Elder logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Elder plank}} - {{GEP|Elder logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Elder plank}} - {{GEP|Elder logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Eternal magic logs}}<br/>({{coins|{{GEP|Eternal magic logs}}}})
| {{plink|Eternal plank}}<br/>({{coins|{{GEP|Eternal plank}}}})
| {{coins|{{GEP|Eternal plank}} - {{GEP|Eternal magic logs}}}}
| {{coins|{{GEP|Eternal plank}} - {{GEP|Eternal magic logs}} - {{#var:mce}} round 1}}
| {{coins|13 * ({{GEP|Eternal plank}} - {{GEP|Eternal magic logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 13 * ({{GEP|Eternal plank}} - {{GEP|Eternal magic logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 13 * ({{GEP|Eternal plank}} - {{GEP|Eternal magic logs}} - {{#var:mce}}) round 1}}
|}

==Creation==
{{Infobox Recipe
|members = Yes
|ticks = 
|discovery = Plank maker
|skill1 = Invention
|skill1lvl = 99
|skill1boostable = yes
|skill1exp = 3100
|misc2 =  Power required: 30
|mat1 = Saw
|mat1qty = 10
|mat2 = Direct components
|mat2qty = 10
|mat2cost = mat
|mat3 = Simple parts
|mat3qty = 150
|mat3cost = mat
|mat4 = Crafted parts
|mat4qty = 150
|mat4cost = mat
|output1 = Plank maker (machine)
|output1img = Plank maker (icon).png
|output1cost = no
}}

==Products==
{{Uses material list}}

==Update history==
{{UH|
*{{UL|type=patch|update=Woodcutters' Grove & Parcels from the Dead - This Week In RuneScape|date=19 June 2023}}
** Players will now be able to put all primary logs into the machine and receive their respected planks. 

* {{UL|type=ninja|update=TWIR - Violet is Blue Too, Yak Track And More!|date=14 December 2020}}
** Players will now receive log in and update messages whenever their Invention machines have finished processing their inputs, run out of secondary inputs, or run out of charges.
*** These messages can be toggled in the Login Messages or Notification Messages option menus.

* {{UL|type=patch|update=Patch Notes (2 October 2017)|date=2 October 2017}}
** The system that checks for free inventory space when adding or topping-up stacks of an item in the plank maker and potion producing machines has been fixed.

* {{UL|type=update|update=Invention Batch 2 Launch|date=18 September 2017}}
** Added to game.
}}

{{Machines}}
