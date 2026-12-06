# Skilling pets

Bron: https://runescape.wiki/w/Skilling_pets (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37327103 · 2026-12-05

{{External|os=Pet#Skilling pets}}

Skilling pets are pets that are obtained while training skills. The original 19 skilling pets were released on 22 August 2016, one for each non-combat skill, and 8 more were added on 20 November 2017 for every combat skill. There are currently a total of 29 skilling pets, one for each skill. 

While training, the player has a chance to receive a pet. Free to play players may obtain pets from free to play skills. Skilling pets display the player's experience in the associated skill when they are examined. It is possible to override Summoning familiars with skilling pets. If experience gain is blocked via Nastroth, players are still eligible to receive skilling pets on experience drops.

When a player receives a pet, they get a message, along with a world announcement, and a pet item in their inventory. If the inventory is full, it will go to their bank. If that's full, it will later appear in either the inventory or bank, whichever has room first. To unlock the pet, a player must click on the pet unlock item. It will disappear from their inventory, unlocking the pet in the Pets Interface. To call the pet, a player must open the Customisations interface, go to Pets > Skilling Pets, find it on the list, and click the "Call Pet" button. There are also checkboxes to have the pet "Appear in Menagerie", "Override Familiars", or "Add to summon cycle".

When a player has received and inspected their fifth non-combat skilling pet, they unlock the {{TitleAnchor|t=Jack of Trades|c=#C0C0C0|loc=s|,=c|bg=yes}} title, along with a world announcement. When a player has received and inspected all non-combat skilling pets, they unlock the {{TitleAnchor|t=Jack of All Trades|c=#EDA011|loc=s|,=c}} title, along with a global broadcast. When a player receives their third combat pet, they unlock the title {{TitleAnchor|t=Jack of Blades|c=#C0C0C0|loc=s|,=c|bg=yes}}, along with a world announcement. For obtaining all combat pets, players unlock the title {{TitleAnchor|t=Jack of All Blades|c=#EDA011|loc=s|,=c}}, along with a global broadcast. By obtaining all skilling pets (including for combat skills), the player unlocks the title {{TitleAnchor|t=Master of All|c=#FAB402|loc=s|,=c}}, along with a global broadcast.

Although released with the original 19 skilling pets, Crabbe, the Slayer skill pet, was reclassified as a combat skilling pet when skilling pets were added for combat skills, thus making him a requirement for the Jack of All Blades title instead of the Jack of All Trades title like before the update.

Players were able to submit concepts for the combat skilling pets as part of a competition. The Ninja Team selected their top concepts for each skilling pet and players voted on all new pets, as well as the details for the associated titles.

==Drop formula==
There are two ways of awarding skilling pets: the time-based or experience-based method.{{CiteForum|author=Mod Timbo|url=http://services.runescape.com/m=forum/forums.ws?74,75,692,65973140,goto,1#0|title=Dev Blog: Skilling Pet Chances|forum=Existing Game Content|postdate=15 December 2017|notes=|name=|archiveurl=https://reldo.runescape.wiki/i/25774264|archivedate=17 June 2020}}

Skills that use the time-based method are: Agility, Divination, Firemaking, Fishing, Hunter, Mining, Thieving, and Woodcutting. These skills primarily have chance-based training methods where a player can fail to accomplish any action, such as the roll for logs when chopping a tree.

Skills that use the experience-based method are: Archaeology, Attack, Constitution, Construction, Cooking, Crafting, Defence, Dungeoneering, Farming, Fletching, Herblore, Invention, Magic, Necromancy, Prayer, Ranged, Runecrafting, Slayer, Smithing, Strength, and Summoning.

{{Skill pet calculator}}

===Time-based===
Time value is based on how long it takes to complete an action. Multiply the time value by the skill's virtual level. If the player has 200,000,000 experience in the skill, then add +50 to the skill's virtual level. Divide it all by 50,000,000 to figure out the chance per action.
{| class="wikitable"
!Skill
|-
|Agility
|-
|Divination
|-
|Fishing
|-
|Firemaking
|-
|Hunter
|-
|Mining
|-
|Thieving
|-
|Woodcutting
|}
In a purely mathematical format the chance <math>f</math> of receiving a pet on any particular action is

:<math>f = \frac{T \times S}{50,000,000}</math>

Where:
* <math>T</math> is the amount of game ticks taken per action (see Game ticks per action).
* <math>S</math> is the virtual skill level. At 200 million experience, a flat bonus of 50 is applied to this value.

Agility differs slightly in that the chance is generated upon completing a course lap, and <math>T</math> in this case refers to the estimated completion time of each lap.

In a purely mathematical format the chance <math>c</math> of receiving a pet after <math>H</math> hours of repeating an action is

<math>c=1-(1-{T\times S\over 50,000,000})^{6000\times H\over T}</math>

Where:
* <math>H</math> is the hours that have been spent.

===Experience-based===
Only the base amount of experience is considered when rolling for a skilling pet. The drop chance of a skilling pet is calculated using the base experience that the player has earned in that skill and pre-assigned modifiers based on the table below.
{| class="wikitable"
!Skill
!Modifier
|-
|Archaeology
|40
|-
|Attack
|48
|-
|Constitution
|16
|-
|Construction
|30
|-
|Cooking
|25
|-
|Crafting
|20
|-
|Defence
|48
|-
|Dungeoneering
|25
|-
|Farming
|12
|-
|Fletching 
|20
|-
|Herblore 
|45
|-
|Invention 
|180
|-
|Magic
|48
|-
|Necromancy
|48
|-
|Prayer
|40
|-
|Ranged
|48
|-
|Runecrafting 
|28
|-
|Slayer
|42
|-
|Smithing
|20
|-
|Strength
|48
|-
|Summoning
|23
|}

Multiply the base experience with the player's virtual level (adding +200 if the player has 200,000,000 experience in that skill), then divide that by 50,000,000 multiplied by the modifier for that skill listed above.

In a purely mathematical format the chance <math>f</math> of receiving a pet on any particular action is

:<math>f = \frac{B \times S}{50,000,000 \times M}</math>

Where:
* <math>B</math> is the base experience per action. In Dungeoneering, this is divided by the number of party members per dungeon.
* <math>M</math> is the modifier.
* <math>S</math> is the virtual skill level. At 200 million experience, a flat bonus of 200 is applied to this value.

==Mechanics==
The following items and training methods do not provide any chance of receiving a pet:{{CiteReddit|author=Mod Shauny|url=https://www.reddit.com/r/runescape/comments/4yzntn/skilling_pets_megathread/|title=Skilling Pets - Megathread!|quote=The following items/training methods will not provide a chance at receiving a pet: Silverhawk Boots, Use of Protean Items, D&Ds/Minigames, XP Stars/Lamps, Voice of Seren boosts, Training on the Plots in the Beach, Clan Citadels|date=22 August 2016|archiveurl=http://archive.is/koqOe|archivedate=20 April 2019|notes=|name=}}

* D&Ds/Minigames
* Experience lamps/stars
* Divine locations

Any form of experience boost (below) does not increase the chance of obtaining a skilling pet:

* Experience-boosting sets
* Bonus experience 
* Voice of Seren experience boost

Players can get a pet while using skillchompas and Crystallise.{{CiteReddit|author=Mod Shauny|url=https://www.reddit.com/r/runescape/comments/4yzntn/skilling_pets_megathread/d6rngmw/?context=10000|title=Skilling Pets - Megathread!|quote=[Crystallise] will indeed work for pets!|date=22 August 2016|archiveurl=http://archive.is/i9EmF|archivedate=20 April 2019|notes=|name=}}

If the player's inventory is full, the unlock item will be sent into their bank instead. If the bank is full, it will be delivered to the player as soon as there is space in either of those places.

The chance of obtaining Shamini, the Summoning pet, accounts for the time taken to gather charms.

==Variant skilling pets==
As part of Fresh Start Worlds, players were able to earn halo versions of all skilling pets if the pet was received on a Fresh Start World. They were automatically, when received, given to the player alongside the usual version of the skilling pet in said worlds. The player obtaining the pet on Fresh Start World would keep both versions of the pet after transferring their account to the main game. The player also received a respective halo appearance token, which could be traded a single time to another account up until 6 February 2022 to allow the receiving account to also unlock the halo version of the pet, to be used when the pet is unlocked on that account. There is no halo version of Omen, as Fresh Start Worlds ended before Necromancy was released.

The 2023 Spring Festival event added bunny ear variants of all skilling pets by way of bunny appearance tokens. These returned in the 2024 Easter event with the Specific Skill Pet Bunny appearance token, which allows the player to choose which pet they want to unlock bunny ears for.

==Types of pets==
{| class="wikitable lighttable sortable align-center-4 align-center-5 align-center-6 align-center-7" data-tableid="Achievements list"
! Skill
! Pet
! Unlock item
! Regular
! Halo
! Bunny Ears
! Other
|- data-rowid="{{Achievement ID|Agility - Dojo Mojo}}"
| {{Skill clickpic|Agility}} Agility
| {{plink|Dojo Mojo}}
| {{plink|Dojo Mojo pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Archaeology - Archie}}"
| {{Skill clickpic|Archaeology}} Archaeology
| {{plink|Archie}}
| {{plink|Archie pet}}
| 
| 
| 
| 
|- data-rowid="{{Achievement ID|Attack - Sifu}}"
| {{Skill clickpic|Attack}} Attack
| {{plink|Sifu}}
| {{plink|Sifu pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Constitution - Morty}}"
| {{Skill clickpic|Constitution}} Constitution
| {{plink|Morty}}
| {{plink|Morty pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Construction - Baby Yaga's House}}"
| {{Skill clickpic|Construction}} Construction
| {{plink|Baby Yaga's House}}
| {{plink|Baby Yaga's House pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Cooking - Ramsay}}"
| {{Skill clickpic|Cooking}} Cooking
| {{plink|Ramsay}}
| {{plink|Ramsay pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Crafting - Gemi}}"
| {{Skill clickpic|Crafting}} Crafting
| {{plink|Gemi}}
| {{plink|Gemi pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Defence - Wallace}}"
| {{Skill clickpic|Defence}} Defence
| {{plink|Wallace}}
| {{plink|Wallace pet}}
| 
| 
| 
| {{NA}}
|-
|- data-rowid="{{Achievement ID|Divination - Willow}}"
| {{Skill clickpic|Divination}} Divination
| {{plink|Willow (pet)|pic=Willow (pet) icon|txt=Willow}}
| {{plink|Willow pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Dungeoneering - Gordie}}"
| {{Skill clickpic|Dungeoneering}} Dungeoneering
| {{plink|Gordie}}
| {{plink|Gordie pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Farming - Brains}}"
| {{Skill clickpic|Farming}} Farming
| {{plink|Brains}}
| {{plink|Brains pet}}
| 
| 
| 
| 
|- data-rowid="{{Achievement ID|Firemaking - Bernie}}"
| {{Skill clickpic|Firemaking}} Firemaking
| {{plink|Bernie}}
| {{plink|Bernie pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Fishing - Bubbles}}"
| {{Skill clickpic|Fishing}} Fishing
| {{plink|Bubbles}}
| {{plink|Bubbles pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Fletching - Flo}}"
| {{Skill clickpic|Fletching}} Fletching
| {{plink|Flo}}
| {{plink|Flo pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Herblore - Herbert}}"
| {{Skill clickpic|Herblore}} Herblore
| {{plink|Herbert}}
| {{plink|Herbert pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Hunter - Ace}}"
| {{Skill clickpic|Hunter}} Hunter
| {{plink|Ace}}
| {{plink|Ace pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Invention - Malcolm}}"
| {{Skill clickpic|Invention}} Invention
| {{plink|Malcolm}}
| {{plink|Malcolm pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Magic - Newton}}"
| {{Skill clickpic|Magic}} Magic
| {{plink|Newton}}
| {{plink|Newton pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Mining - Rocky}}"
| {{Skill clickpic|Mining}} Mining
| {{plink|Rocky}}
| {{plink|Rocky pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Necromancy - Omen}}"
| {{Skill clickpic|Necromancy}} Necromancy
| {{plink|Omen}}
| {{plink|Omen pet}}
| 
| {{NA}}
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Prayer - Ghostly}}"
| {{Skill clickpic|Prayer}} Prayer
| {{plink|Ghostly}}
| {{plink|Ghostly pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Ranged - Sparky}}"
| {{Skill clickpic|Ranged}} Ranged
| {{plink|Sparky}}
| {{plink|Sparky pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Runecrafting - Rue}}"
| {{Skill clickpic|Runecrafting}} Runecrafting
| {{plink|Rue}}
| {{plink|Rue pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Slayer - Crabbe}}"
| {{Skill clickpic|Slayer}} Slayer
| {{plink|Crabbe}}
| {{plink|Crabbe pet}}
| 
| 
| 
| 
|- data-rowid="{{Achievement ID|Smithing - Smithy}}"
| {{Skill clickpic|Smithing}} Smithing
| {{plink|Smithy}}
| {{plink|Smithy pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Strength - Kangali}}"
| {{Skill clickpic|Strength}} Strength
| {{plink|Kangali}}
| {{plink|Kangali pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Summoning - Shamini}}"
| {{Skill clickpic|Summoning}} Summoning
| {{plink|Shamini}}
| {{plink|Shamini pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Thieving - Ralph}}"
| {{Skill clickpic|Thieving}} Thieving
| {{plink|Ralph}}
| {{plink|Ralph pet}}
| 
| 
| 
| {{NA}}
|- data-rowid="{{Achievement ID|Woodcutting - Woody}}"
| {{Skill clickpic|Woodcutting}} Woodcutting
| {{plink|Woody}}
| {{plink|Woody pet}}
| 
| 
| 
| {{NA}}
|}

==Pet number statistics==
The statistics for the number of obtained pets as shown during the data stream{{CiteVideo|url=OxgwVrZMseA|author=RuneScape|title=Hungry for Data? RuneScape Stats & Analytics!|date=31 August 2016}}, the numbers of obtained pets before and after Double XP Weekend September 2016,{{CiteReddit|author=Mod Shauny|url=https://www.reddit.com/r/runescape/comments/54vynr/skilling_pets_dxp_stats/|title=Skilling Pets - DXP Stats!|quote=As promised here are the stats for Skilling Pets since the end of Double XP! Before we dive into them, I'd thought I'd post the unlocks of each pet prior to the Double XP weekend and then post them after just so you can see the difference.|date=28 September 2016|archiveurl=http://archive.is/0wdXO|archivedate=28 February 2020}} and also for 20 April 2017.

{|class="wikitable sortable"
|-
! Skill
! Pet
! 30 August 2016
! 23 September 2016
! 26 September 2016
! 20 April 2017
! 20 November 2017
! 28 November 2017
! 27 February 2018
! 22 April 2020
|-
| Agility || Dojo Mojo || 293 || 1,104 || 1,487 || 9,627 || 16,265 || {{na}} || 19,393 || {{na}}
|-
| Archaeology || Archie || {{na}} || {{na}} || {{na}} || {{na}} || {{na}} || {{na}} || {{na}} || 38,140
|-
| Attack || Sifu || {{na}} || {{na}} || {{na}} || {{na}} || 75 || 1,110 || 10,272 || {{na}}
|-
| Constitution || Morty || {{na}} || {{na}} || {{na}} || {{na}} || 480 || 6,332 || 44,047 || {{na}}
|-
| Construction || Baby Yaga's House || 12 || 239 || 1,133 || 4,262 || 7,943 || {{na}} || 10,621 || {{na}}
|-
| Cooking || Ramsay || 129 || 1,141 || 1,731 || 13,114 || 22,849 || {{na}} || 27,310 || {{na}}
|-
| Crafting || Gemi || 28 || 728 || 1,699 || 10,112 || 20,533 || {{na}} || 26,619 || {{na}}
|-
| Defence || Wallace || {{na}} || {{na}} || {{na}} || {{na}} || 107 || 1,792 || 15,661 || {{na}}
|-
| Divination || Willow || 1,226 || 4,161 || 4,771 || 30,810 || 46,309 || {{na}} || 54,320 || {{na}}
|-
| Dungeoneering || Gordie || 271 || 1,318 || 1,698 || 10,322 || 16,867 || {{na}} || 20,610 || {{na}}
|-
| Farming || Brains || 769 || 2,818 || 3,464 || 21,503 || 36,783 || {{na}} || 44,046 || {{na}}
|-
| Firemaking || Bernie || 309 || 1,236 || 1,586 || 13,728 || 23,001 || {{na}} || 26,861 || {{na}}
|-
| Fishing || Bubbles || 2,466 || 7,989 || 8,756 || 37,391 || 62,460 || {{na}} || 70,789 || {{na}}
|-
| Fletching || Flo || 22 || 1,137 || 2,871 || 13,871 || 24,916 || {{na}} || 31,023 || {{na}}
|-
| Herblore || Herbert || 70 || 829 || 2,650 || 10,759 || 19,087 || {{na}} || 23,332 || {{na}}
|-
| Hunter || Ace || 178 || 659 || 845 || 6,381 || 11,355 || {{na}} || 13,598 || {{na}}
|-
| Invention || Malcolm || 395 || 2,610 || 3,341 || 19,560 || 33,066 || {{na}} || 38,808 || {{na}}
|-
| Magic || Newton || {{na}} || {{na}} || {{na}} || {{na}} || 138 || 1,815 || 14,450 || {{na}}
|-
| Mining || Rocky || 532 || 3,324 || 3,757 || 28,671 || 47,410 || {{na}} || 55,398 || {{na}}
|-
| Prayer || Ghostly || {{na}} || {{na}} || {{na}} || {{na}} || 91 || 770 || 5,845 || {{na}}
|-
| Ranged || Sparky || {{na}} || {{na}} || {{na}} || {{na}} || 110 || 1,557 || 14,768 || {{na}}
|-
| Runecrafting || Rue || 337 || 1,122 || 1,333 || 8,926 || 15,056 || {{na}} || 18,705 || {{na}}
|-
| Slayer || Crabbe || 327 || 2,678 || 3,158 || 22,364 || 41,646 || {{na}} || 49,826 || {{na}}
|-
| Summoning || Shamini || {{na}} || {{na}} || {{na}} || {{na}} || 283 || 958 || 10,556 || {{na}}
|-
| Smithing || Smithy || 104 || 1,158 || 2,523 || 13,906 || 24,229 || {{na}} || 29,997 || {{na}}
|-
| Strength || Kangali || {{na}} || {{na}} || {{na}} || {{na}} || 57 || 986 || 9,232 || {{na}}
|-
| Thieving || Ralph || 560 || 1,995 || 2,322 || 11,551 || 20,818 || {{na}} || 24,911 || {{na}}
|-
| Woodcutting || Woody || 1,073 || 4,208 || 4,690 || 28,917 || 46,238 || {{na}} || 53,837 || {{na}}
|}

===Totals===
As of 20 April 2017, the stats were:
* 15,065 players have earned 5 or more pets thus unlocking the Jack of Trades title.
* 150 players have earned all 19 original non-combat pets unlocking the Jack of all Trades title.

==Update history==
{{UH|
* {{UL|type=patch|update=This Week In RuneScape: Master Max Capes|date=3 October 2022}}
** Halo Skill Pets' examine texts now correctly display player name and skill experience.

* {{UL|type=ninja|update=This Week In RuneScape - Activity Pets and Ninja'versary#Patch Notes|date=1 February 2021}}
** Broadcasts will now display at what XP threshold or kill count a skill or boss pet was obtained.

* {{UL|type=ninja|update=Patch Notes (26 March 2018)|date=26 March 2018}}
** Players can now Quick chat (Public, Friends, Group, Clan and Guest Clan included) if they've obtained skilling pets.

* {{UL|type=patch|update=Patch Notes (13 March 2017)|date=13 March 2017}}
** Removed second full stop from the message received when receiving a skilling pet with a full backpack.

* {{UL|type=hotfix|update=Patch Notes (12 September 2016)|date=12 September 2016}}
** Protean materials no longer give a chance at awarding a skilling pet.

* {{UL|type=patch|update=Patch Notes (12 September 2016)|date=12 September 2016}}
** Skilling pets can now be obtained via Jadinko tracking and trapping, superheating, and fletching ascension bolts.
}}

==Trivia==
* Skilling pets were developed as they were rated the third most desired update in the RuneScape 2017 survey of potential future content.
* Obtaining pets through the Clan Citadel was originally not possible - this was later reversed after an update.
* Training Dungeoneering in a dungeon will only give the chance to receive the Dungeoneering pet and pets for combat skills - no other skills inside the dungeon will give their respective pets.
World firsts:
* The first player to unlock the original 19 pets and receive the Jack of all Trades title was Mr Blob on 15 October 2016.
* The first Ironman player to unlock the original 19 pets and receive the Jack of all Trades title was B08 on 20 February 2017.
* The first Hardcore Ironman player to unlock the original 19 pets and receive the Jack of all Trades title was Fabbles on 29 July 2017.
* The first player to unlock all 27 skilling pets at that time and receive the Jack of All Blades and Master of All titles was Defeater on 22 November 2017.

==References==
{{Reflist}}

{{Skilling pets}}
