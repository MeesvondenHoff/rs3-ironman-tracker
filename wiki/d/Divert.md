# Divert

Bron: https://runescape.wiki/w/Divert (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37076102 · 2026-06-21

{{HasCalculator|Calculator:Combat/Divert}}
{{Infobox Ability
|name = Divert
|image = Divert.png
|release = 7 December 2020
|update = TWIR: Raksha!
|skill = Defence
|type = Basic
|target = Self
|adrenaline = +9
|members = Yes
|level = 48
|cooldown = 30
|equipment = Shield
|damage = None
|description = Channel power into your shield to block an attack.
* Block the next attack.
* {{ticks|10||reverse}} duration.
* Generate 0.8% adrenaline for every 100-200 damage blocked, based on the level of shield equipped with diminishing returns at 3,000, 6,000 and 9,000 damage blocked.
* Powerful attacks will have their damage blocked, but will not generate adrenaline.
|buff=Divert (status)
|anim = Resonance.gif
|id = 45045
|sfx=Ability-Resonance.wav}}
Divert is a basic Defence ability that is unlocked by reading the Divert ability codex and requires a shield and level 48 Defence. Similarly to Resonance, activating Divert grants a buff that will reduce the damage from the next incoming attack to 1, but rather than restoring the player's health, the damage that would have been taken is instead converted to adrenaline. There are some attacks that are unaffected by Divert.

Like Resonance, Preparation affects Divert's cooldown, and Divert shares its cooldown with Resonance.

==Mechanics==
The buff remains for 6 seconds or until the player is attacked with a damaging attack.

Like Resonance, the amount of adrenaline gained from an attack is dependent on the tier of the shield being used and the damage the attack would have dealt to the player. In order to generate any adrenaline, the player needs to take at least <math>200-T</math> damage, where <math>T</math> is the tier of shield used. Defenders count as shields of half their tier. Damage used for calculations is the damage dealt before damage reduction from Defence level and armour.

The amount of adrenaline gained from the incurred damage is diminished at {{formatnum:3000}}, {{formatnum:6000}}, {{formatnum:9000}}, and {{formatnum:12000}} damage respectively. Every multiple of <math>200-T</math> in the first 1 to {{formatnum:3000}} damage gives 0.8% adrenaline, every multiple between {{formatnum:3001}} and {{formatnum:6000}} damage gives 0.6% adrenaline, every multiple between {{formatnum:6001}} and {{formatnum:9000}} damage gives 0.4% adrenaline, and every multiple between {{formatnum:9001}} and {{formatnum:12000}} damage gives 0.1% adrenaline. Any damage over {{formatnum:12000}} does not contribute to further adrenaline gain. 

The maximum amount of adrenaline Divert can generate from an attack is 50%, but as it is an adrenaline-gaining ability, Natural Instinct can double its effects up to a maximum adrenaline gain of 100%.

As it is also a basic ability, normal adrenaline gain occurs when used with a target. This is separate from the damage converted to adrenaline through the buff.

The buff's effects mean that Divert is only particularly useful when the player needs a large amount of adrenaline, isn't drinking an adrenaline potion, or if they don't need healing from Resonance. As it works identically to Resonance for damage reduction, its effects are strongest when facing monsters that deal high combat-type damage.

===Example calculation===
If the player uses Divert on a {{formatnum:5000}} hit using a tier 90 shield, they will receive:

<math>\text{floor}\left(\frac{3000}{110}\right)=27</math> multiples of 0.8% adrenaline and <math>\text{floor}\left(\frac{2000}{110}\right)=18</math> multiples of 0.6% adrenaline, for a total of <math>27\times0.8\%+18\times0.6\%=32.4\%</math> adrenaline.

==Calculator==
{{Calculator:Combat/Divert}}

==Interactions with damage==
This section documents examples of how various types of damage interact with Divert. 

Against the following typeless damage, will grant adrenaline as usual:
* Araxxor and Araxxi's poison
* Telos, the Warden's typeless font absorption damage in the fourth phase (excluding the final hit of a given font)
* Deflect damage from most sources (mirrorback spider, Deflect Curses, cobweb shield)
* Solak, Guardian of the Grove's blight damage

Divert will reduce damage but grants no adrenaline against the following typeless attacks, which are called soft typeless damage. Other Defence abilities can reduce this kind of typeless damage if Divert can reduce it.
* Raksha, the Shadow Colossus' tail swipe
* Nomad's autoattack and Soul Blast
* Vorago's Vitalis-spawning orb
* Helwyr's damage over time attack
* The Twin Furies' channelled bomb
* Telos' uppercut, prayer disabling jump, red shockwaves, So Much Power, weak anima bomb, tendrils, rockfall, and virus
* Nex, Angel of Death's instant kill pulse bomb, elements quadrant damage, and amalgamation spawn explosion
* Penance King's attacks and King spawns' explosion
* Lucien's "You dare attack a god?" attack
* Normal mode K'ril Tsutsaroth's prayer smash
* Solak's anima mines and spore bomb follow-up
** Damage taken from healing Solak's consciousness
* Astellarn's solar storm
* Verak Lith's ice, shock, and poison energy

Melee, magic, or ranged damage that Divert, other defensive abilities, and most forms of damage reduction cannot affect include:
* Magic red bombs summoned by Gielinor in the Memory of Nomad
* Magic damage from Verak Lith's flame vortices
* Sliske's magic shadow hand attack
* Ambassador Jabari's Magic attack

Before an update in 2019, the following examples belonged in the previous group, ignoring Divert and most forms of damage reduction. Said update changed these attacks to behave as standard melee, magic, and ranged damage, allowing them to interact with forms of damage reduction like normal.{{fact}}
* Melee damage taken by being in the path of a charge from Tuz, Krar, or Cormes
** Magic damage from bombs thrown by Beastmaster Durzag
* Nex, Angel of Death's ice prison melee bleed and magical smoke walls
* Vindicta & Gorvek's magical fire walls
* Black stone dragon's magic shadow bombs

==Bone Shield use==
This table shows the ability scaling and cost when used with Bone Shield.
{{Bone shield table}}

==Achievements==
* {{Achievement|Unlocking Expertise}}

==Transcript==
{{Hastranscript}}

==Update history==
{{UH|
* {{UL|type=patch|update=March's Month Ahead & Combat Style Modernisation|date=2 March 2026}}
*** Adrenaline gain: 8% → 9%.
* {{UL|type=update|update=TWIR: Raksha!|date=7 December 2020}}
** Added to game.
}}

{{Defence Abilities}}
