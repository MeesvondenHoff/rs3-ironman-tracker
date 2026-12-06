# Discovery

Bron: https://runescape.wiki/w/Discovery (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37171368 · 2026-09-05
Categorieën: Mechanics

{{otheruses|def=no|the previous version of this mechanic|Inspiration}}

Discovery is a mechanic of the Invention skill, in which players research blueprints of materials, devices, and machines used in Invention. Discovery is done at an inventor's workbench, and involves an optimisation puzzle to maximise experience gained by discovering the blueprint.

Discovering blueprints is affected by bonus experience, the Wise perk, and Double XP. Malcolm cannot be obtained from discovery.

==Puzzle==
The discovery process is a 2-step puzzle. The puzzle is randomised when started. The perfect solution for each blueprint is generated once per player and does not change. Different players get different puzzles for the same blueprint.

===Part 1: choosing the materials===
Five materials need to be selected from the 10 presented. Click the icons to add them into the slots. Once the 5 slots are filled, click the "Prototype" button to check. At this point, some of the materials will be rejected and removed. Repeat until all 5 slots contain the correct materials.

This part can always be completed in 3 prototypes:
# Add any 5 materials to the board and click "Prototype". The ones that remain are correct.
# Remove all materials from the board, add the other 5, and prototype again. Between the two attempts, all 5 correct materials are now known.
# Place the 5 correct materials and prototype.

The order they are placed in during this part does not matter.

===Part 2: ordering the materials===
The second part is about finding the correct order of the five materials. Materials can be moved by dragging them, or by clicking one and then clicking another to swap the two.

Each arrangement is given an optimisation level, which determines how much experience researching the blueprint awards:

{| class="wikitable"
! Optimisation level !! Experience
|-
| Poor || 20%
|-
| Satisfactory || 40%
|-
| Good || 60%
|-
| Very good || 70%
|-
| Excellent || 80%
|-
| Perfect || 100%
|}

====How the optimisation level is decided====

When the blueprint is generated, the game assigns a hidden rank from 1 to 5 to each of the five materials, and a hidden rank from 1 to 5 to each of the five slots. Neither set of ranks is shown anywhere.

An arrangement is scored by adding up, for every slot, the difference between that slot's rank and the rank of the material sitting in it. A lower total is better. The perfect order is the one that puts every material in the slot of matching rank, giving a total of 0.

{| class="wikitable"
! Total !! Optimisation level
|-
| 0 || Perfect
|-
| 2 || Excellent
|-
| 4 || Very good
|-
| 6 || Good
|-
| 8 || Satisfactory
|-
| 10 or 12 || Poor
|}

The total is always an even number, so no other values occur. The smallest possible mistake is two materials trading places, and that always puts both of them equally far from where they belong.

=====Example=====

Suppose the five materials A–E are ranked 1, 4, 5, 2, 3 and the five slots are ranked 1, 4, 5, 2, 3 from left to right. Matching the ranks up makes A B C D E the perfect order.

Swapping the last two materials gives A B C E D. Slot 4 is ranked 2 and now holds E, ranked 3, which is a difference of 1; slot 5 is ranked 3 and now holds D, ranked 2, which is also a difference of 1. The total difference is 2, so the game shows Excellent.

Swapping the middle two instead gives A B D C E. Slot 3 is ranked 5 and now holds D, ranked 2, which is a difference of 3; slot 4 is ranked 2 and now holds C, ranked 5, which is again a difference of 3. The total is 6, so the game shows Good.

Both are a single swap of two neighbouring materials, but they score three optimisation levels apart. This is why the optimisation level cannot be read as a measure of how far the materials have moved along the row: it depends on the hidden ranks of the slots involved, not on their positions.

For the same reason, swapping two materials in an otherwise perfect row gives a level that depends only on how far apart those two slots are ranked:

{| class="wikitable"
! Ranks of the two slots !! Level after the swap
|-
| 1 apart || Excellent
|-
| 2 apart || Very good
|-
| 3 apart || Good
|-
| 4 apart || Satisfactory
|}

====What each optimisation level tells you====
Of the 120 possible permutations, the amount receiving each optimisation level is fixed, and is the same for every blueprint and every player:

{| class="wikitable"
! Optimisation level !! Permutations !! Swaps needed to reach perfect
|-
| Perfect || 1 || 0
|-
| Excellent || 4 || exactly 1
|-
| Very good || 12 || 1 or 2
|-
| Good || 24 || 1 to 3
|-
| Satisfactory || 35 || 1 to 4
|-
| Poor || 44 || 2 to 4
|}

Two consequences are useful in play:

* Excellent always means you are a single swap from perfect. There are only 10 possible ways to make a single swap, so from Excellent the puzzle is finished in at most 10 more attempts, and 5 on average.
* Poor says almost nothing. It covers 44 of the 120 permutations, more than a third. It does rule out being one swap away.

====Finding the perfect order====
Repeatedly swapping pairs and keeping any improvement will always reach a perfect optimisation level:

# Place the materials in any order. Note the optimisation level. This order is the baseline.
# Swap two materials and check the level. If it improved, keep the new order as the baseline. Otherwise swap them back.
# Work through the pairs, restarting from step 2 each time the baseline changes.
# Once the level reaches Excellent, only one swap remains to reach Perfect, so keep trying pairs until the solution is found.

==Achievements==
* {{Achievement|Draught Includer}}

==Gallery==
===Stages===

===Possible sprites===

===Unused sprites===

==Trivia==
* Prior to the update of 18 September 2017, discovery required inspiration, a currency earned while training any skill once Invention was unlocked.
* The odds of getting a Perfect blueprint first try are 0.83%, or 1/120. 

{{Invention}}
