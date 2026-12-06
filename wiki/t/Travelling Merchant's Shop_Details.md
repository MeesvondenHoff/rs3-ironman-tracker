# Travelling Merchant's Shop/Details

Bron: https://runescape.wiki/w/Travelling_Merchant's_Shop/Details (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37202406 · 2026-10-11

{{Deleted content|Travelling Merchant's Shop|update=DailyScape Overhaul & Free Runemetrics for Members}}
The Travelling Merchant's Shop has three changing slots, plus the one unchanging slot containing the green uncharted island map. The three slots are named slot A, B, and C in this page.

==Cycle start time==
The cycle start time for this page is defined as 27 February 2002 (Runedate 0). This is {{#expr:floor(({{#time:U}}-{{#time:U|27 February 2002}})/(60*60*24))}} days ago.

==Calculation==
===Seed===
Each slot has its own seed that determines its rotation order. The seed calculation method is as follows (the <math>k</math> parameter is related to the slot):

<math>\text{seed}_1 = \text{runedate} \times (2 ^ {32}) + (\text{runedate} \bmod k) \quad \text{where} \quad k_a = 3, k_b = 8, k_c = 5</math>

<math>\text{seed}_2 = \text{seed}_1 \oplus \text{5DEECE66D}_{\text{hex}} \bmod 2^48</math>

<math>\text{seed}_3 = \text{seed}_2 \gg 17</math>

===Index===
<math>\text{index} = \text{seed}_3 \bmod n \quad \text{where} \quad n_a = 19, n_b = 19, n_c = 13</math>

==Wiki implementation==
For the wiki's implementation of this, see Module:Rotations/Merchant. For the original derivation see Talk:Travelling Merchant's Shop and Module talk:Rotations/Merchant.
