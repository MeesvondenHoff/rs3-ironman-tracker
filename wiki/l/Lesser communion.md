# Lesser communion

Bron: https://runescape.wiki/w/Lesser_communion (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36907851 · 2025-12-28

{{Infobox Ritual
|name = Lesser communion
|release = 7 August 2023
|update = New Skill: Necromancy - This Week In RuneScape
|members = No
|level = 5
|tier = 1
|sites = Um
|type = Communion
|exp = 200
|ticks = 66
|glyph1 = Elemental I
|glyph1qty = 1
|glyph2 = Commune I
|glyph2qty = 2
|id = 7659
}}
{{Calcvalue|set= {#expr: ({CVP¦Elemental I}) / 6 + (2 * {CVP¦Commune I}) / 6 + ({CVP¦Basic ritual candle}) / 6 } }}
Lesser communion is a ritual unlocked at level 5 Necromancy. It uses one Elemental I and two Commune I glyphs to transform low-level bones and mementos into souls (for the Well of Souls) and ectoplasm. Completing the ritual rewards 200 Necromancy experience.

==Transformation==
<div style="display:none">
{{#vardefine:E1|{{#expr:3*3/6}}}}
{{#vardefine:C1|{{#expr:4*3/6}}}}
{{#vardefine:M1|{{#expr:(1*3+2*{{GEP|Regular ghostly ink}}+1*{{GEP|Ectoplasm}})/9}}}}
{{#vardefine:lesser|{{#expr:1*{{#var:E1}}+2*{{#var:C1}}}}}}
{{#vardefine:lessermultiplier|1.48}}</div>
{| class="wikitable sortable"
! rowspan="2" colspan="3" class="unsortable" | Focus
! colspan="6" | Output
! colspan="2" | Cost per soul
|-
! width="75" colspan="3" | Base
! width="75" colspan="3" | With Multiply&nbsp;I
! width="75" | Base
! width="75" | With Multiply&nbsp;I
|-
|{{plinktx|Bones}}
|{{plinktx|Soul (Well of Souls)|1|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(1*{{#var:lessermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+{{GEP|Bones}})/1}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+2*{{#var:M1}}+{{GEP|Bones}})/{{#expr:floor(1*{{#var:lessermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Big bones}}
|{{plinktx|Soul (Well of Souls)|2|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(2*{{#var:lessermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+{{GEP|Big bones}})/2}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+2*{{#var:M1}}+{{GEP|Big bones}})/{{#expr:floor(2*{{#var:lessermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Baby dragon bones}}
|{{plinktx|Soul (Well of Souls)|3|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(3*{{#var:lessermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+{{GEP|Baby dragon bones}})/3}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+2*{{#var:M1}}+{{GEP|Baby dragon bones}})/{{#expr:floor(3*{{#var:lessermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Wyvern bones}}
|{{plinktx|Soul (Well of Souls)|4|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(4*{{#var:lessermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+{{GEP|Wyvern bones}})/4}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+2*{{#var:M1}}+{{GEP|Wyvern bones}})/{{#expr:floor(4*{{#var:lessermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Broken memento}}
|{{plinktx|Soul (Well of Souls)|6|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(6*{{#var:lessermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+{{GEP|Broken memento}})/6}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+2*{{#var:M1}}+{{GEP|Broken memento}})/{{#expr:floor(6*{{#var:lessermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Fragile memento}}
|{{plinktx|Soul (Well of Souls)|8|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(8*{{#var:lessermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+{{GEP|Fragile memento}})/8}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:lesser}}+2*{{#var:M1}}+{{GEP|Fragile memento}})/{{#expr:floor(8*{{#var:lessermultiplier}})}}}}|1}}}}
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
| {{plinktx|Elemental I}}
|-
| {{plinktx|Commune I|2}}
|}
| 11 × {{plink|Basic ghostly ink}}
| {{Coins|{{CVP|Elemental I}} + {{CVP|Commune I|2}}}}
| {{Coins|{{NRCVP|Elemental I}} + {{NRCVP|Commune I|2}}}}
|}

==Products==
{{Uses process list|hideGE=1}}

==Update history==
{{UH|
* {{UL|type=patch|update=April Patch Week - This Week In RuneScape|date=29 April 2024}}
** Focus objects for communion rituals can no longer be placed on the pedestal at the Ungael ritual site. This is to avoid the loss of materials while unable to gain Souls at Ungael.

* {{UL|type=patch|update=Hero Pass: Underworld - This Week in RuneScape|date=4 September 2023}}
** Ritual output experience has been increased from 175 to 200.

* {{UL|type=update|update=New Skill: Necromancy - This Week In RuneScape|date=7 August 2023}}
** Added to game.
}}

==Trivia==
* This is one of the rituals unlocked immediately upon completing the Necromancy! introductory quest. However, at higher levels, a single ritual disturbance would be worth more experience than the ritual itself.

{{Rituals}}
