# Ushabti

Bron: https://runescape.wiki/w/Ushabti (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37256601 · 2026-11-13

{{External|wp}}
{{Infobox Item
|version1 = empty
|version2 = full
|name1 = Ushabti (empty)
|name2 = Ushabti
|image = 
|release = 5 June 2017
|update = Menaphos - The Gates are Open
|members = Yes
|quest = No
|tradeable = No
|stacksinbank2 = No
|equipable = No
|stackable1 = Yes
|stackable2 = No
|disassembly = No
|actions = Check, Destroy
|actions2 = Check, Empty, Destroy
|value = 1
|alchable = No
|destroy = If this is destroyed you will need to purchase another one. If it contains a soul, the soul will be lost and have to be recaptured.
|kept = always
|tooltip = Monster soul captured
|examine = A figurine that has the ability to hold the soul of a Slayer monster.
|weight1 = 0
|weight2 = 0.01
|configname1 = slayer_pod_soul_catcher_empty
|id1 = 40407
|configname2 = slayer_pod_soul_catcher
|id2 = 40408
}}

Ushabti are containers used to trap the souls of Slayer monsters. When killing slayer monsters while holding an empty ushabti in the inventory, there is a chance that it captures the creature's soul, becoming filled. The filled ushabti can be taken to the Sunken Pyramid in Menaphos and placed in either the Chest of Souls or in one of the magical barriers within the dungeon. Monsters killed in the Sunken Pyramid cannot fill ushabti.

If placed in the Chest of Souls, Slayer experience will be granted. The first soul of a creature placed in the chest awards the full Slayer experience and 250 Menaphos reputation in the active district, with each additional soul awarding 25% of the experience only. Turning in all {{Globals|slayer codex creatures}} souls at least once will give a total of 1,786,125‬ Slayer experience and {{formatnum:{{#expr:{{Globals|slayer codex creatures}}*250}}}} reputation. If multiple filled ushabti are held in the inventory, they will be placed in the chest one at a time in the order they are held in the inventory.

Alternatively, placing a filled ushabti in a magical barrier spawns a copy of the creature, which will respawn until removed. Once a creature is placed it cannot be retrieved. In order to place a creature, the player must enter the dungeon in building mode. Doing so awards the same experience as if you had added the ushabti to the Chest of Souls, either granting the full amount for the first time you've added the soul, or, for subsequent deposits of the same type of creature to the Chest of Souls, 25% of the initial value.

At level 120 Slayer, the player has the same capture rate to obtain a soul as if they were on-task without the need to actually be on-task for said monster. There is also a 5% increase in ushabti catch rate after completing the Pharaoh's Folly quest. For further details, see the explanation provided along with the calculator.

An ushabti can be upgraded to a cursed ushabti by combining it with cursed Amascut sand, which has a higher chance of capturing a creature's soul.

If a player has both a binding contract and an ushabti in their inventory, the ushabti will be used if it activated. Otherwise the binding contract will be used.

If a player's inventory is full and has multiple ushabti, a slayer monster's soul cannot be caught. If the inventory only has a single ushabti, the soul can be caught as normal.

==Completionist requirements==
Ushabti placed in either the Chest of Souls or in a magical barrier will count towards filling the Slayer Codex, and therefore count towards fulfilling the requirements for the master quest cape and the trimmed completionist cape. This will consume the full ushabti, meaning that the player will need to obtain another soul should they wish to place it elsewhere. 

{{#vardefine:slayer_souls_obtainable_at_99|151}}{{#vardefine:minimum_level_to_obtail_all_slayer_souls|117}}At least 110 ushabti are required for the master quest cape, and at least {{Globals|slayer codex creatures}} are required for the trimmed completionist cape. At level 99 Slayer, {{#var:slayer_souls_obtainable_at_99}} souls are obtainable.

==Limits==
{| class="wikitable
! Number of <br>unique souls
! Minimum {{scm|Slayer}} level <br>required
! Free ushabtis <br>from Faiza
! Remaining ushabti required <br>(cost in Slayer points)
|-
| {{#vardefineecho:unique_souls|{{#var:slayer_souls_obtainable_at_99}}}}
| 99
| {{#vardefineecho:free_ushabtis|25}}
| {{#vardefineecho:remaining_ushabtis|{{#expr:{{#var:unique_souls}}-{{#var:free_ushabtis}}}}}} ({{#expr:{{#var:remaining_ushabtis}}*20}})
|-
| {{#vardefineecho:unique_souls|{{Globals|slayer codex creatures}}}}
| {{#var:minimum_level_to_obtail_all_slayer_souls}}
| {{#vardefineecho:free_ushabtis|{{#expr:{{#var:minimum_level_to_obtail_all_slayer_souls}}-99+25}}}}
| {{#vardefineecho:remaining_ushabtis|{{#expr:{{#var:unique_souls}}-{{#var:free_ushabtis}}}}}} ({{#expr:{{#var:remaining_ushabtis}}*20}})
|-
| {{#var:unique_souls}}
| 120
| {{#vardefineecho:free_ushabtis|50}}
| {{#vardefineecho:remaining_ushabtis|{{#expr:{{#var:unique_souls}}-{{#var:free_ushabtis}}}}}} ({{#expr:{{#var:remaining_ushabtis}}*20}})
|}

==Products==
{{Uses material list|Ushabti}}

==Obtaining==
Faiza provides a number of free ushabti depending on the Slayer level. Players earn 25 ushabti for 99 Slayer (required to enter the Sunken Pyramid), one ushabti for each further Slayer level from 100–119, and five for level 120 Slayer, for a total of 50. If players have any earned, but unclaimed ushabti, Faiza will give the players as many as they are owed before proceeding with normal dialogue. A ghostspeak amulet or completion of the hard Morytania achievements is required to speak with her.

Ushabti can be purchased from Slayer Rewards for 20 slayer points each as well as being a possible reward from the Rush of Blood Distraction and Diversion.

==Item sources==
{{Drop sources|Ushabti}}

===Shop locations===
{{Shop locations list|Ushabti}}

==Chance of capturing a soul==
{{Ushabti calculator}}

The chance of capturing a soul can be calculated as such:{{CiteTwitter|url=https://twitter.com/JagexShauny/status/1158713575260794880|author=Mod Shauny|date=6 August 2019|accessdate=6 August 2019|quote=So with @JagexDaze's blessing I've worked with @RSWiki to bring you a calculator to help you figure out your actual chance to capture a Slayer creature in your Ushabti!|archiveurl=http://archive.fo/VzJoI|archivedate=6 August 2019}}

;Steps
After each step, truncate the resulting number (remove any decimal places).
# Calculate the base <code>target</code> from the difference between the player's Slayer level (base level, ignore boosts) and the monster's Slayer level:
#* If the player's Slayer level is lower than the monster's Slayer level, set <code>target</code> to 1,000.
#* Otherwise, set <code>target</code> to <math>5 \times (player - monster)^2</math> - i.e. square the difference, then multiply by 5.
#* If <math>(5 \times (player - monster)^2) < 1000</math> then set <code>target</code> to 1,000.
#* Note that some monsters (primarily those with no Slayer level required to damage) have a faux Slayer level applied for the purpose of calculating ushabti capture chance. These levels are listed on Slayer Codex, and are provided in the calculator below.
# If the monster is the player's current Slayer assignment OR the player has 120 Slayer:
#* If the player has a corrupted slayer helmet equipped or has it placed in the tier 3 slayer lodge on Anachronia, multiply <code>target</code> by 1.05.
#* For clarity, the corrupted helm is active if the player is 120 Slayer but not on-task.
# If the monster is not the player's current Slayer assignment AND the player does not have 120 Slayer, halve <code>target</code>, capping it at a minimum of 1,000 (i.e. set <code>target</code> to <math>\text{max}(1000, target/2)</math>).
# If the player is using a cursed ushabti, multiply <code>target</code> by 1.5.
# If the player has built a tier 2+ guardhouse in Fort Forinthry, multiply <code>target</code> by 1.05.
# If the player has completed Pharaoh's Folly, multiply <code>target</code> by 1.05.
# Any additional boosts, such as the 10% Summer Escape boost, are added here (multiply <code>target</code> by 1.1).
# Finally, roll an integer between 0 and 500,000. If roll is below <code>target</code>, the soul is captured.
#* This effectively makes <code>target</code> the numerator of a fraction where 500,000 is the denominator.

;Mathematically
Alternatively, purely mathematically:

<math>\begin{align}
catch\ numerator & = \Bigg\lfloor \bigg\lfloor \Big\lfloor \text{max} (1000, \big\lfloor \text{max} (1000, base ) \times helmet \big\rfloor \times task )\Big\rfloor \times cursed \bigg\rfloor \times limited \Bigg\rfloor \\
catch\ chance & = catch\ numerator / 500,000 \\
\\
\mbox{where} & \\
\\
player & = \mbox{Player Slayer level} \\
monster & = \mbox{Monster Slayer level} \\
base & = \begin{cases}
5 \times (player - monster)^2, & \mbox{if } player > monster \\
1000, & \mbox{otherwise}
\end{cases} \\
helmet & = \begin{cases}
1.05, & \mbox{if on-task or level 120 Slayer and a corrupted slayer helm is active} \\
1, & \mbox{otherwise}
\end{cases} \\
task & = \begin{cases}
1, & \mbox{if on-task or level 120 Slayer} \\
0.5, & \mbox{otherwise}
\end{cases} \\
cursed & = \begin{cases}
1.5, & \mbox{if using a cursed ushabti} \\
1, & \mbox{otherwise}
\end{cases} \\
limited & = \begin{cases}
1.1, & \mbox{if a limited time event (e.g. Summer Escape) is active} \\
1, & \mbox{otherwise}
\end{cases}
\end{align}</math>

==Transcript==
{{Hastranscript}}

==Update history==
{{UH|
* {{UL|type=patch|update=Gate of Elidinis Patch Week - This Week In RuneScape|date=30 September 2024}}
** Fixed an issue that changed the imperial mage akh into imperial guard akh when capturing its soul with ushabtis. Players can now capture the imperial mage akh and store their soul within the Sunken Pyramid.

* {{UL|type=patch|update=Cookbook And Progression Wrapup Update - This Week In RuneScape|date=25 March 2024}}
** Ushabtis containing a rock slug soul now doesn't contain any typos in its tooltip.
*** "Rockslug" was changed to "Rock slug".

* {{UL|type=patch|update=Unwelcome Guests Slayer Content - This Week In RuneScape|date=11 April 2023}}
** Fixed the issue of incorrect souls being captured by ushabtis.

* {{UL|type=ninja|update=This Week In RuneScape - 26/10/20#Patch Notes|date=26 October 2020}}
** Monsters with multiple variants will now consistently spawn as those variants when newly placed in the Personal Slayer Dungeon.
*** This includes bears, blue dragons, cave crawlers, banshees, crawling hands, infernal mages, aberrant spectres, kurasks, desert lizards, zygomites, suqah, spiritual warriors, rangers and mages, jadinkos and tormented demons.

* {{UL|type=hotfix|update=Patch Notes (10 February 2020)|date=10 February 2020}}
** Living rock creatures' souls can once again be captured in ushabtis without being on a Slayer task to kill them.

* {{UL|type=patch|update=Patch Notes (23 September 2019)|date=23 September 2019}}
** Ushabtis now displays the correct soul captured when killing small scarabs.

* {{UL|type=patch|update=Patch Notes (8 April 2019)|date=8 April 2019}}
** Fixed an issue where you couldn't collect ushabti souls or complete Slayer Contracts while on a Mandrith Wilderness Task.

* {{UL|update=Menaphos Birthday Celebrations|date=4 June 2018}}
** Cursed Amascut sand and cursed ushabti are added to the game.

* {{UL|type=patch|update=Patch Notes (4 December 2017)|date=4 December 2017}}
** The capture chance bonus at 200 million Slayer XP is changed to trigger at level 120 Slayer instead, or 104,273,167 XP. There is no bonus at 200 million anymore.

* {{UL|type=patch|update=Patch Notes (31 July 2017)|date=31 July 2017}}
** Emptying an ushabti when carrying multiple now correctly empties the one selected, rather than the first ushabti in the player's backpack.

* {{UL|type=patch|update=Patch Notes (17 July 2017)|date=17 July 2017}}
** Individual ushabtis that contain a soul can now have the soul emptied via a 'Release' option.

* {{UL|type=patch|update=Patch Notes (3 July 2017)|date=3 July 2017}}
** There is now an increased chance to receive a creature's soul if the player has 200 million Slayer XP.
** A three-second delay has been added between catching souls for the Slayer Codex.

* {{UL|type=patch|update=Patch Notes (26 June 2017)|date=26 June 2017}}
** You now have a chance to get ushabtis from the Rush of Blood D&D.

* {{UL|type=patch|update=Patch Notes (12 June 2017)|date=12 June 2017}}
** Icefiends on Ice Mountain now drop souls that can be collected by ushabtis.

* {{UL|update=Menaphos - The Gates are Open|date=5 June 2017}}
** Added to the game
** Corrupted slayer helmets are also added to the game and increase the capture rate by a factor of 1.05 when worn on a task.
}}

==Trivia==
* {{WP|Ushabti}} are figurines that were placed in ancient Egyptian tombs to act as servants in the afterlife.

==References==
{{Reflist}}

{{Sunken Pyramid}}
{{Slayer equipment}}
