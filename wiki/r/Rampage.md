# Rampage

Bron: https://runescape.wiki/w/Rampage (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37070855 · 2026-06-15

{{Infobox Weapon Special Attack
|name = Rampage
|image = 
|release = 27 February 2002
|update = Latest RuneScape News (27 February 2002)
|members = Yes
|style = Melee
|target = Self
|adrenaline = -100
|weapon = Dragon battleaxe
|description = Release a war cry, increasing your strength.
* Melee attacks deal 1.2x damage.
* Your hit chance is decreased by 10%.
* Reduces all non-strength combat stats by 10%.
* Increase your Strength stat by 25% of the reduced levels.
|damage = 0%
|cooldown = 0
|buff = Rampage (status)
|sfx = Rampage.ogg
|anim = Rampage.gif
}}
<onlyinclude>Rampage is the special attack of the dragon battleaxe. It costs 100% adrenaline. Upon activation, it drains the player's Attack, Defence, Ranged, Magic, and Necromancy levels by 10%, rounded down. The Strength level of the player is then boosted by 10, plus another level for every 4 levels the special attack drained.

In addition to the stat changes, the special attack grants the {{plink|Rampage (status)|pic=Rampage (self status)|txt=Rampage}} buff, which increases Melee damage by 20%, while also reducing the player's hit chance by 10%. The buff lasts for one minute, or until the player logs out or dies.

The damage boost scales multiplicatively with other boosts such as Prayers, Berserk, or the special attack of the Zaros godsword. This means that when using the Berserk ultimate, instead of multiplying the damage by <math>1.75</math> as the ability normally would, the damage is multiplied by <math>1.75 \times 1.2 = 2.1</math>. Similarly, when using the special attack from the Zaros godsword, instead of multiplying the damage by <math>1.25</math>, the damage is multiplied by <math>1.25 \times 1.2 = 1.5</math>.

;Example
For an example of this, consider a player with level 99 Strength, with levels 50 in Attack, Magic, Ranged, and Necromancy, as well as level 116 in Defence:
::<math>
\begin{align}
&\text{Attack Drain} = \lfloor50 \times 0.1\rfloor = \lfloor5\rfloor = 5\\
&\text{Ranged Drain} = \lfloor50 \times 0.1\rfloor = \lfloor5\rfloor = 5\\
&\text{Magic Drain} = \lfloor50 \times 0.1\rfloor = \lfloor5\rfloor = 5\\
&\text{Necromancy Drain} = \lfloor50 \times 0.1\rfloor = \lfloor5\rfloor = 5\\
&\text{Defence Drain} = \lfloor116 \times 0.1\rfloor = \lfloor11.6\rfloor = 11
\end{align}
</math>
The total Strength level boost can then be determined:
::<math>
\text{Strength level boost} = 10 + \bigg\lfloor\frac{5 + 5 + 5 + 5 + 11}{4}\bigg\rfloor = 10 + \bigg\lfloor\frac{31}{4}\bigg\rfloor = 10 + \lfloor7.75\rfloor = 10 + 7 = 17
</math>
And given that in this example the player has level 99 Strength, the boosted strength level is:
::<math>
\text{Boosted Strength level} = 99 + 17 = 116
</math>

In Full Manual and Revolution modes, the special attack can be performed without a target if activated by the Special Attack keybind set in the game controls or by clicking the adrenaline bar on the main action bar. On Legacy Mode, the special attack can be activated every 5 minutes without needing to gain adrenaline in combat, thus becoming a free and reusable boost to Strength that increases damage done to rocks whilst mining.</onlyinclude>

==Weapons using this special attack==
{{Special attack weapon list}}

==Update history==
{{UH|
*{{UL|type=update|update=Update:Combat Update & Thok's Smashing Buffs- This Week In RuneScape|date=4 March 2024}}
** Dragon Battleaxe - Rampage
*** Moved the damage buff over to a multiplicative bonus (was additive)
*** Added necromancy into the stat reduction effect
*** Removed a hidden debuff that increased NPCs / other players' chance to hit you under the spec, stacking with the existing defense debuff

* {{UL|type=patch|update=QoL Mini Strike & Advent Calendar - This Week In RuneScape|date=28 November 2022}}
** Dragon weapons had their special attacks re-balanced.
*** Now has a buff bar icon.

* {{UL|type=ninja|update=TWIR: Ninja Strike 15#Patch Notes|date=23 November 2020}}
** Special attacks that require no target can now be activated using the Constitution special attack ability from both the Ability Book and the Action Bar. 
*** This includes the special attack for the Dragon battleaxe, as well as the special attacks for the following: Staff of Light, Staff of Darkness, Zaros Godsword, and Eldritch Crossbow.

* {{UL|type=patch|update=Patch Notes (11 May 2020)|date=11 May 2020}}
** Updated the tooltip for the Dragon Battleaxe special attack to more accurately reflect its effect.

* {{UL|type=patch|update=Patch Notes (19 January 2015)|date=19 January 2015}}
** The dragon battleaxe special attack buff is now cleared upon starting a duel.

* {{UL|type=update|update=Latest RuneScape News (27 February 2002)|date=27 February 2002}}
** Added to game.
}}
