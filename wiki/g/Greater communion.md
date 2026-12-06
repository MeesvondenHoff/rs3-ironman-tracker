# Greater communion

Bron: https://runescape.wiki/w/Greater_communion (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36907849 · 2025-12-28

{{Infobox Ritual
|name = Greater communion
|release = 7 August 2023
|update = New Skill: Necromancy - This Week In RuneScape
|members = Yes
|level = 60
|tier = 2
|sites = Um
|type = Communion
|exp = 1480
|ticks = 116
|glyph1 = Elemental II
|glyph1qty = 2
|glyph2 = Commune I
|glyph2qty = 1
|glyph3 = Commune II
|glyph3qty = 2
|id = 7660
}}
{{Calcvalue|set= {#expr: (2 * {CVP¦Elemental II}) / 12 + ({CVP¦Commune I}) / 6 + (2 * {CVP¦Commune II}) / 12 + ({CVP¦Basic ritual candle}) / 6 } }}
Greater communion is a ritual that requires level 60 Necromancy to perform. It uses two Elemental II, one Commune I, and two Commune II glyphs to transform mid-level bones and mementos into souls for the Well of Souls and ectoplasm. The ritual has a length of 58 progress, or {{ticks|116}}. Completing the ritual rewards 1,480 Necromancy experience.

Disturbances have a chance to happen at the 45, 33, 21, 9, progress ticks. They don't seem to occur on any other tick.

The Multiply glyphs add more souls based on Multiply I, Multiply II, or Multiply III, rounding down. Multiply glyphs also increase the quantity of ectoplasm produced by the ritual.

==Transformation==
<div style="display:none">
{{#vardefine:E2|{{#expr:(2*3+3*{{GEP|Regular ghostly ink}})/12}}}}
{{#vardefine:C1|{{#expr:4*3/6}}}}
{{#vardefine:C2|{{#expr:4*{{GEP|Greater ghostly ink}}/12}}}}
{{#vardefine:M2|{{#expr:(2*3+2*{{GEP|Regular ghostly ink}}+{{GEP|Ectoplasm}})/6}}}}
{{#vardefine:greater|{{#expr:2*{{#var:E2}}+1*{{#var:C1}}+2*{{#var:C2}}}}}}
{{#vardefine:greatermultiplier|1.96}}</div>
{| class="wikitable sortable"
! rowspan="2" colspan="3" class="unsortable" | Focus
! colspan="6" | Output
! colspan="2" | Cost per soul
|-
! width="75" colspan="3" | Base
! width="75" colspan="3" | With Multiply&nbsp;II
! width="75" | Base
! width="75" | With Multiply&nbsp;II
|-
|{{plinktx|Dragon bones}}
|{{plinktx|Soul (Well of Souls)|10|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(10*{{#var:greatermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+{{GEP|Dragon bones}})/10}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+2*{{#var:M2}}+{{GEP|Dragon bones}})/{{#expr:floor(10*{{#var:greatermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Dagannoth bones}}
|{{plinktx|Soul (Well of Souls)|12|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(12*{{#var:greatermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+{{GEP|Dagannoth bones}})/12}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+2*{{#var:M2}}+{{GEP|Dagannoth bones}})/{{#expr:floor(12*{{#var:greatermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Airut bones}}
|{{plinktx|Soul (Well of Souls)|14|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(14*{{#var:greatermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+{{GEP|Airut bones}})/14}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+2*{{#var:M2}}+{{GEP|Airut bones}})/{{#expr:floor(14*{{#var:greatermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Ourg bones (General Graardor)}}
|{{plinktx|Soul (Well of Souls)|16|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(16*{{#var:greatermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+{{GEP|Ourg bones (General Graardor)}})/16}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+2*{{#var:M2}}+{{GEP|Ourg bones (General Graardor)}})/{{#expr:floor(16*{{#var:greatermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Ourg bones}}
|{{plinktx|Soul (Well of Souls)|16|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(16*{{#var:greatermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+{{GEP|Ourg bones}})/16}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+2*{{#var:M2}}+{{GEP|Ourg bones}})/{{#expr:floor(16*{{#var:greatermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Hardened dragon bones}}
|{{plinktx|Soul (Well of Souls)|18|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(18*{{#var:greatermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+{{GEP|Hardened dragon bones}})/18}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+2*{{#var:M2}}+{{GEP|Hardened dragon bones}})/{{#expr:floor(18*{{#var:greatermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Dragonkin bones}}
|{{plinktx|Soul (Well of Souls)|20|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(20*{{#var:greatermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+{{GEP|Dragonkin bones}})/20}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+2*{{#var:M2}}+{{GEP|Dragonkin bones}})/{{#expr:floor(20*{{#var:greatermultiplier}})}}}}|1}}}}
|-
|{{plinktx|Spirit memento}}
|{{plinktx|Soul (Well of Souls)|24|txt=Soul|size=x30}}
|{{plinktx|Soul (Well of Souls)|{{#expr:floor(24*{{#var:greatermultiplier}})}}|txt=Soul|size=x30}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+{{GEP|Spirit memento}})/24}}|1}}}}
|{{Coins|{{round|{{#expr:-1*({{#var:greater}}+2*{{#var:M2}}+{{GEP|Spirit memento}})/{{#expr:floor(24*{{#var:greatermultiplier}})}}}}|1}}}}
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
| {{plinktx|Elemental II|2}}
|-
| {{plinktx|Commune I}}
|-
| {{plinktx|Commune II|2}}
|}
|
{|
| {{plinktx|Basic ghostly ink|8}}
|-
| {{plinktx|Regular ghostly ink|6}}
|-
| {{plinktx|Greater ghostly ink|8}}
|}
| {{Coins|{{CVP|Elemental II|2}} + {{CVP|Commune I}} + {{CVP|Commune II|2}}}}
| {{Coins|{{NRCVP|Elemental II|2}} + {{NRCVP|Commune I}} + {{NRCVP|Commune II|2}}}}
|}

==Products==
{{Uses process list|hideGE=1}}

==Update history==
{{UH|
* {{UL|type=patch|update=April Patch Week - This Week In RuneScape|date=29 April 2024}}
** Focus objects for communion rituals can no longer be placed on the pedestal at the Ungael ritual site. This is to avoid the loss of materials while unable to gain Souls at Ungael.

* {{UL|type=patch|update=Hero Pass: Underworld - This Week in RuneScape|date=4 September 2023}}
** Ritual output experience has been increased from 740 to 1,480.

* {{UL|type=update|update=New Skill: Necromancy - This Week In RuneScape|date=7 August 2023}}
** Added to game.
}}

{{Rituals}}
