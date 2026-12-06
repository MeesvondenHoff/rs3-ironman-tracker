# Wealth evaluator

Bron: https://runescape.wiki/w/Wealth_evaluator (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37291627 · 2026-11-23

The wealth evaluator is a system that calculates a player's overall wealth. The wealth evaluator interface can be accessed from the inventory interface by clicking the wealth evaluator icon. 

Unlike other price checkers, it is not limited by 32-bit integers (2,147,483,647). It is likely that the checker uses a <code>long</code> data type, making the maximum wealth value 2<sup>63</sup>-1 (9,223,372,036,854,775,807).

==Wealth breakdown==
The player's wealth in the following areas is calculated:
* Inventory
* Worn Equipment
* Bank
** This area can be expanded to show each individual bank tab.
* Grand Exchange (offers and collection)
* Follower (such as Beast of Burden)
* Money pouch
* Bond pouch
* Currency pouch
* Keepsake box
* Lent items
* Items held by Death
* Miscellaneous. This includes the following:{{CiteReddit|url=https://www.reddit.com/r/runescape/comments/1cm894a/rellekka_area_graphical_ingame_calendar_update/l2zf1le/?context=2|author=Mod Sukotto|date=7 May 2024|title=Rellekka Area Graphical & In-Game Calendar Update - This Week In RuneScape|archivedate=7 May 2024|archiveurl=https://archive.ph/fHH9V}}
** Herb bag
** Bait box
** Wood box
** Focus storage (and the active ritual focus)
** Seed bag
** Archaeological soil box
** Material storage container
** Nexuses
** Water filtration system in Het's Oasis
** Plank box
** Invention machines
** Treasure chest (Carnillean Rising)
** Gizmo bag
** Slayer helmet stand on Anachronia
** Metal bank
** Furniture storage

==Excluded locations==
The following locations are not checked by the wealth evaluator:
* Player-owned house, for example costume room contents
* Tool leprechauns
* Managing Miscellania cash or resources
* Diango's Item Retrieval
* Resource plot, e.g. crops, compost bins, matured ale in vats
* Containers - the value does not reflect the contents:
** Rune essence pouches (any pure essence contained is not counted)
** Resource crates 
** Gem bag (25,000 - gems not counted)
** Ore box (box itself is counted, but any ores contained are not counted)
* Bound items in Dungeoneering
* Eluned's crystal store
* Elite dungeon chest
* Sophanem slayer dungeon chest
* Hidey-holes, used to store items required in emote clues during Treasure Trails
* Ritual chest
* Flower basket contents
* Chests that store boss loot, such as Amascut, the Devourer's Treasure

==Valuation anomalies==
Several items display unexpected value in the wealth evaluator:
* A zaryte bow that is not fully charged is valued at {{NoCoins|900000|c}} rather than the GE price (currently {{NoCoins|{{GEP|Zaryte bow}}|c}}) less the cost of recharging.
* Superior scrimshaws are valued at {{NoCoins|100000|c}}, regardless of the value of the corresponding scrimshaw.
* All 3 versions of the TokHaar-Kal are valued at {{NoCoins|6000000|c}} in the death interface, but only {{NoCoins|100000|c}} in the wealth evaluator.
* The superior Leviathan ring is valued at {{NoCoins|90000|c}} in the death interface value, but {{NoCoins|100000|c}} in the wealth evaluator.
* The dragon defender is valued at {{NoCoins|90000|c}} in the death interface value, but only {{NoCoins|1|c}} in the wealth evaluator.
* A Santa hat with beard is valued at only {{NoCoins|160|c}} untradable wealth, despite being readily converted into a Santa hat currently valued at {{NoCoins|{{GEP|Santa_hat|c}}|c}} in the GE.
* The value of untradeable potions according to the wealth evaluator (when the option "include untradeable wealth" is activated) is extremely low. For example, a flask with 3 sips of overload is valued at {{NoCoins|220|c}}, even though the ingredients to make it cost over {{NoCoins|50000|c}}.
* Glacor remnants have no examination value while in the evaluator {{NoCoins|10000|c}} are calculated for each remnant.

==Historical==
{{Historical article|update=This Week In RuneScape: Dailies & Distractions & Diversions Week Begins!}}
{{Infobox Item
|name = Wealth evaluator
|image = 
|release = 17 March 2014
|update = Mahjarrat Memories, Circus Improvements and More!
|members = No
|quest = No
|tradeable = No
|equipable = No
|stackable = No
|disassembly = No
|actions = Activate, Destroy
|value = 1
|alchable = No
|destroy = You will have to purchase another wealth evaluator from Solomon's Store.
|kept = alwaysinclwild
|store = 35 (32 for members)
|currency = RuneCoins
|examine = Activate this item to find out your overall wealth.
|weight = 0.453
|configname = mtx58_wealth_evaluator
|id = 30990
}}

Previously, the wealth evaluator was purchasable and allowed for unlimited use for 2 weeks (14 days after midnight (UTC) on the day of activation). This duration could be extended for each wealth evaluator bought for up to 6 months. It could be permanently unlocked for the cost of 480 RuneCoins in members and 533 RuneCoins in free-to-play or 3 bonds. 

The wealth evaluator became free for all players on 26 April 2021.

{{clear}}

==Gallery==

==Update history==
{{UH|
* {{UL|type=update|update=Rellekka Graphical & In-game Calendar Update - This Week In RuneScape|date=7 May 2024}}
** Made improvements to the Wealth Evaluator:
*** Added a "Miscellaneous" row that gives the wealth within miscellaneous inventories, such as the Metal bank, Archaeology Material storage, etc.
*** Removed the Treasure Chest row from the interface and replaced it with the Currency pouch.
*** Added the ability to see the wealth values for Bank tabs.
*** General interface polish: the interface and text within is now larger, and colouring is applied to wealth values (matching the Currency Pouch and Grand Exchange).
    
* {{UL|type=patch|update=This Week In RuneScape: Dailies & Distractions & Diversions Week Begins!|date=26 April 2021}}
** The Wealth Evaluator is now free for all players

* {{UL|type=patch|update=Patch Notes (13 January 2020)|date=13 January 2020}}
** Untradeable is now spelt correctly in the Wealth Evaluator interface.

* {{UL|type=patch|update=Patch Notes (9 September 2019)|date=9 September 2019}}
** Players are now able to purchase or rent the wealth evaluator again.

* {{UL|type=patch|update=Patch Notes (21 May 2018)|date=21 May 2018}}
** Ice dyed augmented Seren godbow, Zaros godsword and Staff of Sliske will now show their correct value in the wealth evaluator.

* {{UL|type=patch|update=Patch Notes (3 April 2018)|date=3 April 2018}}
** The ice-dyed variants of the Staff of Sliske, Seren Godbow, and Zaros Godsword will now correctly show their untradeable wealth value in the wealth evaluator interface.

* {{UL|type=patch|update=Patch Notes (23 October 2017)|date=23 October 2017}}
** Filled rune pouches now show the correct value in the wealth evaluator.

* {{UL|type=patch|update=Patch Notes (16 January 2017)|date=16 January 2017}}
** Augmented Telos weapons now show their correct value in the Wealth Evaluator.

* {{UL|type=patch|update=Patch Notes (12 December 2016)|date=12 December 2016}}
** Renting or purchasing the Wealth Evaluator will no longer disable keybinds.

* {{UL|type=ninja|update=Patch Notes (13 June 2016)|date=13 June 2016}}
** Augmented items are now accounted for on the wealth evaluator (if the untradeable wealth option is turned on)

* {{UL|type=ninja|update=Patch Notes (4 April 2016)|date=4 April 2016}}
** Wealth evaluator announcements are no longer displayed if the announcer is on your Ignore List.

* {{UL|type=patch|update=Patch Notes (14 April 2014)|date=14 April 2014}}
** The price calculated by the wealth evaluator for several degradeable and tradeable items now more accurately reflects their value.
*** Previously, the evaluator showed the initial Grand Exchange value of degraded items.

* {{UL|type=update|update=Mahjarrat Memories, Circus Improvements and More!|date=17 March 2014}}
** Added to game.
}}

==Trivia==
* The wealth evaluator's inventory icon shows that it is an {{WP|abacus}}.
* The evaluator does not let muted players announce their wealth in Friends Chats or Clan Chats, although it does in Local Chat.
* Broadcasting wealth locally uses the Quick Chat icon (), but the phrase cannot be found on Quick Chat when searched.
* Before the evaluator became free for all players, permanently unlocking the evaluator gave two messages: "You have purchased a permanent unlock for the wealth evaluator." and "You have permanently unlocked the wealth evaluator."
* Before the evaluator became free for all players, when there was less than 24 hours remaining, the border around the icon turned red.

==References==
{{Reflist}}

{{Interface}}
{{Solomon's General Store}}
