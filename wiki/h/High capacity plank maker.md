# High capacity plank maker

Bron: https://runescape.wiki/w/High_capacity_plank_maker (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37326664 · 2026-12-05

{{Infobox Scenery
|name = High capacity plank maker
|image = High capacity plank maker.png
|release = 18 September 2017
|update = Invention Batch 2 Launch
|members = Yes
|quest = No
|location = Invention Guild
|options = Manage, Withdraw products, Modify, Remove
|examine = It's like an unportable sawmill, portable sawmill.
|map = no
|configname = invent_machine_sawmill_2
|id = 109772
}}
The high capacity plank maker is a machine that can be built in the Invention Guild basement at level 117 Invention. It is an upgraded version of the plank maker. It automatically converts logs into planks, even while the player is offline. The plank maker does not incur the normal coin cost for converting logs to planks.

Every hour, on the hour, the high capacity plank maker will process up to 40 items deposited in it, consuming up to 600 machine charge. Building it requires 65 of the power allotment supplied by the generator. It can hold up to 7,500 items over the three input slots. Researching the high capacity plank maker blueprint awards 256,568 Invention experience.

Once the plank maker has processed some logs, the resulting planks may be withdrawn via the machine management interface.

After all the logs have been processed, the chatbox will display the message {{RSFont|colour=lime|Your High capacity plank maker has finished converting all input items.}}

==Profit==
{{See also|Calculator:Construction/Plank making}}
{{#vardefine:mce|{{#expr:{{GEP|Divine charge}} / 3000 * 600 / 40}}}}
The high capacity plank maker processes 40 items per hour at a cost of 600 machine charge. Thus, each item costs {{#expr: 600 / 40 round 1}} machine charge to process - an equivalent of {{NoCoins|{{GEP|Divine charge}}/3000 * 600 / 40 round 1|c}} per item.

The high capacity plank maker processes {{#expr: 24 * 40}} items per day at a cost of {{fe|600 * 24}} machine charge (approximately {{#expr: 600 * 24 / 3000 round 1}} divine charges). When completely filled, it will take 7 days and 20 hours to process the 7,500 input items, using {{fe| 600 * (24 * 7 + 20)}} machine charges (approximately {{#expr: 600 * (24 * 7 + 20) / 3000 round 1}} divine charges).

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
| {{coins|40 * ({{GEP|Plank}} - {{GEP|Logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Plank}} - {{GEP|Logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Plank}} - {{GEP|Logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Oak logs}}<br/>({{coins|{{GEP|Oak logs}}}})
| {{plink|Oak plank}}<br/>({{coins|{{GEP|Oak plank}}}})
| {{coins|{{GEP|Oak plank}} - {{GEP|Oak logs}}}}
| {{coins|{{GEP|Oak plank}} - {{GEP|Oak logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Oak plank}} - {{GEP|Oak logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Oak plank}} - {{GEP|Oak logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Oak plank}} - {{GEP|Oak logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Willow logs}}<br/>({{coins|{{GEP|Willow logs}}}})
| {{plink|Willow plank}}<br/>({{coins|{{GEP|Willow plank}}}})
| {{coins|{{GEP|Willow plank}} - {{GEP|Willow logs}}}}
| {{coins|{{GEP|Willow plank}} - {{GEP|Willow logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Willow plank}} - {{GEP|Willow logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Willow plank}} - {{GEP|Willow logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Willow  plank}} - {{GEP|Willow logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Teak logs}}<br/>({{coins|{{GEP|Teak logs}}}})
| {{plink|Teak plank}}<br/>({{coins|{{GEP|Teak plank}}}})
| {{coins|{{GEP|Teak plank}} - {{GEP|Teak logs}}}}
| {{coins|{{GEP|Teak plank}} - {{GEP|Teak logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Teak plank}} - {{GEP|Teak logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Teak plank}} - {{GEP|Teak logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Teak plank}} - {{GEP|Teak logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Maple logs}}<br/>({{coins|{{GEP|Maple logs}}}})
| {{plink|Maple plank}}<br/>({{coins|{{GEP|Maple plank}}}})
| {{coins|{{GEP|Maple plank}} - {{GEP|Maple logs}}}}
| {{coins|{{GEP|Maple plank}} - {{GEP|Maple logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Maple plank}} - {{GEP|Maple logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Maple plank}} - {{GEP|Maple logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Maple  plank}} - {{GEP|Maple logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Acadia logs}}<br/>({{coins|{{GEP|Acadia logs}}}})
| {{plink|Acadia plank}}<br/>({{coins|{{GEP|Acadia plank}}}})
| {{coins|{{GEP|Acadia plank}} - {{GEP|Acadia logs}}}}
| {{coins|{{GEP|Acadia plank}} - {{GEP|Acadia logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Acadia plank}} - {{GEP|Acadia logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Acadia plank}} - {{GEP|Acadia logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Acadia plank}} - {{GEP|Acadia logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Mahogany logs}}<br/>({{coins|{{GEP|Mahogany logs}}}})
| {{plink|Mahogany plank}}<br/>({{coins|{{GEP|Mahogany plank}}}})
| {{coins|{{GEP|Mahogany plank}} - {{GEP|Mahogany logs}}}}
| {{coins|{{GEP|Mahogany plank}} - {{GEP|Mahogany logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Mahogany plank}} - {{GEP|Mahogany logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Mahogany plank}} - {{GEP|Mahogany logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Mahogany  plank}} - {{GEP|Mahogany logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Yew logs}}<br/>({{coins|{{GEP|Yew logs}}}})
| {{plink|Yew plank}}<br/>({{coins|{{GEP|Yew plank}}}})
| {{coins|{{GEP|Yew plank}} - {{GEP|Mahogany logs}}}}
| {{coins|{{GEP|Yew plank}} - {{GEP|Yew logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Yew plank}} - {{GEP|Yew logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Yew plank}} - {{GEP|Yew logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Yew  plank}} - {{GEP|Yew logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Magic logs}}<br/>({{coins|{{GEP|Magic logs}}}})
| {{plink|Magic plank}}<br/>({{coins|{{GEP|Magic plank}}}})
| {{coins|{{GEP|Magic plank}} - {{GEP|Magic logs}}}}
| {{coins|{{GEP|Magic plank}} - {{GEP|Magic logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Magic plank}} - {{GEP|Magic logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Magic plank}} - {{GEP|Magic logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Magic  plank}} - {{GEP|Magic logs}} - {{#var:mce}}) round 1}}
|-
| {{plink|Elder logs}}<br/>({{coins|{{GEP|Elder logs}}}})
| {{plink|Elder plank}}<br/>({{coins|{{GEP|Elder plank}}}})
| {{coins|{{GEP|Elder plank}} - {{GEP|Elder logs}}}}
| {{coins|{{GEP|Elder plank}} - {{GEP|Elder logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Elder plank}} - {{GEP|Elder logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Elder plank}} - {{GEP|Elder logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Elder  plank}} - {{GEP|Elder logs}} - {{#var:mce}}) round 1}}

|-
| {{plink|Eternal magic logs}}<br/>({{coins|{{GEP|Eternal magic logs}}}})
| {{plink|Eternal plank}}<br/>({{coins|{{GEP|Eternal plank}}}})
| {{coins|{{GEP|Eternal plank}} - {{GEP|Eternal magic logs}}}}
| {{coins|{{GEP|Eternal plank}} - {{GEP|Eternal magic logs}} - {{#var:mce}} round 1}}
| {{coins|40 * ({{GEP|Eternal plank}} - {{GEP|Eternal magic logs}} - {{#var:mce}}) round 1}}
| {{coins|24 * 40 * ({{GEP|Eternal plank}} - {{GEP|Eternal magic logs}} - {{#var:mce}}) round 1}}
| {{coins|7 * 24 * 40 * ({{GEP|Eternal plank}} - {{GEP|Eternal magic logs}} - {{#var:mce}}) round 1}}
|}

==Creation==
{{Infobox Recipe
|questReq = None
|members = Yes
|ticks = 
|skill1 = Invention
|skill1lvl = 117
|skill1boostable = Yes
|skill1exp = 7100
|discovery = High capacity plank maker
|misc1 =  Power required: 65
|mat1 = Plank maker (machine)
|mat1img = Plank maker (icon).png
|mat1cost = calcvalue
|mat2 = Precise components
|mat2qty = 20
|mat2cost = mat
|mat3 = Sharp components
|mat3qty = 20
|mat3cost = mat
|mat4 = Living components
|mat4qty = 30
|mat4cost = mat
|mat5 = Crafted parts
|mat5qty = 300
|mat5cost = mat
|output1 = High capacity plank maker
|output1img = High capacity plank maker (icon).png
|output1cost = no
}}

==Money making guide==
{{Mmgsection|Operating high capacity plank maker}}

==Update history==
{{UH|
* {{UL|type=ninja|update=TWIR - Violet is Blue Too, Yak Track And More!|date=14 December 2020}}
** Players will now receive log in and update messages whenever their Invention machines have finished processing their inputs, run out of secondary inputs, or run out of charges.
*** These messages can be toggled in the Login Messages or Notification Messages option menus.

* {{UL|type=update|update=Invention Batch 2 Launch|date=18 September 2017}}
** Added to game.
}}

{{Machines}}
