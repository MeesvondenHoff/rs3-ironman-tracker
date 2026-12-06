# Portable fletcher

Bron: https://runescape.wiki/w/Portable_fletcher (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37296378 · 2026-11-25

{{R2Rbox/mtx}}
{{Multi Infobox
|text1 = Item
|item1 = {{Infobox Item
|name = Portable fletcher
|image = 
|release = 13 July 2015
|update = Raids - The Liberation of Mazcab
|removal = 23 November 2026
|removalupdate = The Week Ahead: Ghrazi Blood Knights 4k, Late Game Rebalance & MTX Item Cleanup
|members = No
|quest = No
|tradeable = Yes
|equipable = No
|stackable = Yes
|disassembly = No
|actions = Deploy, Extend existing, Destroy, Examine
|value = 500
|alchable = No
|destroy = Are you sure you wish to destroy your Treasure Hunter prize? You can't reclaim it!
|kept = alwaysinclwild
|exchange = gemw
|examine = A portable fletcher, for your on-the-go fletching needs.
|weight = 0
|configname = trh63_fletching_obj
|id = 35227
}}
|text2 = Scenery
|item2 = {{Infobox Scenery
|version1 = Fletch
|version2 = Ammo
|version3 = String
|name = Portable fletcher
|image =  
|release = 13 July 2015
|update = Raids - The Liberation of Mazcab
|members = No
|quest = None
|location = Varies
|actions1 = Fletch, Ammo, String, Configure, Examine
|actions2 = Ammo, Fletch, String, Configure, Examine
|actions3 = String, Fletch, Ammo, Configure, Examine
|examine = A portable fletcher, for your on-the-go fletching needs.
|map = no
|configname1 = trh63_fletching_loc_fletch
|id1 = 106598
|configname2 = trh63_fletching_loc_ammo
|id2 = 106599
|configname3 = trh63_fletching_loc_string
|id3 = 106600
}}
}}

A portable fletcher was a portable skilling station for Fletching. It lasted a total of 5 minutes after it was deployed; this duration could be extended by right-clicking additional portable fletchers in the backpack.

The portable fletcher had a 3 {{x}} 3 area of effect after being interacted with (such as by clicking it once); any type of Fletching that was done within this area then received a series of bonuses. This effect ended when the portable disappeared or when the player clicked on a different portable. The effect could last indefinitely if the portable's duration continued to be extended:

* an additional 10% experience boost.
* a 10% chance to save logs when fletching bows from logs up to elder logs; this effect also applied when fletching protean logs.
* a 10% chance to save arrowheads and headless arrows when making arrows.
* a 10% chance to save unfinished bolts and feathers when making bolts.
* a 10% chance to save dart tips and feathers when making darts.
* a 10% chance to save dinarrows and resonant anima when imbuing Elder God arrows.
* a 10% chance to save all resources when tipping bolts. This included all bane ammunition, ascension shards, broad arrows, and adding gem bolt tips to bakriminel bolts. 
* a 10% chance to string two bows at once with the message: {{RSFont|The portable fletcher helps you string 2 items at once.|color=#feaf00}}.
* a 10% chance when building unstrung crossbows to build two at once, as well as a chance to save resources. If both effects activated at the same time, the resource saving would only apply to one item.
* a 10% chance to save bamboo and golden bamboo when bundling.

The chance of these effects were doubled while the player was wearing a Brooch of the Gods. These effects stacked with other fletching benefits such as the Ranger's Workroom.

Some Fletching items such as bolas, brutal arrows, kebbit bolts, and sagaie were not recognised and the portable fletcher would not provide any effects or bonuses while fletching these items.

Saving materials would leave them in the player's inventory and generate the following message: {{RSFont|The portable fletcher saves you some resources.|color=#feaf00}} or {{RSFont|The portable fletcher saves you a log.|color=#feaf00}}" The fletched product would be sent to the player's bank if saving resources resulted in not having enough inventory space to receive it.

Which fletching screen opened depended on the items in a player's inventory. For example, when selecting the fletch option with a protean log in the inventory, it would open the protean log Fletching interface, while a magic log would open the fletching inventory interface displayed when fletching a log.

The right-click option to "Configure" the portable fletcher would allow the player to change the left-click option, removing the need to always right-click to select the desired fletching method. This could knock off 1–2 seconds per inventory while training.

==Drop sources==
{{Drop sources|Portable fletcher}}

==Update history==
{{UH|
* {{UL|type=update|update=The Week Ahead: Ghrazi Blood Knights 4k, Late Game Rebalance & MTX Item Cleanup|date=23 November 2026}}
** Removed from the game.

* {{UL|type=hidden|update=Shooting Star Refresh - This Week In RuneScape|date=16 December 2024}}
** Changed the cursor for the "Fletch" and "String" options to use the fletching cursor rather than the default.

* {{UL|type=patch|update=WildyWyrm Flash Event and Valentines - This Week In RuneScape|date=5 February 2024}}
** Fixed an error in the chat message pop up when using a Portable Fletcher to create bows and crossbows.

* {{UL|type=patch|update=Update:Community Hitlist and Necromancy Embargo - This Week In RuneScape|date=22 January 2024}}
** In response to feedback, the fletching workbench and portable fletcher's Ammo option now prioritises tipping headless arrows over feathering arrow shafts, imbuing essence over tipping Dinarrows, and the Fletch option prioritises standard Logs over Protean Logs.

* {{UL|type=patch|update=Dead and Buried Launch & Soul Dye Update - This Week In RuneScape|date=17 July 2023}}
** Fletching buffs for saving resources and auto-stringing unstrung bows now have additive percentage chance when multiple buffs with the same effect are active, instead of rolling for each buff separately and choosing the first one to proc (e.g. Crystal Knife and Wergali incense). This more accurately represents the desired outcome of stacking random chance buffs and provides an increased probability for the effect to proc.
** Fixed an issue where the portable fletcher would award the additional XP and consume the resources for stringing two bows at once, but not give an extra strung bow.
** Buffs for saving fletching resources no longer send the extra resources to the bank, instead they are not removed from the inventory. The fletched product will be sent to the bank if saving resources resulted in not having enough space to receive it.
** Saving logs via a buff while fletching an unstrung bow or crossbow stock would previously not subtract an action from the MakeX queue, allowing extras to be fletched within the same queue. Although this can be a useful feature, it has been removed to remain consistent with the other instances where the buff to save fletching resources procs, and to prevent the seemingly-buggy behaviour of the MakeX interface which would not increment a craft in the progress bar and add more time onto the countdown clock. It was also a consideration that a player may not wish to use their saved logs on crafting another of the same item.
** The portable fletcher no longer provides a chance to string two crossbows at once.
** The portable fletcher now allows a chance to save resources when making unstrung crossbows, as well as producing two at once. If both effects proc, saving resources will only apply to one of the fletched items.

* {{UL|type=patch|update=Mobile Lobby Updates & Raptor's Rampage Continues - This Week In RuneScape|date=16 January 2023}}
** Portable skilling locations can no longer be placed on top of Crux Eqal Knights.

* {{UL|type=patch|update=Patch Notes (13 January 2020)|date=13 January 2020}}
** Corrupted magic logs will no longer need to be manually used on a portable fletcher.

* {{UL|type=patch|update=Patch Notes (11 March 2019)|date=11 March 2019}}
** It is now possible to fletch Black stone arrows on a portable fletcher.

* {{UL|type=patch|update=Patch Notes (29 January 2018)|date=29 January 2018}}
** Portable fletchers now default to the 'Tip Bakriminel Bolts' section of the make-x interface.

* {{UL|type=patch|update=Patch Notes (5 February 2018)|date=5 February 2018}}
** On the rare occasion that the Fletching skillcape perk strings a bow for free while using a portable fletcher, which also makes an additional bow, both items are now sent to the bank.

* {{UL|type=patch|update=Patch Notes (23 October 2017)|date=23 October 2017}}
** Bamboo can now be used with a portable fletcher for convenience, but without generating additional resources. This is to ensure that the Waiko grill and portable range saving chances are not affected due to wobbegongs' comparative rarity.

* {{UL|type=patch|update=Patch Notes (26 June 2017)|date=26 June 2017}}
** It is now possible to extend time of existing portables by using the 'Extend Portable' option on your Portable Object.

* {{UL|type=patch|update=Patch Notes (13 March 2017)|date=13 March 2017}}
** Added a configure option to portable braziers, portable crafters and portable fletchers.

* {{UL|type=patch|update=Patch Notes (12 December 2016)|date=12 December 2016}}
** The portable fletcher bonus now functions correctly when tipping bolts.

* {{UL|type=patch|update=Patch Notes (11 January 2016)|date=11 January 2016}}
** Fletching challenges will now increment correctly when double stringing using a portable fletcher.

* {{UL|type=patch|update=Patch Notes (14 September 2015)|date=14 September 2015}}
** The Portable Fletcher will now correctly save magic logs when fletching shieldbows.

* {{UL|type=update|update=Raids - The Liberation of Mazcab|date=13 July 2015}}
** Added to game.
}}

==Trivia==
* There was a bug where stringing two bows at once only counted as one for a stringing bows daily challenge. This was fixed.
* While having a protean log in your inventory, the portable fletcher would only show the protean fletching interface.
* Sometimes, making bolts did not work with the fletcher. To fix it, right click and select the ammo option.
* As of 6 June 2016, checking the duration of a portable skill station would no longer interrupt skilling actions. This action could also be done remotely.
* It was only required to use the portable fletcher once to gain its bonuses, after which as long as the player is standing next to the portable fletcher they would continue to get the bonuses it offers (making it slightly easier using keyboard shortcuts).

{{Portables}}
