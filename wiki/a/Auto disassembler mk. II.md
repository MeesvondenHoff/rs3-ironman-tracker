# Auto disassembler mk. II

Bron: https://runescape.wiki/w/Auto_disassembler_mk._II (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37267685 · 2026-11-13

{{HasCalculator|Calculator:Invention/Auto disassembler}}
{{Infobox Scenery
|name = Auto disassembler mk. II
|image = Auto disassembler mk. II.png
|release = 18 September 2017
|update = Invention Batch 2 Launch
|members = Yes
|quest = No
|location = Invention Guild
|actions = Manage, Withdraw products, Modify, Remove
|examine = Smashes, mashes and sucks. My items will be components in no time!
|map = no
|configname = invent_machine_auto_disassembler_2
|id = 109776
}}
The auto disassembler mk. II is a machine that can be built in the Invention Guild basement at level 81 Invention. It automatically disassembles items put into it, even while the player is offline.

Every hour, on the hour, the auto disassembler will process up to 60 items deposited in it, consuming up to 230 machine charge. Building it requires 40 of the power allotment supplied by the generator. It can hold up to 13,000 items over the three input slots. Researching the auto disassembler mk. II blueprint awards 5300 Invention experience.

Items which are disassembled in batches count towards the item limit  as once per item, not once per batch. For example, arrows are disassembled in batches of 50. This machine can process a maximum of 13,000 arrows, not 650,000.

Once the auto disassembler has processed some items, the resulting materials will be placed in a pouch of components in the output slot. When the pouch is withdrawn, all the materials (including junk) will be added directly to the bag of materials. The auto disassembler also accounts for the player's researched level of junk chance reduction, but the Invention master cape perk does not apply to the machine.

==Analysis==
The auto disassembler mk. II disassembles 60 items per hour at a cost of 230 machine charge. Thus, each item costs {{#expr: 230 / 60 round 1}} machine charge to process - an equivalent of {{NoCoins|{{GEP|Divine charge}}/3000 * 230 / 60 round 1|c}} per item.

The auto disassembler mk. II processes 1,440 items per day at a cost of 5,520 machine charge (just under 2 divine charges). When completely filled, it will take 9 days 1 hour to disassemble the 13,000 input items, using 49,910 machine charges (under 17 divine charges).

===Profit===
Since it is not possible to sell most parts and components on the Grand Exchange, it can be obtuse to figure out how to profit from an auto disassembler.  One possible option is to use the machine to disassemble items for simple parts and then manually build empty divine charges at an Inventor's workbench. Each empty charge costs 20 simple parts, grants 120 Invention experience and sells for {{NoCoins|{{GEP|Divine charge (empty)}}|c}}.

====Archaeology materials====
Another option is to disassemble Archaeology materials for classic components and historic components. Ignoring the cost of padded parts and protective components needed to create them, this gives a value of {{NoCoins|{{GEP|Small crate (classic components)}}/100}} for classic components, and {{NoCoins|{{GEP|Small crate (historic components)}}/100}} for historic components.

Since all materials disassemble into the same amount of special components, namely 15% chance for 1 historic and 4% chance for 1 classic component, the expected hourly output in components is the same for all materials: {{#expr:60*0.16}} historic and {{#expr:60*0.04}} classic components, and thus the cheapest materials are the best for profit.

Junk chance reduction only applies to non-classic/historic components received from disassembling the materials, thus doesn't affect profits. Simple parts produced from disassembling materials may be crafted into empty divine charges for further profit as described above.

==Creation==
{{Infobox Recipe
|questReq = None
|members = Yes
|ticks = 5
|skill1 = Invention
|skill1lvl = 81
|skill1boostable = 1
|skill1exp = 5300
|discovery = Auto disassembler mk. II
|misc1 =  Power required: 40
|mat1 = Auto disassembler
|mat1img = Auto disassembler (icon).png
|mat1cost = calcvalue
|mat2 = Sharp components
|mat2qty = 10
|mat2cost = mat
|mat3 = Head parts
|mat3qty = 100
|mat3cost = mat
|mat4 = Tensile parts
|mat4qty = 200
|mat4cost = mat
|mat5 = Flexible parts
|mat5qty = 200
|mat5cost = mat
|output1 = Auto disassembler mk. II
|output1img = Auto disassembler mk II (icon).png
|output1cost = no
}}

==Gallery==

==Update history==
{{UH|
* {{UL|type=ninja|update=TWIR - Violet is Blue Too, Yak Track And More!|date=14 December 2020}}
** Players will now receive log in and update messages whenever their Invention machines have finished processing their inputs, run out of secondary inputs, or run out of charges.
*** These messages can be toggled in the Login Messages or Notification Messages option menus.
** Auto disassembler machines will now display the correct processing time for items disassembled in batches, such as ammunition.
*** The charge used to process such items will now be correctly calculated and consumed.

* {{UL|type=patch|update=Patch Notes (9 October 2017)|date=9 October 2017}}
** Improved likelihood of receiving low chance components when auto-disassembling while logged in, to better match chances with regular disassembly.

* {{UL|type=update|update=Invention Batch 2 Launch|date=18 September 2017}}
** Added to game.
}}

==Trivia==
* The animation the auto disassembler mk. II has in the Invention Guild shows it disassembling a myriad of superior dragon weapons, even though those cannot be disassembled.

{{Machines}}
