# Experience

Bron: https://runescape.wiki/w/Experience (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37297700 · 2026-11-26
Categorieën: Mechanics

{{External|os|rsc|dw|wp=Experience point}}
{{Otheruses|def=no|a page listing experience needed to reach the next level|/Table}}
{{Otheruses|def=no|augmented item experience|Equipment level}}

Experience, commonly abbreviated as XP or exp, is a measure of progress in a skill. It is generally gained by performing tasks related to that skill. After gaining a certain amount of experience, players will advance to the next level in that skill, which can result in unlocking new abilities, items, and other rewards. Experience can be earned by directly training skills, completing quests, miniquests, and Area Tasks achievements, handing in daily challenges, and participating in activities, such as events, minigames, and Distractions and Diversions.

The maximum level for several skills is level 99 which is achieved at 13,034,431 experience. Certain skills feature additional content up to level 110 at 38,737,661 experience or level 120 at 104,273,167 experience. Virtual levelling can be enabled to visually display levels above 99 for all skills. Invention, an elite skill, follows a different experience curve. 

The maximum experience that can be gained in a skill is 200 million experience. Once a player reaches this limit, they can continue using the skill but additional experience is not recorded.

==Gaining experience==

Experience in a skill is obtained by performing a task related to that skill. Experience can also be gained by completing quests, miniquests, and Area Tasks achievements, handing in daily challenges, and participating in activities, such as events, minigames, and Distractions and Diversions, among others.

For skills where failure is a possibility, experience is usually only granted on completion of a successful action. For example, if a player cooks a lobster rather than burning it, they will gain a minimum of 120 Cooking experience. Experience gains can be increased in a variety of ways, including bonus experience, experience-boosting outfits, and the effect of bonfires on Cooking and Firemaking.

Players who help others using the Assist System can earn a maximum of 30,000 total experience every 24 hours, although the experience may be shared among many skills. Some skills cannot be assisted, namely combat and gathering skills, such as Attack and Mining.

The experience gain rates a player may obtain varies very much between skills. For example, most Agility training methods give under 75,000 experience per hour, while making Summoning pouches can give over 800,000 Summoning experience per hour.

The maximum total experience possible is {{fe|{{#expr:200e6 * {{Globals|total skills}}}}}} when a player has 200 million experience in all {{Globals|total skills}} skills. The minimum experience needed to reach level 99 in all skills is {{formatnum: {{#expr: 28 * 13034431 + 36073511}}}} (or {{formatnum: {{#expr: 21 * 13034431 + 7 * 104273167 + 80618654}}}} when including level 120 in Dungeoneering, Slayer, Farming, Herblore, Archaeology, Necromancy, Thieving, and the elite skill Invention).

=====Combat experience=====
Combat experience earned after killing an enemy is split amongst the selected combat skills. Constitution is always 25% of the experience earned from a kill, 75% is split equally amongst the selected skills.

In other words, if the players are using necromancy attack and selecting Necromancy and Defence to gain experience, Necromancy will gain 37.5% experience and Defence will gain 37.5% experience. If the players are using necromancy attack and selecting Necromancy only to gain experience, Necromancy will gain 75% of the awarded experience. For melee combat with Attack, Strength and Defence selected, they will each earn 25% of the experience.

Combat experience is based off the enemy's life points at a rate of 50 combat and 16.5 constitution experience per 1,000 life points. Exceptions to this rule: Flesh-hatcher Mhekarnahz and sanguine bogolins grant 50% more combat and constitution experience.

Experience awarded is based on the percentage of damage dealt to your enemy (if you deal half of an enemy's life points, you will be awarded half of the total combat experience when it dies).

====Setting targets====
It is possible to set an individual level or experience target for each skill. Setting two different targets for two different skills will not affect each other.

==Relationship with level==

===Standard skills===
This section discusses standard skills: elite skills use a different experience curve.

====Geometric growth====
The amount of experience between levels rises by a factor <math>2^{1/7} \approx 1.10409</math>, or 10.4%, each level. In other words, the total experience required for a level approximately doubles every 7 levels (disregarding the first 20 levels), triples every 11 levels, quadruples every 14 levels, and increases almost ten-fold every 23 levels. This geometric growth means that level 99 requires about 13 million experience and level 120 requires about 104 million experience. 200 million experience in a skill would put the level between 126 and 127.

The increasing experience needed to get from one level to another has some surprising consequences; getting from level 98 to 99 requires approximately the same experience as from level 1 to level 75, while the experience between levels 119 and 120 is roughly equivalent to getting levels 1 to 96. Higher level activities award more experience than lower level ones, so going from level 98 to 99 is typically much quicker than going from level 1 to 75. 

====Equations====
The minimum total experience needed for a given level, <math>L</math>, is given by:

: <math> \text{xp}( L )  =  \left \lfloor \frac{1}{4}\sum_{n = 1}^{L-1} \left\lfloor n + 300 \times 2^{n/7} \right\rfloor \right\rfloor \ </math>
::Note: <math>\lfloor x\rfloor</math> means the greatest integer less than or equal to <math>x</math>. This is also known as the 'floor' function.

This equation can be rewritten as:

:: <math> \begin{align} \text{xp}(L) &= \frac{1}{4}\sum_{n = 1} ^ {L - 1} n + 75 \sum_{n = 1} ^ {L - 1}  2 ^ {n/7} + \text{error}\\
&= \frac{1}{8}L(L-1) + 75 \frac{2^{L/7} - 2^{1/7}}{2^{1/7}-1} + \text{error}\\
&=\frac{75}{2^{1/7}-1}2^{L/7} + \frac{1}{8}L(L-1) -75 \frac{2^{1/7}}{2^{1/7}-1} + \text{error}\\
&\approx 720\times 2^{L/7} + \frac{1}{8}L(L-1) - 795 + \text{error}
\end{align}
</math>

The error term is then made by not rounding each term of the sum down. 
The rounding error is at most 1 for each term of the sum, so a good estimate is <math> \text{error} \leq aL </math>, where <math>a</math> is some number between 0 and 1. 
Using <math>a = 0.109</math> gives an error less than 1 experience for any level between 1 and 120. 
Omitting the term gives an error of at most 13 experience. 
Omitting the <math>\tfrac{1}{8}L(L-1)</math> term gives an error of at most 2% (peaking at around level 16).

The middle term always dominates. The total experience between consecutive levels is therefore

:: <math> \text{xp}( L + 1 )-\text{xp}( L ) \approx  75 \times 2 ^ {L/7} \approx 75 \times 1.10409^L</math>

The experience to next level increases by 10.4% from the previous experience to next level.

For all levels above about 20 (i.e. for levels where 83 experience is negligible), doubling experience after reaching a given level will result in rising seven levels, since <math>2^{(L+7)/7} = 2 \times 2^{L/7}</math>.

===Elite skills===
{{Sectstub}}

===Table===
{{Main|Experience/Table}}

===Graphs===
{{Chart data|Chart data/xp chart|width=auto|height=40em}}

==Boosts==
{{HasCalculator|Calculator:Experience Buffs}}
The majority of experience boosts are additive, which means they increase the total experience gain by a percentage of the base experience value; most experience buffs do not interact with each other.

===General boosts===
{{Experience Boosts}}

===Other general boosts===
* {{plink|Scripture of Bik}}'s 5% XP buff after catching a catalyst of alteration
* {{plink|Guardian's Gift}}'s Polymath Wish - 100% for members or 20% for free players for 60 minutes
* {{plink|Roar of Osseous (status)|txt=Roar of Osseous}} - 25% XP in various activities on Anachronia
* {{plink|Crystallise|pic=Crystallise icon|size=25}} - 50-87.5%
* {{plink|Furnace (perk)|txt=Furnace perk|size=25}} - chance for an additional 100% XP
* {{plink|Scrimshaw of corruption}} <sup>(superior)</sup>
* {{plink|Scrimshaw of sacrifice}} <sup>(superior)</sup>

===Specific boosts===
{{main|Bonus experience|Bonus XP items}}
* Various experience-boosting outfit sets give 5% or 6% additional experience.
* Using firelighters from clue scrolls will grant an extra 10 experience per log. They can only be used with normal logs.
* With a pyrelord or forge regent summoned, lighting logs grants 10 additional Firemaking experience. However, this bonus does not apply to bonfires.
* Runecrafting gloves obtained from Fist of Guthix provide double experience when crafting air runes, water runes, or earth runes.
* Swordfish gloves provide 100 extra experience when fishing swordfish.
* Shark gloves provide 100 extra experience when fishing shark.
* Dragon slayer gloves provide 15% extra Slayer experience when killing a dragon on a Slayer task.
* Wearing a Seer's headband 2, 3, or 4 gives 10 extra experience per log when chopping maple trees.
* Saradomin's blessing, Guthix's gift, and Zamorak's favour provide 10% experience boosts to Farming, Herblore, and Hunter, respectively, when participating in activities related to the Herblore Habitat.
* Urns provide bonus experience while training Cooking, Divination, Farming, Fishing, Hunter, Mining, Prayer, Runecrafting, Smithing, and Woodcutting.
* Wielding a Dwarven army axe will grant a small amount of additional experience in various skills after completing Troll Warzone.
* Cooking food on a bonfire grants 10% additional Cooking experience, while burning logs on a Bonfire will grant additional experience based on Firemaking level and other players burning also using the bonfire.
* Worshipping the Ectofuntus provides an additional 300% Prayer experience for any ground bone or ash used.
* Use of an altar will provide up to an additional 250% Prayer experience, for any bone of ash used upon it.
* Auto-sanctifiers provide an additional 250% Prayer experience, similar to altars.
* Collector's insignia will provide 5% experience from Agility course laps and 5% Firemaking experience from pyre ships.
* Wilderness sword 2 provides 5% XP per lap at the Wilderness Agility Course when wielded or carried
* Dragon Rider amulet gives 100% extra Prayer experience when manually burying all variants of dragon bones
* Brassica primer gives 10% Farming experience when harvesting and checking the health of farming patches for 15 minutes
* Every 20 souls added to the Slayer Codex add a 1% boost to Slayer experience gained while wearing the Slayer helmet, up to 5% for adding 100 souls.
* Morytania legs grant 50% more Prayer experience from burning shades, 50% more Firemaking and Prayer experience from cremating vyre corpses and 10% more Slayer experience for kills in the Slayer Tower while on task.
* Special slayer contracts grant 20% more Slayer experience
* Lumberjack's Intuition grants 5/6% increased Woodcutting experience when a log is obtained (for only 1 of the logs if multiple are obtained).

== Blocking and resetting experience ==
Nastroth provides the ability to block experience in any skill or reset existing XP with some conditions.

==Gallery==

==Graphical updates==
{{Cleanup|Not sure if all of these are of the same interface element & include images from the gallery on the page}}
{{GU|subject=interface
|{{GUL|date=13 August 2001|update=Stats menu now shows XP|img=Skills interface old1.png|name=Skills interface}}
|{{GUL|date=31 May 2006|update=PLAYER-OWNED HOUSES!|img=Skills interface old2.png|name=Skills interface}}
|{{GUL|date=|update=|img=Skills interface old3.png|name=Skills interface}}
|{{GUL|date=|update=|img=Skills interface old4.png|name=Skills interface}}
|{{GUL|date=|update=|img=Skills interface old5.png|name=Skills interface}}
|{{GUL|date=|update=|img=Skills interface.png|name=Skills interface}}
}}

==Update history==
{{Update history|
* {{UL|type=patch|update=This Week In RuneScape: SteelSeries & Prime Gaming|date=20 September 2021}}
** The glowing effect on gained XP value has been removed.

* {{UL|type=patch|update=This Week In RuneScape: Ninja Strike 26 - Souped Up Statues|date=13 September 2021}}
** Using 'Open all' on Geodes now correctly interrupts the Mining action - you'll still receive XP and ore.
** Fixed an issue that prevented the Fire Urn spell from awarding Crafting XP if your level was less than 82.

* {{UL|type=ninja|update=This Week In RuneScape - 01/09/20|date=1 September 2020}}
** Broadcasts from 50 million and 150 million XP milestones no longer broadcast to the player's current world. They can still broadcast to the player's clan and friends.

* {{UL|type=patch|update=Patch Notes (18 May 2020)|date=18 May 2020}}
** Combat XP is now rewarded when an enemy's HP reaches zero, rather than at the end of their death animation.

* {{UL|type=patch|update=Patch Notes (2 March 2020)|date=2 March 2020}}
**Levelling up is now introduced the first time a new player gains a level in any skill, if guidance system hints are enabled.

* {{UL|type=patch|update=Patch Notes (4 November 2019)|date=4 November 2019}}
** Fixed an issue where lower level players were crashing upon receiving large amounts of experience.

* {{UL|type=patch|update=Patch Notes (28 November 2012)|date=28 November 2012}}
** Players now receive combat XP from Dominion Tower.
** Creating a Fletching Potion (3) will now give the correct XP.
** The King Black Dragon now awards drops and XP to groups correctly.
** Group combat XP is now assigned correctly.

* {{UL|type=patch|update=Patch Notes (4 June 2013)|date=4 June 2013}}
** The Make-x interface no longer shows that you will get Crafting xp after teleporting any of the cooking urns.
** The XP gained for crafting hide and magic shields in Dungeoneering has been corrected.

* {{UL|type=patch|update=Patch Notes (11 December 2012)|date=11 December 2012}}
** Making a Saradomin brew awards 180xp again.

* {{UL|type=patch|update=Patch Notes (7 September 2010)|date=7 September 2010}}
** Insufficient XP being given for pickpocketing certain bandits in Pollnivneach.

* {{UL|type=patch|update=Patch Notes (25 May 2010)|date=25 May 2010}}
** Reduced the XP given when thieving from certain chests in the Thieves’ Guild.

* {{UL|update=A few bugs fixed|date=13 August 2001}}
** Fixed a problem with the new stats menu where the XP indicator didn't update properly.
** The stats menu now shows you the exact number of experience points you have in each skill, and the number you need to reach to advance a level.
}}

==Trivia==

* Experience gained in most members' skills while free-to-play is capped at 388 (level 5), while the cap for Archaeology and Necromancy is 4,470 (level 20).
* The sequence of amounts of experience needed to have a given level in a skill is recorded as sequence A111078 (https://oeis.org/A111078) in the OEIS.
* Experience in a skill is capped at 200,000,000 because experience is handled with an invisible tenths place, which means the real experience value would look like 200,000,000.0 and is stored as 2,000,000,000 (2 billion). Since the maximum value a 32-bit integer variable can hold is 2.14 billion, it was rounded down to 2 billion (shown as 200 million after the invisible decimal place). 200 million experience would allow a maximum skill level of 126 if levels were uncapped.
* If a player has 200 million experience in all of their skills, content awarding experience to a player's lowest skill (such as Tears of Guthix, Guthixian butterflies, and butterfly jars) will always provide Cooking experience.
* Until the Skills Interface update on 12 November 2007, players with a level 99 skill could view the experience it would take them to earn level 100. However, even when "level 100" was "reached", the actual level remained at 99, and it would not show the experience required to achieve level 101.

{{Skills}}
