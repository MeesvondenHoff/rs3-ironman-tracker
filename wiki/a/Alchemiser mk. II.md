# Alchemiser mk. II

Bron: https://runescape.wiki/w/Alchemiser_mk._II (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37289829 · 2026-11-23

{{Otheruses|def=no|an analysis of profitable items to use in the Alchemiser|RuneScape:Grand Exchange Market Watch/Alchemiser#Alchemiser mk. II profit}}
{{Infobox Scenery
|name = Alchemiser mk. II
|image = Alchemiser mk. II.png
|release = 18 September 2017
|update = Invention Batch 2 Launch
|members = Yes
|quest = No
|location = Invention Guild
|options = Manage, Withdraw products, Modify, Remove
|examine = Turns trash into cash.
|map = no
|configname = invent_machine_alcher_2
|id = 109774
}}
The Alchemiser mk. II is a machine that can be built in the Invention Guild basement at level 108 Invention. It automatically casts High Level Alchemy on the items put into it, even while the player is offline. In order to make this version, players need to have first built the Alchemiser.

Every hour, on the hour, the Alchemiser mk. II will process up to 15 items deposited in it, consuming up to 120 machine charges, as well as a nature rune per item. Building it requires 55 of the power allotment supplied by the generator. It can hold up to 3,000 items over the three input slots along with 3,000 nature runes. Researching the Alchemiser mk. II blueprint awards Invention experience.

Once the Alchemiser mk. II has processed some items, the resulting coins may be withdrawn via the machine management interface. However, no Magic experience is awarded. Alchemiser mk. II cannot alchemise items with a Grand Exchange price above 500,000. If the Alchemiser mk. II reaches a full stack of coins in the output, it'll stop production with no error message or chat notification. Additionally, it will stop once it has reached as close to the limit as possible without going over, preventing any possible waste of coins from exceeding the limit.

Players can only have one alchemiser-type machine built at once.

==Analysis==
The Alchemiser mk. II processes 15 items per hour at a cost of 120 machine charge. Thus, each item costs {{#expr: 120 / 15 round 1}} machine charge to process - an equivalent of {{NoCoins|{{GEP|Divine charge}}/3000 * 120 / 15 round 1|c}} per item. The Alchemiser mk. II also requires a nature rune for each item, increasing the cost to {{NoCoins|{{GEP|Divine charge}}/3000 * 120 / 15 + {{GEP|Nature rune}} round 1|c}} per item.

The Alchemiser mk. II processes {{#expr: 24 * 15 }} items per day at a cost of {{fe| 24 * 120}} machine charge (approximately {{#expr: 24 * 120 / 3000}} divine charges).

The Alchemiser mk. II is significantly cheaper to run than the Alchemiser, as the basic Alchemiser additionally requires fire runes (and is of a similar machine charge cost) - each item costs {{NoCoins|{{GEP|Divine charge}}/3000 * 65 / 8 + {{GEP|Nature rune}} + {{GEP|Fire rune|5}} round 1|c}} to alchemise in a basic Alchemiser, a saving of {{NoCoins|{{GEP|Divine charge}}/3000 * (65 / 8 - 120 / 15) + {{GEP|Fire rune|5}} round 1|c}} per item.

Using estimated costs for the upgrade materials, the cost of upgrading to the mk. II is approximately {{NoCoins|{{GEP|Fire battlestaff|10}} + 10*{{Matcost|Pious components|raw}} + 10*{{Matcost|Imbued components|raw}} + 100*{{Matcost|Spiritual parts|raw}}|c}}. You would therefore need to alchemise approximately {{#expr:({{GEP|Fire battlestaff|10}} + 10*{{Matcost|Pious components|raw}} + 10*{{Matcost|Imbued components|raw}} + 100*{{Matcost|Spiritual parts|raw}}) / ({{GEP|Divine charge}}/3000 * (45 / 8 - 120 / 15) + {{GEP|Fire rune|5}}) round 0}} items before profit from the upgraded Alchemiser exceeds the upgrade cost.

==Creation==
{{Infobox Recipe
|questReq = None
|members = Yes
|ticks = 5
|skill1 = Invention
|skill1lvl = 108
|skill1boostable = Yes
|skill1exp = 6650
|discovery = Alchemiser mk. II
|misc1 =  Power required: 55
|mat1 = Alchemiser
|mat1img = Alchemiser (icon).png
|mat1cost = calcvalue
|mat2 = Fire battlestaff
|mat2qty = 10
|mat3 = Pious components
|mat3qty = 10
|mat3cost = mat
|mat4 = Imbued components
|mat4qty = 10
|mat4cost = mat
|mat5 = Spiritual parts
|mat5qty = 100
|mat5cost = mat
|output1 = Alchemiser mk. II
|output1img = Alchemiser mk II (icon).png
|output1cost = no
}}

==Money making guide==
{{Mmgsection|Operating the Alchemiser mk. II}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes: Late-Game Rebalance|date=23 November 2026}}
** Players can now have a max of one Alchemiser, rather than two.
** Alchemiser Mk.2 processes 15 items per hour, down from 25, and holds 3,000 items, down from 5,000.
** Machine charge per processing hour changes from 45 to 65 for Mk.1 and 150 to 120 for Mk.2.
** If you already own an extra Alchemiser, it will stop running. Its items and runes will stay inside of it for you to withdraw before dismantling it.

* {{UL|type=hidden|update=New Foundations & DXP! - This Week In RuneScape|date=13 February 2023}}
** Players can no longer have more than two alchemiser-type machines built in the Invention Guild. If more than two of them were built before the update, the lowest tier ones were removed and their content was sent to the player's bank.

* {{UL|type=ninja|update=TWIR - Violet is Blue Too, Yak Track And More!|date=14 December 2020}}
** Players will now receive log in and update messages whenever their Invention machines have finished processing their inputs, run out of secondary inputs, or run out of charges.
*** These messages can be toggled in the Login Messages or Notification Messages option menus.

* {{UL|type=patch|update=This Week In RuneScape - 14/09/20#Patch Notes|date=14 September 2020}}
** Untradeable items can no longer be duped using the Alchemiser Machine.

* {{UL|type=hotfix|update=Patch Notes (8 January 2018)|date=21 December 2017}}
** Players can no longer place augmented items into an auto-alcher machine, as this causes them to lose their perks and item XP when the item is removed.

* {{UL|type=update|update=Invention Batch 2 Launch|date=18 September 2017}}
** Added to game.
}}

==Trivia==
* The Alchemiser mk. II continues to process even if the player has run out of membership.

{{Machines}}
