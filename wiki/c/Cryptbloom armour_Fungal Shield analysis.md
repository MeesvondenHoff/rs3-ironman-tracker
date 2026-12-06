# Cryptbloom armour/Fungal Shield analysis

Bron: https://runescape.wiki/w/Cryptbloom_armour/Fungal_Shield_analysis (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36990821 · 2026-03-28
Categorieën: Combat templates

A fungal shield is generated if the player falls below 20% of their maximum life points while wearing all 5 pieces of cryptbloom armour (provided it is not already on its 2 minute cooldown). The base amount of life points stored in the shield is the player's Defence level divided by 100, multiplied by their Total Armour stat, or <math>\frac{\text{Defence}}{100} \cdot \text{Total Armour}</math>, rounded down. When the shield activates, the base value is randomly increased or decreased by up to 10%. 

Since cryptbloom requires 90 Defence, at minimum the shield stores a base of 2543 life points, which will vary randomly between 2289 and 2797 on different activations. This is calculated from 90 Defence and 2826.6 Total Armour (983.2 natural and 1843.4 from cryptbloom), then adding or removing 10%. For a player with 99 Defence boosted with an overload (116 Defence and about 3500 Total Armour), the base is 4060 stored life points, which will vary randomly between 3654 and 4466 on different activations.

In maths language, the amount of life points stored in the shield, <math>\text{LP}_\text{Fungal Shield}</math>, takes on a random value in discrete steps based on the player's Defence level, <math>\text{L}_\text{Defence}</math>, and their Total Armour stat, <math>\text{A}_\text{Total}</math>. The possible values it can take on follows the following relation

<math>
\text{LP}_\text{Fungal Shield} =
	\left\lfloor
		\left\lfloor
        	\frac{\text{L}_\text{Defence}}{100} \cdot \text{A}_\text{Total}
		\right\rfloor
		+
		\frac{\text{N}}{100} \cdot \frac{\text{L}_\text{Defence}}{100} \cdot \text{A}_\text{Total}
	\right\rfloor
</math>

where <math>\text{N}</math> takes on a random integer between <math>[-10,10]</math>, giving 1 of 21 possible values.
<noinclude></noinclude>
