# Onslaught

Bron: https://runescape.wiki/w/Onslaught (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37200324 · 2026-10-08
Categorieën: Self-harm

{{Infobox Ability
|name = Onslaught
|skill = Constitution
|image = Onslaught.png
|release = 13 July 2015
|update = Raids - The Liberation of Mazcab
|members = Yes
|type = Ultimate
|target = Single
|adrenaline = -100
|level = 90
|damage = Varies
|cooldown = 120
|equipment = Any
|description = Assault the target with unbridled power.
* 100-120% damage per hit every {{ticks|2||reverse}}.
* 26 hits.
* Channeled.
* Deals an additional 18-22% damage with each hit.
* Consumes up to 25% adrenaline per hit.
* If you run out of adrenaline, 25% of the damage dealt will be dealt to self per hit.
* After 10 hits an additional 1,000 damage is dealt to self per hit.
|buff=Onslaught (status)
|anim = Onslaught.gif
|animresize = 200
|sfx=Onslaught.ogg
|id = 31984
}}
Onslaught is a channelled Constitution ability, unlocked through Liberation of Mazcab from either the untradeable Onslaught Ability Codex, or the tradeable Mazcab ability codex. It requires level 90 Constitution to use. Onslaught has a damage cap of 30,000 per hit.

==Mechanics==
Onslaught starts with a yellow visual effect and 100-120% ability damage, increasing by 18-22% per hit. The user initially pays 25% adrenaline per attack. When adrenaline reaches 0–24%, the visual effect changes to orange, and the user pays with life points instead, starting with 25% of damage dealt. If a player only has 1–24% adrenaline remaining, it will both be drained and the player will still take damage. Adrenaline saving effects, like the ring of vigour and Conservation of Energy relic power, do not affect Onslaught.

The damage dealt to the caster is increased by 1,000 per attack past 10 hits (if the 12th attack dealt 10,000 damage, the caster paid 4,500 health). The visual effect turns orange when damage starts to be taken and red when the user's health is under 50% (does not always seem to turn red when receiving healing, even though health is under 50%).

Onslaught can be cancelled at any time by moving or using another ability, halting adrenaline drain and self damage. Onslaught automatically stops once the number of stacks in the buff bar reaches 25 (for a maximum total of 26 hits), even if the player still has adrenaline left.

The user does not pay for missed attacks, but missed attacks are still counted as attacks for the purposes of calculating damage increase and payment. In most situations where the target takes modified damage (a Reflecting Jellyfish takes 0% damage) the caster receives recoil damage as if they had inflicted 100% damage to the target.

{| class="wikitable" style="text-align:center;"
|+ Table of Onslaught hit damage ranges
! Hit
! Minimum
! Maximum 
! Average (total)
! Hit
! Minimum
! Maximum 
! Average (total)
|-
! 1 
| {{#expr:0.1*trunc(10*(100+0*18))}}% || {{#expr:(120+0*22)}}% || {{#expr:(1*110+0*20)}}%
! 14 
| {{#expr:0.1*trunc(10*(100+13*18))}}% || {{#expr:(120+13*22)}}% || {{#expr:(14*110+91*20)}}%
|-
! 2 
| {{#expr:0.1*trunc(10*(100+1*18))}}% || {{#expr:(120+1*22)}}% || {{#expr:(2*110+1*20)}}%
! 15 
| {{#expr:0.1*trunc(10*(100+14*18))}}% || {{#expr:(120+14*22)}}% || {{#expr:(15*110+105*20)}}%
|-
! 3 
| {{#expr:0.1*trunc(10*(100+2*18))}}% || {{#expr:(120+2*22)}}%  || {{#expr:(3*110+3*20)}}%
! 16 
| {{#expr:0.1*trunc(10*(100+15*18))}}% || {{#expr:(120+15*22)}}% || {{#expr:(16*110+120*20)}}%
|-
! 4 
| {{#expr:0.1*trunc(10*(100+3*18))}}% || {{#expr:(120+3*22)}}%  || {{#expr:(4*110+6*20)}}%
! 17 
| {{#expr:0.1*trunc(10*(100+16*18))}}% || {{#expr:(120+16*22)}}% || {{#expr:(17*110+136*20)}}%
|-
! 5 
| {{#expr:0.1*trunc(10*(100+4*18))}}% || {{#expr:(120+4*22)}}%  || {{#expr:(5*110+10*20)}}%
! 18 
| {{#expr:0.1*trunc(10*(100+17*18))}}% || {{#expr:(120+17*22)}}% || {{#expr:(18*110+153*20)}}%
|-
! 6 
| {{#expr:0.1*trunc(10*(100+5*18))}}% || {{#expr:(120+5*22)}}%  || {{#expr:(6*110+15*20)}}%
! 19 
| {{#expr:0.1*trunc(10*(100+18*18))}}% || {{#expr:(120+18*22)}}% || {{#expr:(19*110+171*20)}}%
|-
! 7 
| {{#expr:0.1*trunc(10*(100+6*18))}}% || {{#expr:(120+6*22)}}%  || {{#expr:(7*110+21*20)}}%
! 20 
| {{#expr:0.1*trunc(10*(100+19*18))}}% || {{#expr:(120+19*22)}}% || {{#expr:(20*110+190*20)}}%
|-
! 8 
| {{#expr:0.1*trunc(10*(100+7*18))}}% || {{#expr:(120+7*22)}}%  || {{#expr:(8*110+28*20)}}%
! 21 
| {{#expr:0.1*trunc(10*(100+20*18))}}% || {{#expr:(120+20*22)}}% || {{#expr:(21*110+210*20)}}%
|-
! 9 
| {{#expr:0.1*trunc(10*(100+8*18))}}% || {{#expr:(120+8*22)}}%  || {{#expr:(9*110+36*20)}}%
! 22 
| {{#expr:0.1*trunc(10*(100+21*18))}}% || {{#expr:(120+21*22)}}% || {{#expr:(22*110+231*20)}}%
|-
! 10 
| {{#expr:0.1*trunc(10*(100+9*18))}}% || {{#expr:(120+9*22)}}%  || {{#expr:(10*110+45*20)}}%
! 23 
| {{#expr:0.1*trunc(10*(100+22*18))}}% || {{#expr:(120+22*22)}}% || {{#expr:(23*110+253*20)}}%
|-
! 11 
| {{#expr:0.1*trunc(10*(100+10*18))}}% || {{#expr:(120+10*22)}}%  || {{#expr:(11*110+55*20)}}%
! 24 
| {{#expr:0.1*trunc(10*(100+23*18))}}% || {{#expr:(120+23*22)}}% || {{#expr:(24*110+276*20)}}%
|-
! 12 
| {{#expr:0.1*trunc(10*(100+11*18))}}% || {{#expr:(120+11*22)}}%  || {{#expr:(12*110+66*20)}}%
! 25 
| {{#expr:0.1*trunc(10*(100+24*18))}}% || {{#expr:(120+24*22)}}% || {{#expr:(25*110+300*20)}}%
|-
! 13 
| {{#expr:0.1*trunc(10*(100+12*18))}}% || {{#expr:(120+12*22)}}%  || {{#expr:(13*110+78*20)}}%
! 26 
| {{#expr:0.1*trunc(10*(100+25*18))}}% || {{#expr:(120+25*22)}}% || {{#expr:(26*110+325*20)}}%
|}

==Interactions==
===Does not work with Onslaught===
* The ring of vigour has no effect on the adrenaline drained.
* Moving while using melee will interrupt the channel, always.
* Critical hits of Onslaught do not generate any adrenaline once recoil damage starts to be taken.{{fact}}
* Berserk, Death's Swiftness, and Sunshine
* Precise perk

===Works with Onslaught===
* Both variants of (superior) scrimshaw of the elements and the (superior) scrimshaw of cruelty.
* {{plink|Chinchompa|size=20px}} variants will allow Onslaught to deal area of effect damage; however, adrenaline/life points will be drained for every single target hit. 
* Defender's passive effect can reduce recoil damage dealt by Onslaught.
* Barricade will block recoiled damage.
** Intercept and barricade combined also block this damage
* (Superior) Leaviathan ring can block the damage

===Healing===
The following will heal the user of Onslaught without interrupting the ability:
* Vampyrism
* Enhanced Excalibur, does not need not be activated prior to channelling Onslaught - activating during the channel works as well
* Prism of Loyalty
* Great gunkan, Juju gumbo and Baron shark's passive healing effect, if eaten before casting Onslaught
* The effect of a blood necklace
* Ice Asylum, including one created by the user prior to starting Onslaught
* Both Vampyric blood essence active and passive effects, assuming the use of melee. The essence need not be activated prior to channelling Onslaught - activating during the channel works as well
* Scrimshaw of vampyrism<sup>(sup)</sup>, assuming the use of melee.
* Fortitude will recover 2% of your maximum Life points every 6 seconds if active while using Onslaught, or 10% of maximum Life points if inside a bank area
* Redemption
* Snowy knight applied to the user by another player
* Passive healing effect of Summoning familiars (Bunyip, Void spinner)
* Vampyre bat's Vampire Touch works, but other special moves including Bunyip's Swallow Whole, Unicorn stallion's Healing Aura, and Pack mammoth's Mammoth Feast will interrupt Onslaught
* Onyx bakriminel bolts (e) heal for the same amount the onslaught damage would have dealt to the player on the hit
* Ring of death will fully heal the player without interrupting Onslaught
* Vital Drain will heal the player without interrupting Onslaught

The following will have no effect or will interrupt the ability: 
* Soul Split will not heal the user, including damage over time effects (e.g. Corruption Shot) set prior to using Onslaught
** Furthermore, there will not be additional damage from the Eldritch crossbow special attack, Split Soul, nor the Split Soul incantation
* Drinking potions or eating food will interrupt the channel
* Switching weapons; switching other equipment will not interrupt the channel, however
* Soul Link will not split recoil damage, and being healed via Soul Link stops Onslaught
* Immortality and Sign of life will revive players killed by the recoil damage, and a phoenix necklace will heal them when they fall below 20% maximum life points, but Onslaught will be interrupted
* Portents of restoration will not be activated by Onslaught's recoil damage
* Ring of life will teleport players when they fall below 10% maximum health
* Being healed by Heal Other or Heal Group will interrupt the channel
* Being healed by a calorie bomb interrupts the channel, even if deployed by another player

==Achievements==
* {{Achievement|Unlocking Expertise}}

==Transcript==
{{Hastranscript}}

==Update history==
{{UH|
* {{UL|type=update|update=Update:Combat Update & Thok's Smashing Buffs- This Week In RuneScape|date=4 March 2024}}
** Initial hit damage range: 49.5-150% → 100-120%
** Additional damage range: 11-33% → 18-22%
** Tooltip refreshed

* {{UL|type=hotfix|update=|date=28 July 2021}}
** Fixed an issue regarding the Onslaught ability and its tendency to deal a critical hit with every attack.{{CiteTwitter|author=Mod Ramen|url=https://twitter.com/JagexRamen/status/1420417769816854534|quote=We also investigated and fixed an issue regarding the Onslaught ability and its tendency to crit with every hit.|date=27 July 2021|archiveurl=https://reldo.runescape.wiki/i/96687|archivedate=28 July 2021|notes=|name=}}

* {{UL|type=patch|update=This Week In RuneScape: Heartstealer Quest and Ninja Strike 19: Fairy Rings|date=8 February 2021}}
** Player movement will no longer be delayed when trying to move during a channelled combat ability.

* {{UL|type=coldfix|update=Patch Notes (11 December 2017)|date=5 December 2017}}
** The onslaught buff icon now disappears after dying with the ability active.

* {{UL|type=patch|update=Patch Notes (20 March 2017)|date=20 March 2017}}
** Players are once again able to correctly land a critical strike with the Onslaught, Tuska's Wrath and Shadow Tendrils abilities if using the equilibrium perk.

* {{UL|type=patch|update=Patch Notes (1 February 2016)|date=1 February 2016}}
** Onslaught is now cancelled if the player activates a constitution crystal within the Fight Kiln.

* {{UL|type=patch|update=Patch Notes (14 December 2015)|date=14 December 2015}}
** The damage dealt to you when performing the Surging Onslaught ability has been modified.
** The overload drain when performing the Surging Onslaught ability has been removed.

* {{UL|type=update|update=Raids - The Liberation of Mazcab|date=13 July 2015}}
** Added to game.
}}

==Trivia==
* Until 14 December 2015, once adrenaline was drained, Onslaught would drain overload timers as well as life points.
** Until the above update, Onslaught dealt recoil damage equal to half the player's remaining life points with a minimum of 1,000 per hit. When used with chinchompas, if at least two targets are hit, it will damage the player by half of their health twice at the same time, killing the player instantly.
* On release, a glitch involving the Inspiration aura, which gives a small amount of adrenaline with every successful hit, was found. As Onslaught hits once every time it drains adrenaline, the player would gain a small amount of adrenaline every time it fell to 0 and therefore the ability would continue to go on without ever draining lifepoints.
* Another glitch on release allowed users to use the Redemption, along with the Penance aura, in order to achieve an unlimited duration of Onslaught by preventing death. It is no longer possible as Redemption now has a 1 minute cooldown.
* A third glitch causes players using Onslaught to be stuck in the animation upon interrupting the channel. This has yet to be fixed but a player can simply move to get out of it.
* If using Onslaught while the player in the middle of movement, Onslaught will initiate then be immediately interrupted by the player's movement after just one strike. 25% adrenaline will be drained for the one successful hit. The buff bar would keep displaying 1 stack of Onslaught even if you aren't using it any more.
* During development and in the news post, this ability was called Surging Onslaught. This can still be seen by attempting to use the ability (if it was accessed through a shared ability bar for instance) without it unlocked, giving the chat message: "You have not unlocked Surging Onslaught yet. You can unlock it by getting it as a drop in raids or buying it from another player."
* Onslaught is potentially the strongest ability in terms of ability damage. However, the likelihood of fully channeling Onslaught is extremely low.
*The "life-rune-to-cabbage" spell cast by the Gower brothers in Gower Quest looks like a recoloured Onslaught.

==References==
{{reflist}}

{{Liberation of Mazcab}}
{{Constitution Abilities}}
