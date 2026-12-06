# Arch-Glacor/Hard mode unique drop rate equation

Bron: https://runescape.wiki/w/Arch-Glacor/Hard_mode_unique_drop_rate_equation (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36783715 · 2025-07-21
Categorieën: Glacor Front, Bosses

An equation can be estimated based on the drop rates provided from Elder God Wars Drop Rates (https://secure.runescape.com/m=news/elder-god-wars-dungeon-drop-rates).

First, we assume that the equation that governs drop rates is linear and independent in regards to the Streak (s) and the Enrage (e).

* <math>P(s, e) = A \times s + B \times e + C</math>

Then, we can take advantage of the examples where the Streak is constant and only the Enrage value varies:

* Streak: 1, Enrage: 100 - 1/494 chance of a unique drop
* Streak: 1, Enrage: 500 - 1/166 chance of a unique drop
* Streak: 1, Enrage: 999 - 1/91 chance of a unique drop

We can solve for B (the slope) by using:

* <math>Slope = \frac{y_2 - y_1}{x_2 - x_1}</math>
* <math>\begin{alignat}{3} 
Slope (e_{500}, e_{100}) & = \frac{\frac {1}{166}-\frac {1}{494}}{500 - 100}  \\ 
& = \frac {.004}{400} \\ 
& = .00001 \\ \end{alignat}</math>

We can then validate the slope, by comparing the result with another example:

* <math>\begin{alignat}{3} 
Slope (e_{999}, e_{500}) & = \frac{\frac {1}{91}-\frac {1}{166}}{999 - 500}  \\ 
& = \frac {.005}{499} \\ 
& = .00001 \\ \end{alignat}</math>

With B solved for, we can then move onto solving for C. Here, we assume that the contribution from the Streak value is 0, and use the previous data to determine a rough value for C:

* <math>P(0, e) = 0.00001 \times e + C</math>
* Streak: 1, Enrage: 100 - 1/494 chance of a unique drop
* Streak: 1, Enrage: 500 - 1/166 chance of a unique drop
* Streak: 1, Enrage: 999 - 1/91 chance of a unique drop

* <math>\frac {1}{494} = .002024 = 0.00001 \times 100 + C</math>
* <math>\frac{1}{166} = .006024 = 0.00001 \times 500 + C</math>
* <math>\frac{1}{91} = .010989 = 0.00001 \times 999 + C</math>

Solving for C in each, we get C = .001 (approximately).

Now we solve for A by introducing another example with Streak and Enrage:

* Streak: 5, Enrage: 200 - 1/320 chance of a unique drop
We start by using the above equation and replacing what information is known:
* <math>\begin{array}{lcl} 
P(s, e) & = & A \times s + 0.00001 \times e + .001 \\ 
\frac {1}{320} & = & A \times 5 + 0.00001 \times 200 + .001 \\
0.003125 & = & A \times 5 + 0.003 \\
\end{array}
</math>

Solving for A, we get: A = .000025.

These values determine the drop rates before the July 2025 Game Health update (https://secure.runescape.com/m=news/july-quest-qol-and-game-health-update---this-week-in-runescape), where the formula was modified as
* "Increased the base chance for a rare roll and contribution from enrage by 50%".
This corresponds to increasing the previously determined values of B and C by <math>\times 1.5</math>, but not altering the value of A. Thus, the equation ends up being:

* <math>P(s, e) = 0.000025 \times s + 0.000015 \times e + 0.0015</math>

Or with a denominator:

* <math>P(s, e) = \frac{25 \times s + 15 \times e + 1 500}{1 000 000}</math>
