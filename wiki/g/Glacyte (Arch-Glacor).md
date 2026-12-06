# Glacyte (Arch-Glacor)

Bron: https://runescape.wiki/w/Glacyte_(Arch-Glacor) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37141286 · 2026-08-05
Categorieën: Boss minions

{{Infobox Monster
|version1 = Melee
|version2 = Magic
|name1 = Glacyte (melee)
|name2 = Glacyte (magic)
|image1 = 
|image2 = 
|release = 31 August 2021
|update = This Week In RuneScape: The Glacor Front & Leonard's Lucky Dip
|members = Yes
|options = Attack
|race = Glacor
|examine = An ancient ice elemental, fighting for the Elder God Wen.
|level = 101
|lifepoints = 1250
|experience = 62.5
|aggressive = Yes
|poisonous = No
|slaylvl = 1
|slayxp = 126.2
|slayercat = Glacors
|max_melee1 = 672
|max_melee2 = 0
|max_ranged = 0
|max_magic1 = 0
|max_magic2 = 672
|max_necromancy = 0
|style1 = Melee
|style2 = Magic
|primarystyle1 = Melee
|primarystyle2 = Magic
|speed = 4
|attack1 = 70
|attack2 = 1
|ranged = 1
|magic1 = 1
|magic2 = 70
|necromancy = 1
|acc_melee1 = 1486
|acc_mele2 = 0
|acc_ranged = 0
|acc_magic1 = 0
|acc_magic2 = 1486
|acc_necromancy = 0
|armour = 1650
|defence = 74
|weakness = None
|aff_weakness = 80
|aff_melee1 = 70
|aff_melee2 = 60
|aff_ranged1 = 60
|aff_ranged2 = 80
|aff_magic1 = 80
|aff_magic2 = 70
|immune_to_poison = No
|immune_to_deflect = No
|immune_to_stun = No
|immune_to_drain = No
|id1 = 28246
|id2 = 28248
|leagueRegion = Misthalin
}}
Glacytes are monsters that are spawned by the Arch-Glacor when the "Glacyte Minions" mechanic is enabled or when hard mode is enabled. When the mechanic occurs, two melee and two magic glacytes spawn. A bolstered glacyte spawns alongside them on hard mode when enrage is at 250% or higher. The Arch-Glacor is immune to most damage whilst any glacytes remain alive. When defeated, they leave behind an unstable glacyte core which can be clicked on to deal damage to the boss.

==Life points==
The life points of the glacytes remain constant up until 2,500% enrage. Above 2,500% enrage, they have increased life points. The relation of their life points, <math>\text{LP}</math>, as a function of enrage, <math>\text{E}</math> can be expressed in the following way:

<math>
  \text{LP}_\text{Glacytes} = 
  \begin{cases}
  13{,}500 & \text{if E} \leq 2{,}500\\
  13{,}500 + 135\cdot\left\lfloor\left(\text{E}-2{,}500\right)/2.50\right\rfloor & \text{if E} > 2{,}500
  \end{cases}
</math>

{{Calc use|Template:Arch-Glacor LP}}
{{Form calculator
|page=Glacyte (Arch-Glacor)
|template=Arch-Glacor LP
|form=batcalcin
|result=batcalcout
|outputtype=verticaltable
|param1=enrage
|label1=Enrage (%)
|default1=0
|type1=int
|range1=0-4000
}}

==Update history==
{{UH|
* {{UL|type=update|update=This Week In RuneScape: The Glacor Front & Leonard's Lucky Dip|date=31 August 2021}}
** Added to game.
}}

{{Glacor Front}}
