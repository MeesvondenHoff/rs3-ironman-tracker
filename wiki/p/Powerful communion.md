# Powerful communion

Bron: https://runescape.wiki/w/Powerful_communion (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36921128 · 2026-01-21

{{Infobox Ritual
|name = Powerful communion
|release = 7 August 2023
|update = New Skill: Necromancy - This Week In RuneScape
|members = Yes
|level = 90
|tier = 3
|sites = Um
|type = Communion
|exp = 6600
|ticks = 166
|glyph1 = Elemental III
|glyph1qty = 4
|glyph2 = Commune II
|glyph2qty = 2
|glyph3 = Commune III
|glyph3qty = 2
|id = 7661
}}
{{Calcvalue|set= {#expr: (4 * {CVP¦Elemental III}) / 18 + (2 * {CVP¦Commune II}) / 12 + (2 * {CVP¦Commune III}) / 18 + ({CVP¦Basic ritual candle}) / 6 } }}
Powerful communion is a ritual unlocked at level 90 Necromancy. This level cannot be boosted, as level 90 is required to clear all 10 light source spots for the ritual. It uses 4 Elemental III, 2 Commune II, and 2 Commune III glyphs to transform high-level bones and mementos into souls for the Well of Souls and ectoplasm. Completing the ritual rewards 6,600 Necromancy experience.

Performing it takes 83 ritual ticks which is equal to {{Ticks|166|long}}.

The following table shows the baseline ink per ritual, assuming that all glyphs are fully used over multiple rituals (36 rituals), and the ink and ectoplasm per ritual, assuming that 3 tier 3 alteration glyphs are used at all times, and these are fully used over multiple rituals. Light sources are not included.

Mementos give more souls than bones and often cost much less.

==Transformation==
<div style="display:none">
{{#vardefine:E1|{{#expr:3*3/6}}}}
{{#vardefine:E2|{{#expr:(2*3+3*{{GEP|Regular ghostly ink}})/12}}}}
{{#vardefine:E3|{{#expr:(2*{{GEP|Regular ghostly ink}}+3*{{GEP|Greater ghostly ink}})/18}}}}
{{#vardefine:C1|{{#expr:4*3/6}}}}
{{#vardefine:C2|{{#expr:4*{{GEP|Greater ghostly ink}}/12}}}}
{{#vardefine:C3|{{#expr:4*{{GEP|Powerful ghostly ink}}/18}}}}
{{#vardefine:M3|{{#expr:(2*{{GEP|Greater ghostly ink}}+2*{{GEP|Powerful ghostly ink}}+2*{{GEP|Ectoplasm}})/9}}}}
{{#vardefine:lesser|{{#expr:1*{{#var:E1}}+2*{{#var:C1}}}}}}
{{#vardefine:greater|{{#expr:2*{{#var:E2}}+1*{{#var:C1}}+2*{{#var:C2}}}}}}
{{#vardefine:powerful|{{#expr:4*{{#var:E3}}+2*{{#var:C2}}+2*{{#var:C3}}}}}}
{{#vardefine:lessermultiplier|7.48}}
{{#vardefine:greatermultiplier|6.04}}
{{#vardefine:powerfulmultiplier|3.88}}</div>
{| class="wikitable sortable"
! rowspan="2" colspan="3" class="unsortable" | Focus
! colspan="6" | Output
! colspan="2" | Cost per soul
|-
! width="75" colspan="3" | Base
! width="75" colspan="3" | With Multiply&nbsp;III
! width="75" | Base
! width="75" | With Multiply&nbsp;III
|-
|{{plinktx|Dinosaur bones}}
|{{plinktx|Soul (Well of Souls)|30|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(30*{{#var:powerfulmultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+{{GEP|Dinosaur bones}})/30}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+3*{{#var:M3}}+{{GEP|Dinosaur bones}})/{{#expr:floor(30*{{#var:powerfulmultiplier}})}}}}|1}}}}
|-
|{{plinktx|Frost dragon bones}}
|{{plinktx|Soul (Well of Souls)|40|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(40*{{#var:powerfulmultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+{{GEP|Frost dragon bones}})/40}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+3*{{#var:M3}}+{{GEP|Frost dragon bones}})/{{#expr:floor(40*{{#var:powerfulmultiplier}})}}}}|1}}}}
|-
|{{plinktx|Reinforced dragon bones}}
|{{plinktx|Soul (Well of Souls)|50|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(50*{{#var:powerfulmultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+{{GEP|Reinforced dragon bones}})/50}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+3*{{#var:M3}}+{{GEP|Reinforced dragon bones}})/{{#expr:floor(50*{{#var:powerfulmultiplier}})}}}}|1}}}}
|-
|{{plinktx|Robust memento}}
|{{plinktx|Soul (Well of Souls)|60|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(60*{{#var:powerfulmultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+{{GEP|Robust memento}})/60}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+3*{{#var:M3}}+{{GEP|Robust memento}})/{{#expr:floor(60*{{#var:powerfulmultiplier}})}}}}|1}}}}
|-
|{{plinktx|Powerful memento}}
|{{plinktx|Soul (Well of Souls)|75|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(75*{{#var:powerfulmultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+{{GEP|Powerful memento}})/75}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:powerful}}+3*{{#var:M3}}+{{GEP|Powerful memento}})/{{#expr:floor(75*{{#var:powerfulmultiplier}})}}}}|1}}}}
|-
|}
{{references|group=n}}

==Glyph cost==
{| class="wikitable"
! Glyph
! Ink
! Drawing cost
! Cost per ritual
|-
|
{|
| {{plinktx|Elemental III|4}}
|-
| {{plinktx|Commune II|2}}
|-
| {{plinktx|Commune III|2}}
|}
| 
{|
| {{plinktx|Regular ghostly ink|8}}
|-
| {{plinktx|Greater ghostly ink|20}}
|-
| {{plinktx|Powerful ghostly ink|8}}
|}
| {{Coins|{{CVP|Elemental III|4}} + {{CVP|Commune II|2}} + {{CVP|Commune III|2}}}}
| {{Coins|{{NRCVP|Elemental III|4}} + {{NRCVP|Commune II|2}} + {{NRCVP|Commune III|2}}}}
|}

==Products==
{{Uses process list|hideGE=1}}

==Update history==
{{UH|
* {{UL|type=patch|update=April Patch Week - This Week In RuneScape|date=29 April 2024}}
** Focus objects for communion rituals can no longer be placed on the pedestal at the Ungael ritual site. This is to avoid the loss of materials while unable to gain Souls at Ungael.

* {{UL|type=patch|update=Hero Pass: Underworld - This Week in RuneScape|date=4 September 2023}}
** Ritual output experience has been increased from 3,300 to 6,600.

* {{UL|type=update|update=New Skill: Necromancy - This Week In RuneScape|date=7 August 2023}}
** Added to game.
}}

{{Rituals}}
