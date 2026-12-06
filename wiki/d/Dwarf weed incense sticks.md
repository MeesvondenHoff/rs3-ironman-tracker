# Dwarf weed incense sticks

Bron: https://runescape.wiki/w/Dwarf_weed_incense_sticks (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37259452 · 2026-11-13

{{Infobox Item
|name = Dwarf weed incense sticks
|image = 
|release = 25 March 2019
|update = Firemaking Week & PvM Revitalisation
|members = Yes
|quest = No
|tradeable = Yes
|equipable = No
|stackable = Yes
|disassembly = Yes
|options = Light, Overload, Use, Drop, Examine
|value = 394
|destroy = Drop
|kept = reclaimable
|examine = Dwarf weed Incense: Each potency level provides a 2% chance to bank items gathered or dropped by monsters.
|weight = 0
|configname = incense_sticks_dwarf
|id = 47714
|exchange = gemw
}}

Dwarf weed incense sticks are incense sticks that are made using the Firemaking skill that provide a stacking buff. They are made by combining infernal yew incense sticks with a clean dwarf weed, requiring level 70 Firemaking to create and use.

Players have a 10% chance to make additional incense stick with the Makes-cense upgrade, or make them twice as fast with the Quick-cense upgrade. Both upgrades can be purchased from Sydekix's Shop of Balance for 30,000 Crux Eqal favour each (total 60,000 for both).

==Effect==
{{Incense sticks effects|Dwarf weed}}

This effect takes precedence over the spring cleaner and signs of the porter, but not other drop cleaners.

==Cost-analysis for use==
{{#vardefine:firstHourCost|{{#expr:{{GEP|Dwarf weed incense sticks|11}}}}}}
{{#vardefine:subsequentCost|{{#expr:{{GEP|Dwarf weed incense sticks|6}}}}}}
{{#vardefine:porterChargeCost|{{#expr:({{GEP|Incandescent energy|120}}*0.975 + {{GEP|Dragonstone necklace}}) / 50}}}}

For the first hour, overloading then using five sticks uses eleven sticks total, or {{NoCoins|{{#var:firstHourCost}}|c}}. Using dwarf weed sticks for one hour after that (or without overloading) requires six sticks total, or {{NoCoins|{{#var:subsequentCost}}|c}}.

Dwarf weed incense stick are more cost effective than signs of the porter if more than {{formatnum:{{#expr:{{#var:firstHourCost}}/{{#var:porterChargeCost}}/0.08 round 0}}}} items are gathered the first hour, or more than {{formatnum:{{#expr:{{#var:subsequentCost}}/{{#var:porterChargeCost}}/0.08 round 0}}}} items are gathered in subsequent hours. These numbers assume signs of the porter VII are made using modified diviner's headwear for a cost per charge of {{NoCoins|{{#var:porterChargeCost}} round 0|c}}.

==Creation==
{{Infobox Recipe
|members = Yes
|ticks = 6
|ticks2 = 3
|ticksnote = With Quick-cense upgrade from Sydekix's Shop of Balance
|skill1 = Firemaking
|skill1lvl = 70
|skill1boostable = yes
|skill1exp = 121.5
|mat1 = Clean dwarf weed
|mat2 = Infernal yew incense sticks
|output1 = Dwarf weed incense sticks
}}

==Production costs==
{{Incense costs|121.5|Yew logs|Dwarf weed|13.8}}

==Disassembly==
{{Disassembly
|level=70
|category=herbed incense sticks
}}

==Update history==
{{UH|
* {{UL|type=patch|update=This Week In RuneScape: Improvements, Fixes & Senntisten Archaeology|date=9 August 2021}}
** Prevented Dwarf weed incense sticks from transporting items to your Bank while in item-restricted areas.

* {{UL|type=patch|update=Patch Notes (19 August 2019)|date=19 August 2019}}
** Quotation marks have been removed from incense examine texts.

* {{UL|type=patch|update=Patch Notes (8 April 2019)|date=8 April 2019}}
** The tool select menu will no longer get stuck when trying to create a single incense stick.

* {{UL|type=patch|update=Patch Notes (1 April 2019)|date=1 April 2019}}
** Noted drops banked by dwarf weed incense will now be converted back to their non-noted forms before hitting the bank.

* {{UL|type=update|update=Firemaking Week & PvM Revitalisation|date=25 March 2019}}
** Added to game.
}}
{{Incense sticks}}
