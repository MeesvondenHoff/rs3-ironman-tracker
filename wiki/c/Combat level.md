# Combat level

Bron: https://runescape.wiki/w/Combat_level (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37182070 · 2026-09-21
Categorieën: Mechanics, Calculators

{{External|rsc|os}}

A combat level is a number calculated using stats of a player, monster, or NPC to show roughly how difficult they are to defeat. All players start out at combat level 3, with the maximum combat level for players being 152, although NPCs can have considerably higher levels.

Combat level is calculated by taking the following skills into account:

* Attack and Strength or Ranged or Magic or Necromancy
* Defence
* Constitution
* Prayer
* Summoning (not applied towards combat level in free worlds)

A player may view another player's combat level by right-clicking them.

Combat level advancement unlocks a multitude of things within RuneScape, including equipment and quests.

==Calculating==
The combat level of a player takes into account their Attack, Strength, Magic, Ranged, Necromancy, Defence, Constitution, Summoning, and Prayer. 

The formula for determining a player's combat level is:

<math>
\frac{ \frac{13}{10} \max \Big( (Att+Str), 2 Mag, 2 Rang, 2 Necr \Big) + Def + Const + \Big\lfloor \frac{1}{2} Pray \Big\rfloor + \Big\lfloor \frac{1}{2} Summ \Big\rfloor }{4}
</math>

Summoning and Prayer are both rounded down after being multiplied by 1/2. The final quotient is never rounded up. For example, after using the formula, if a player's level is 87.975, their combat level will appear as 87.

This will give a maximum combat level of 152 for any player with levels 120 Attack/Strength, Ranged, Magic or Necromancy, 99 Defence, 99 Constitution, and 99 Summoning and 99 Prayer.

On free-to-play worlds Summoning level is calculated as 1. The maximum combat level for free players is 140, regardless of Summoning level. It is possible to receive a message of advancing a combat level when training Summoning from 1 to 5 on a free world, but the actual combat level is not increased on free worlds.

Although most monsters have their levels calculated using the same formula that players use, a select few have levels manually set by Jagex that do not reflect their true stats.
{{Calculator:Combat level}}

===Displayed colours===
Combat levels that are different than the player's own level is displayed as a different colour. These colours range from ±10 of your combat level, from shades of green for levels that are slightly lower than the player's to red for levels slightly higher than the player's; 9 unique colours exist for this purpose.

{| class="wikitable"
! Level
! Colour
! Hex code
|-
| <nowiki>&ge; 10</nowiki>
| {{RSChat|(level+10)|colour=#ff0000|bg=#1d1d1d|shadow=no}}
| #ff0000
|-
| <nowiki>+9</nowiki>
| {{RSChat|(level+9)|color=#ff3000|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #ff3000
|-
| <nowiki>+8</nowiki>
| {{RSChat|(level+8)|color=#ff3000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+7</nowiki>
| {{RSChat|(level+7)|color=#ff3000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+6</nowiki>
| {{RSChat|(level+6)|color=#ff7000|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #ff7000
|-
| <nowiki>+5</nowiki>
| {{RSChat|(level+5)|color=#ff7000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+4</nowiki>
| {{RSChat|(level+4)|color=#ff7000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+3</nowiki>
| {{RSChat|(level+3)|color=#ffb000|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #ffb000
|-
| <nowiki>+2</nowiki>
| {{RSChat|(level+2)|color=#ffb000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>+1</nowiki>
| {{RSChat|(level+1)|color=#ffb000|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>&plusmn;0</nowiki>
| {{RSChat|<nowiki>(level&plusmn;0)</nowiki>|color=#ffff00|bg=#1d1d1d|shadow=no}}
| #ffff00
|-
| <nowiki>-1</nowiki>
| {{RSChat|(level-1)|color=#c0ff00|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #c0ff00
|-
| <nowiki>-2</nowiki>
| {{RSChat|(level-2)|color=#c0ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-3</nowiki>
| {{RSChat|(level-3)|color=#c0ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-4</nowiki>
| {{RSChat|(level-4)|color=#80ff00|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #80ff00
|-
| <nowiki>-5</nowiki>
| {{RSChat|(level-5)|color=#80ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-6</nowiki>
| {{RSChat|(level-6)|color=#80ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-7</nowiki>
| {{RSChat|(level-7)|color=#40ff00|bg=#1d1d1d|shadow=no}}
| rowspan="3" | #40ff00
|-
| <nowiki>-8</nowiki>
| {{RSChat|(level-8)|color=#40ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>-9</nowiki>
| {{RSChat|(level-9)|color=#40ff00|bg=#1d1d1d|shadow=no}}
|-
| <nowiki>&le; -10</nowiki>
| {{RSChat|(level-10)|color=#00ff00|bg=#1d1d1d|shadow=no}}
| #00ff00
|-
| Cannot attack
| {{RSChat|(level: ??)|color=#ffffff|bg=#1d1d1d|shadow=no}}
| #ffffff
|}

In the Wilderness, levels outside the combat range will appear white.

===Wilderness===
In the Wilderness, a player's combat level is shown slightly differently. Unless a player has a Summoning pouch in their inventory or a familiar summoned, the combat levels gained from Summoning will not be part of the player's main combat level, and instead the levels they would have gained from Summoning are shown as +X after their main combat level. For example, a player with no Summoning pouch or familiar would be level 140+12 instead of 152.

===Monsters===
Many monsters' combat levels are equal to the sum of their defence stat and their highest attack, ranged, or magic stat, and then multiplied by 0.7. There are many exceptions which do not follow any definite rules. Exceptions include bosses, some high level slayer monsters, some boss minions, and unique monsters. The combat level of monsters is mostly cosmetic, but they determine if Dominion mines are applicable and whether they are aggressive to the player. The combat level of bosses has a rough correlation with difficulty level, although this relationship is not linear, and difficulty is subjective.

See the strongest monster article for a list of bosses with the highest combat level.

==Effects of combat level==

Normally, aggressive NPC's will stop attacking a player if the player has double the NPC's combat level plus one. Since the maximum combat level for players is 152, aggressive monsters that are level 76 or above will always attack a player. There are exceptions, however - for example, some monsters in the Wilderness that are normally not aggressive will be aggressive to players no matter what their combat level is.

Monsters with a higher combat level than a player usually cannot be attacked by using a left mouse click. Instead, players need to right-click and select the 'Attack' option. For example, to be able to attack a Blue dragon with a left-click, a player needs a combat level of at least 74. Many bosses and other high-levelled monsters are exceptions to this, such as the God Wars Dungeon generals, all monsters in Daemonheim, as well as popular high level monsters such as tormented demons, dark beasts, and metal dragons. However, in combat settings it is now possible to choose whether this is decided by combat level, or all attack options are left-click, right-click, or hidden.

There are some requirements in game that are based on combat level. Training with certain Slayer Masters, and some activities such as the Pest Control and Conquest, also have combat level requirements.

==Development history==
In RuneScape Classic, the combat level formula treated Magic as a much more separate skill, much like Prayer and Summoning are treated now. The maximum combat level at the time was 123, and the combat system used the following formula:

<math>
\frac{ \max \Big( (Att+Str), \frac32 Rang \Big) + Def + Hit + \frac{1}{2} Mag + \frac{1}{2} Pray}{4}
</math>

It is notable that the Magic and Prayer level are not rounded down in this formula, as opposed to the combat formula in RuneScape 2 and 3. In RuneScape 2, the combat formula was changed to the following, where Magic was adopted into the combat triangle used in RuneScape today. This resulted in the following formula, used from the launch of RS2 (although without Summoning at the time), until the Evolution of Combat:

<math>
\frac{ \frac{13}{10} \max \left( (Att+Str), \frac{3}{2}Mag, \frac{3}{2}Rang \right) + Def + Const + \Big\lfloor \frac{1}{2} Pray \Big\rfloor + \Big\lfloor \frac{1}{2} Summ \Big\rfloor }{4}
</math>

This formula meant that a player with levels 99 Attack and Strength would have a higher combat level than another with levels 99 Ranged or Magic, leaving warriors a far higher level than rangers and mages.

The release of Evolution of Combat changed the formula significantly, giving players a minimum level of 4 and a maximum level of 200. Constitution and Prayer were no longer taken into account, and only the highest of Attack, Strength, Ranged, Magic, or Summoning, together with Defence, was used in the calculation.{{CiteForum|url=https://services.runescape.com/m=forum/forums.ws?299,300,320,64192619|title=Evolution of Combat FAQ|author=Mod Emilee|postdate=10 August 2012|forum=Evolution of Combat|archiveurl=https://archive.ph/93dKV|archivedate=25 January 2013}}

<math>
\max \left( Att, Str, Mag, Rang, Summ \right) + Def + 2
</math>

The current formula was released at the same time as Legacy Mode after a Power to the Players poll. It is a slightly tweaked version of the original 138 formula, changed to make Ranged and Magic equal to Melee.

==Transcript==
{{Hastranscript}}

==Update history==
{{UH|
* {{UL|type=patch|update=Pures Mini Strike & Retro Abyssal Whip - This Week In RuneScape|date=27 March 2023}}
** Added a tooltip on the Combat Level icon when you are inspected by a player, indicating whether XP has been blocked on your account or you have used a minor reset.

* {{UL|type=patch|update=Patch Notes (4 December 2012)|date=4 December 2012}}
** Players who reach combat level 151 through leveling their defence level will no longer get the message you have reached the highest possible combat level of 200.

* {{UL|type=patch|update=Patch_Notes_(20 October 2009)|date=20 October 2009}}
** Removed an extraneous combat level for an NPC that doesn't fight.

* {{UL|type=patch|update=Patch Notes (9 June 2009)|date=9 June 2009}}
** Level-up messages now show the correct Combat Level on free worlds if the player has gained some Summoning levels previously as a member.
** Corrected the combat levels on some cutscene NPCs.

* {{UL|type=update|update=PvP Worlds|date=15 October 2008}}
** The way Combat level is calculated has been changed so that Summoning is only counted into Combat level if you have recently summoned a creature or held a Summoning pouch.
*** Combat level is split into two numbers. The first number is base Combat level, and the second is the potential extra available from Summoning.
*** If holding a Summoning pouch or have a familiar, this potential will be added on, taking you to your full Combat level.

* {{UL|type=patch|update=Lots of small improvements|date=18 August 2001}}
** Your player's overall combat level is now shown on the stats menu.
}}

==Trivia==
{{Listen
|filename=Combat Level Up!.ogg
|align=right
|desc=
|title=Levelling combat}} {{Listen
|title = 138 Combat Tune/Fireworks
|filename = Max Combat!.ogg
|desc = Tune}}
{{Listen
|filename=Combat-level-up-old-jingle.wav
|align=right
|desc=
|title=Old combat level up jingle used before modernisation.}}
{{Listen
|filename=magic1.wav
|align=right
|desc=As part of Game Jam (February 2024), combat level up jingles were modernised.
|title=Modernised combat level up jingle}}
{{Listen
|filename=magic2.wav
|align=right
|desc=As part of Game Jam (February 2024), combat level up jingles were modernised.
|title=Modernised combat level up jingle}}
* In DeviousMUD, the highest combat level a player could reach was 52.{{fact}}
* In RuneScape Classic, players started at level 1 combat. This was later changed to 3.
* Past maximum combat levels include level 123 in RuneScape Classic, 126 after the release of RuneScape 2, 138 after Summoning was added, and briefly to 200 after the release of the Evolution of Combat before being reverted back to 138 with a different calculation.
* Formerly, a player could toggle between showing their combat level or skill total to other players by right-clicking the maximise/minimise button on the top-right of their action bar and selecting 'Sheathe/Unsheathe Weapon' or pressing the {{Key press|*}} key. This was changed in an update on 21 September 2026.

==References==
{{Reflist}}

{{Combat articles}}
