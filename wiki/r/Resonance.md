# Resonance

Bron: https://runescape.wiki/w/Resonance (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37172149 · 2026-09-06
Categorieën: Healing

{{Infobox Ability
|name = Resonance
|image = Resonance.png
|release = 20 November 2012
|update = Evolution of Combat: Now Live!
|skill = Defence
|type = Basic
|target = Self
|adrenaline = +9
|members = No
|level = 48
|cooldown = 30
|equipment = Shield
|damage = None
|description = Channel power into your shield to block an attack.
* Block the next attack.
* {{ticks|10||reverse}} duration.
* Heal for 50%-100% damage blocked, based on the level of shield equipped.
* Powerful attacks will have their damage blocked, but will not heal you.
|buff=Resonance (status)
|anim = Resonance.gif
|id = 14713
|sfx=Ability-Resonance.wav}}
Resonance is a basic Defence ability that requires a shield and level 48 Defence. When activated, the next melee, magic, or ranged attack received by the player within 6 seconds will heal the player instead of damaging them. There are various attacks that are unaffected by Resonance. The Preparation ability can be used to reduce the cooldown of Resonance by 3 seconds for each attack received.

Resonance shares the same cooldown as Divert.

==Mechanics==
When damage is converted to healing by this ability, the hit will still register, but it is reduced to 1. If the hit inherently happens to deal 1 damage, Resonance will be consumed for no effect and 1 damage is still dealt. If Devotion reduced the hit to 1, Resonance will not be consumed. Disruption Shield, which completely negates a hit instead of reducing it to 1, is consumed by hits reduced by Devotion and takes priority over Resonance.

Resonance heals from the first hit taken on any given tick while any other hits deal full damage. It does not prevent stuns, but any damage associated with the stunning attack is healed from.

The amount this ability heals depends on the tier of the shield used, with a healing percentage equal to:
:<math>Healing \% = 50 + ( 0.5 \times x )</math>

where x is the level of the shield. When defenders, reprisers, or rebounders are used, its tier is halved for this purpose. For example:
* A tier 90 shield will heal 95% of incoming damage
* A tier 1 shield will heal 50.5%
* A tier 90 defender will heal as if it were a tier 45 shield: 72.5%

This ignores most damage modifiers, so the relative amount healed is actually higher due to defence/armour damage reduction and effects such as spirit shields being ignored. Prayers and ability-induced damage reduction (such as Reflect) are not ignored, and so will reduce Resonance's healing.

For example, a 2000 hit through 20% reduction and a spirit shield will be reduced to 1120, but Resonance would heal 87.5% (50% + 0.5*75) of the original 2000, resulting in 1750 health being restored.

Yakamaru's attacks are a bit of an outlier as while Resonance will convert the damage into health, it ignores the boss' passive damage multiplier when healing for unknown reasons; therefore, a hit that deals 4,400 damage with a 2x multiplier is considered to be 2,200 damage, even though the multiplier is still factored in for the reduced damage.

==Interactions with damage==
This section documents examples of how various types of damage interact with Resonance. 

Against the following typeless damage, Resonance will heal from it as usual:
* Araxxor and Araxxi's poison
* Telos' typeless font absorption damage in the fourth phase (excluding the final hitsplat of a given font)
* Deflect damage from most sources (Mirrorback spider, deflect curses, cobweb shield)
* Solak's blight damage

Resonance will block damage but heal a "0" against the following typeless attacks, which are called soft typeless damage. Other defence abilities can reduce this kind of typeless damage if Resonance can block it.
* Raksha's tail swipe
* Nomad's autoattack and Soul Blast
* Vorago's Vitalis-spawning orb
* Helwyr's damage over time attack
* The Twin Furies' channelled bomb
* Telos' uppercut, prayer disabling jump, red shockwaves, So Much Power, weak anima bomb, tendrils, rockfall, and virus
* Nex: Angel of Death's instant kill pulse bomb, elements quadrant damage, and amalgamation spawn explosion
* Penance King's attacks and King spawns' explosion
* Lucien's "You dare attack a god?" attack
* Normal mode K'ril Tsutsaroth's prayer smash
* Solak's anima mines and spore bomb followup
** Damage taken from healing Solak's consciousness
* Astellarn's solar storm
* Verak Lith's ice, shock, and poison energy
*TzKal-Zuk's empowered magic bomb

Melee, magic, or ranged damage that Resonance, other defensive abilities, and most forms of damage reduction cannot affect include:
* Magic red bombs summoned by Gielinor in the Memory of Nomad
* Magic damage from Verak Lith's flame vortices
* Sliske's magic shadow hand attack
* Ambassador Jabari's magic attack

Before an update in 2019, the following examples belonged in the previous group, ignoring Resonance and most forms of damage reduction. Said update changed these attacks to behave as standard melee, magic, and ranged damage, allowing them to interact with forms of damage reduction like normal.
* Melee damage taken by being in the path of a charge from Tuz, Krar, or Cormes
** Magic damage from bombs thrown by Beastmaster Durzag
* Nex: Angel of Death's ice prison melee bleed and magical smoke walls
* Vindicta and Gorvek's magical fire walls
* Black stone dragon's magic shadow bombs

==Bone Shield use==
This table shows the ability scaling and cost when used with Bone Shield.
{{Bone shield table}}

==Monsters that use Resonance==
{{Ability-using monsters}}

==Transcript==
{{Hastranscript}}

==Update history==
{{UH|
* {{UL|type=patch|update=March's Month Ahead & Combat Style Modernisation|date=2 March 2026}}
** Adrenaline gain: 8% → 9%.

* {{UL|type=patch|update=Summer Sanctum Patch Week - This Week In RuneScape|date=5 August 2024}}
** Fixed an issue where using defensive abilities, such as Resonance, would incorrectly display a miss/shield hitmarker instead of 1 damage.

* {{UL|type=patch|update=Forinthry Frontier, Ninja Strike, Game Jam! - This Week In RuneScape|date=27 February 2023}}
** Fixed an issue where the Resonance ability buff icon wasn't cleared when hit by a geyser in TzKal-Zuk's arena.

* {{UL|type=patch|update=300 Million Party & DXP! - This Week In RuneScape|date=8 August 2022}}
** Fixed an issue with the Resonance and Reflect abilities when engaging in PvP whilst having the Bow of the Last Guardian equipped.

* {{UL|type=patch|update=Patch Notes (21 January 2019)|date=21 January 2019}}
** Ability queuing no longer stops 'on-tick' heals with the Resonance ability.

* {{UL|type=patch|update=Patch Notes (4 July 2016)|date=4 July 2016}}
** A 0 heal mark will now appear when blocking damage with Resonance without healing from it.

* {{UL|type=patch|update=Patch Notes (13 July 2015)|date=13 July 2015}}
** Debilitate and Resonance will now correctly scale depending on shieldbow levels.

*{{UL|type=patch|update=Patch_Notes_(22 September 2014)|date=22 September 2014}}
** Resonance and Disruption shields will no longer trigger from "1" damage hits.

* {{UL|type=update|update=Evolution of Combat: Now Live!|date=20 November 2012}}
** Added to game.
}}

{{Defence Abilities}}
