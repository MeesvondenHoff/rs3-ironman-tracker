# Auto disassembler

Bron: https://runescape.wiki/w/Auto_disassembler (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37267683 · 2026-11-13

{{Redirect|Disassembler|general information on disassembly|Disassemble}}
{{HasCalculator|Calculator:Invention/Auto disassembler}}
{{Infobox Scenery
|name = Auto disassembler
|image = Auto disassembler.png
|release = 18 September 2017
|update = Invention Batch 2 Launch
|members = Yes
|quest = No
|location = Invention Guild
|actions = Manage, Withdraw products, Modify, Remove
|examine = Smashes, mashes and sucks. My items will be components in no time!
|map = no
|configname = invent_machine_auto_disassembler_1
|id = 109775
}}
{{Calcvalue|set={#expr:{matcost¦Direct components¦raw}*5+{matcost¦Simple parts¦raw}*200+{matcost¦Base parts¦raw}*100+{matcost¦Head parts¦raw}*100} }}
The auto disassembler is a machine that can be built in the Invention Guild basement at level 60 Invention. It automatically disassembles items put into it, even while the player is offline.

Every hour, on the hour (server time), the auto disassembler will process up to 35 items deposited in it, consuming up to 180 machine charge. Building it requires 30 of the power allotment supplied by the generator. It can hold up to 7,500 items over the three input slots. Researching the auto disassembler blueprint grants the player 32,284 Invention experience if researched with the "Perfect" quality. The unlocked junk chance reductions are taken into account, but the Invention master cape perk does not apply to the machine.

Items which are disassembled in batches count towards the item limit  as once per item, not once per batch. For example, arrows are disassembled in batches of 50. This machine can process a maximum of 7,500 arrows, not 375,000.

Once the auto disassembler has processed some items, the resulting materials will be placed in a pouch of components in the output slot. When the pouch is withdrawn, all the materials (including junk) will be added directly to the bag of materials.

At level 81 Invention, the auto disassembler can be upgraded to the auto disassembler mk. II.

This is a good machine for breaking down items for components that you may passively want or need, such as simple components, or junk for B.A.N.K Stander.

Players are unable to place items with an individual value of 500,000 coins or more into the machine.

==Analysis==
The auto disassembler disassembles 35 items per hour at a cost of 180 machine charge. Thus, each item costs {{#expr: 180 / 35 round 1}} machine charge to process - an equivalent of {{NoCoins|{{GEP|Divine charge}}/3000 * 180 / 35 round 1|c}} per item.

The auto disassembler processes 840 items per day at a cost of 4,320 machine charge (approximately 1.5 divine charges). When completely filled, it will take 8 days 23 hours to disassemble the 7,500 input items, using 38,700 machine charges (just under 13 divine charges).

===Profit===
Since it is not possible to sell most parts and components on the Grand Exchange, it can be obtuse to figure out how to profit from an auto disassembler.  One possible option is to use the machine to disassemble items for simple parts and then manually build empty divine charges at an Inventor's workbench. Each empty charge costs 20 simple parts, grants 120 Invention experience and sells for {{NoCoins|{{GEP|Divine_charge_(empty)}}|c}}.

==Creation==
{{Infobox Recipe
|questReq = None
|members = Yes
|ticks = 5
|skill1 = Invention
|skill1lvl = 60
|skill1boostable = 
|skill1exp = 4250
|discovery = Auto disassembler
|misc1 =  Power required: 30
|mat1 = Direct components
|mat1qty = 5
|mat1cost = mat
|mat2 = Simple parts
|mat2qty = 200
|mat2cost = mat
|mat3 = Base parts
|mat3qty = 100
|mat3cost = mat
|mat4 = Head parts
|mat4qty = 100
|mat4cost = mat
|output1 = Auto disassembler
|output1img = Auto disassembler (icon).png
|output1cost = no
}}

==Products==
{{Uses material list}}

==Update history==
{{Update history|
* {{UL|type=ninja|update=TWIR - Violet is Blue Too, Yak Track And More!|date=14 December 2020}}
** Players will now receive log in and update messages whenever their Invention machines have finished processing their inputs, run out of secondary inputs, or run out of charges.
*** These messages can be toggled in the Login Messages or Notification Messages option menus.
** Auto disassembler machines will now display the correct processing time for items disassembled in batches, such as ammunition.
*** The charge used to process such items will now be correctly calculated and consumed.

* {{UL|type=patch|update=Patch Notes (5 August 2019)|date=5 August 2019}}
** Fixed a typo within the auto disassembler info window.

* {{UL|type=patch|update=Patch Notes (9 October 2017)|date=9 October 2017}}
** Improved likelihood of receiving low chance components when auto-disassembling while logged in, to better match chances with regular disassembly.

* {{UL|type=update|update=Invention Batch 2 Launch|date=18 September 2017}}
** Added to game.
}}

{{Machines}}
