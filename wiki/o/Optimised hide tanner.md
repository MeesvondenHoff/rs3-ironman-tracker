# Optimised hide tanner

Bron: https://runescape.wiki/w/Optimised_hide_tanner (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37267690 · 2026-11-13

{{Infobox Scenery
|name = Optimised hide tanner
|image = 
|release = 18 September 2017
|update = Invention Batch 2 Launch
|members = Yes
|quest = No
|location = Invention Guild
|options = Manage, Withdraw products, Modify, Remove
|examine = Automatically ensures tanners are never found.
|map = no
|configname = invent_machine_tanner_2
|id = 109768
}}
The optimised hide tanner is a machine that can be built in the Invention Guild basement at level 111 Invention. It is an upgraded version of the automatic hide tanner. It automatically converts hides into leather, even while the player is offline. The optimised hide tanner does not incur the normal coin/rune cost for converting hides into leather.

Every hour, on the hour, the optimised hide tanner will process up to 140 items deposited in it, consuming up to 840 machine charge. Building it requires 50 of the power allotment supplied by the generator. It can hold up to 30,000 items over the three input slots.

Once the optimised hide tanner has processed some hides, the resulting leathers may be withdrawn via the machine management interface.

==Analysis==
The optimised hide tanner processes 140 items per hour at a cost of 840 machine charge. Thus, each item costs {{#expr: 840 / 140 round 1}} machine charge to process - an equivalent of {{NoCoins|{{GEP|Divine charge}}/3000 * 840 / 140 round 1|c}} per item.

The optimised hide tanner processes {{fe|24 * 140}} items per day at a cost of {{fe|840 * 24}} machine charge (approximately {{#expr: 840 * 24 / 3000 round 1}} divine charges). When completely filled, it will take 8 days and 23 hours to process the 30,000 input items, using {{fe| 840 * (24 * 8 + 23)}} machine charges (approximately {{#expr: 840 * (24 * 8 + 23) / 3000 round 1}} divine charges).

===Profit===
{{Hide tanner profits|ph=140|mc=840}}

==Creation==
{{Infobox Recipe
|questReq = None
|members = Yes
|skill1 = Invention
|skill1lvl = 111
|skill1boostable = 
|skill1exp = 6800
|discovery = Optimised hide tanner
|misc1 =  Power required: 50
|mat1 = Automatic hide tanner
|mat1img = Automatic hide tanner (icon).png
|mat1cost = calcvalue
|mat2 = Thread
|mat2qty = 100
|mat3 = Protective components
|mat3qty = 10
|mat3cost = mat
|mat4 = Evasive components
|mat4qty = 10
|mat4cost = mat
|mat5 = Cover parts
|mat5qty = 100
|mat5cost = mat
|output1 = Optimised hide tanner
|output1img = Optimised hide tanner (icon).png
|output1cost = no
}}

==Money making guide==
{{Mmgsection|Operating optimised hide tanner}}

==Update history==
{{UH|
* {{UL|type=ninja|update=TWIR - Violet is Blue Too, Yak Track And More!|date=14 December 2020}}
** Players will now receive log in and update messages whenever their Invention machines have finished processing their inputs, run out of secondary inputs, or run out of charges.
*** These messages can be toggled in the Login Messages or Notification Messages option menus.

* {{UL|type=patch|update=Patch Notes (23 September 2019)|date=23 September 2019}}
** The automatic hide tanner in the Invention Guild will now accept dinosaur hide.

* {{UL|type=update|update=Invention Batch 2 Launch|date=18 September 2017}}
** Added to game.
}}

{{Machines}}
