# Death Ward/Analysis

Bron: https://runescape.wiki/w/Death_Ward/Analysis (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36895193 · 2025-12-11
Categorieën: Archaeology templates, Combat templates

Let the player's current life points be defined as <math>\text{LP}_\text{current}</math>, the player's maximum life points be  <math>\text{LP}_\text{max}</math>, and the base damage taken by the player be <math>D</math>. Define the half life point threshold as <math>\text{LP}_{50\%} = \lfloor \text{LP}_\text{max} / 2 \rfloor </math> and the quarter life point threshold as <math>\text{LP}_{25\%} = \lfloor \text{LP}_\text{max} / 4 \rfloor </math>. The damage taken by the player due to the Death Ward relic power, <math>D_\text{DW}</math>, is then

<math>
\begin{align}
D_\text{DW} &= 
	H\left(\text{LP}_\text{current}-\text{LP}_{50\%}\right)
		\text{min}\left(\text{LP}_\text{current}-\text{LP}_{50\%},D\right)\\
&+
	H\left(\text{LP}_\text{current}-\text{LP}_{25\%}\right)\times\\
&\qquad\qquad
	\bigg\lceil\text{min}\bigg[
				\text{min}\left(
					\text{LP}_\text{current},\text{LP}_{50\%}
				\right)-
				\text{LP}_{25\%},
			\text{min}\bigg(
				D,\text{max}\big(
						0,D-\left(
							\text{LP}_\text{current}-\text{LP}_{50\%}
						\right)
				\big)
			\bigg)
		\bigg]
	\cdot 0.95\bigg\rceil\\
&+
	\text{max}\bigg(
		0,\bigg\lceil\big(
				D-\text{max}\left(
					0,\text{LP}_\text{current}-\text{LP}_{25\%}
				\right)
			\big)
		\cdot 0.90
	\bigg\rceil
	\bigg)
\end{align}
</math>

where <math>H(x-a)</math> is the Heaviside step function{{CiteGeneral|url=https://mathworld.wolfram.com/HeavisideStepFunction.html|title=Heaviside Step Function|publisher=Wolfram MathWorld|archivedate=13 July 2012|archiveurl=https://archive.ph/iizK}} with the step occurring at <math>a</math>, with

<math>
H(x-a) = 
\begin{cases}
0 & \text{for}~x < a\\
1 & \text{for}~x \geq a
\end{cases}
</math>

<noinclude>==References==
{{Reflist}}</noinclude>
