# Bolstered Glacyte

Bron: https://runescape.wiki/w/Bolstered_Glacyte (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37142852 · 2026-08-05
Categorieën: Boss minions

{{Infobox Monster
|name = Bolstered Glacyte
|image = 
|release = 31 August 2021
|update = This Week In RuneScape: The Glacor Front & Leonard's Lucky Dip
|members = Yes
|actions = Attack
|examine = An ancient ice elemental, fighting for the elder god Wen.
|level = 127
|lifepoints = 1250
|experience = 62.5
|aggressive = No
|poisonous = No
|slaylvl = 1
|slayxp = 
|slayercat = Glacors
|assigned_by = Kuradal, Morvran, Laniakea
|max_melee = 950.4
|max_ranged = 0
|max_magic = 0
|max_necromancy = 0
|max_spec = 
|style = melee
|primarystyle = melee
|speed = 4
|attack = 99
|ranged = 1
|magic = 1
|necromancy = 1
|acc_melee = 3031
|acc_ranged = 0
|acc_magic = 0
|acc_necromancy = 0
|abilities = 
|armour = 2125
|defence = 84
|weakness = Nothing
|susceptibility = 
|aff_weakness = 90
|aff_melee = 80
|aff_ranged = 70
|aff_magic = 90
|immune_to_poison = No
|immune_to_deflect = No
|immune_to_stun = No
|immune_to_drain = No
|leagueRegion = Misthalin
|id = 28247
}}

Bolstered Glacytes are empowered glacytes summoned during the Arch-Glacor fight in hard mode. These appear when the Arch-Glacor has been damaged and summons minions in encounters of 250%+ enrage and higher. A bolstered glacyte will not appear during the Arch-Glacor's first attack rotation if Glacyte Minions is the first mechanic of the fight.

==Life points==
The life points of the bolstered glacyte remain constant up until 2,500% enrage. Above 2,500% enrage, it has increased life points. The relation of its life points, <math>\text{LP}</math>, as a function of enrage, <math>\text{E}</math> can be expressed in the following way:

<math>
  \text{LP}_\text{Bolstered Glacyte} = 
  \begin{cases}
  \text{N/A} & \text{if E} < 250\\
  27{,}000 & \text{if 250} \leq \text{E} \leq 2{,}500\\
  27{,}000 + 270\cdot\left\lfloor\left(\text{E}-2{,}500\right)/2.50\right\rfloor & \text{if E} > 2{,}500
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
