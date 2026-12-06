# VarBit/PENG BTTF QUEST

Bron: https://runescape.wiki/w/VarBit/PENG_BTTF_QUEST (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37302856 · 2026-11-29

{{Infobox Var
|type=Varbit
|index=35026
|name=PENG_BTTF_QUEST
|content=Back to the Freezer
|class=Enum
}}
Represents the current quest state of Back to the Freezer.

{| class="wikitable" 
|-
! Value
! Quest state
! Associated Varbits
|-
| 0
| Quest not started.
|
|-
| 5
| Started quest with Chuck.
|
|-
| 10
| Told the passphrase to Skot and Mundsen. Each section of the passphrase is represented by a Varbit.
| 
* Place: Varbit 35027
* Weather:  Varbit 35028
* Food:  Varbit 35029
|-
| 15
| Watched the cutscene of the T.A.R.D.I.S. landing in the desert.
|
|-
| 20
| Spoken to Dundee and obtained crocspeak amulet.
|
|-
| 25
| Spoken to Croc.
|
|-
| 30
| Reported back to Chuck.
|
|-
| 35
| Gathered all clues from the penguins in the desert. Each clue received updates a separate a varbit.
| 
* Initial clue received: Varbit 35030
* Emperor Wing clue received: Varbit 35031
* Elon clue received: Varbit 35032
* Hugh clue received: Varbit 35033
* Gordon clue received: Varbit 35034
|-
| 40
| Spoken to Gordon about the penguin plot.
|
* Bunker discovery progress: Varbit 35036
|-
| 45
| Discovered the secret bunker.
|
* Mysterious Hatch visibility: Varbit 35035
* Entered PIN: Varbit 35061
|-
| 50
| Finished building the de-lore-ing device.
|
* Calibration step 1 completed: Varbit 35063
|-
| 51
| Teleported to the second calibration area.
|
* Calibration step 2 completed: Varbit 35064
|-
| 52
| Teleported to the third calibration area.
|
* Calibration step 3 completed: Varbit 35065
|-
| 53
| Teleported to the fourth calibration area.
|
* Calibration step 4 completed: Varbit 35066
* Player is in the past: Varbit 35037
|-
| 55
| Calibrated the de-lore-ing device.
|
|-
| 60
| Spoke to Gordon about sabotaging the T.A.R.D.I.S.
|
|-
| 65
| Spoke to Elon and received list of items.
|
* Received killerwatt energy from Buzz: Varbit 35047
* Used the lemon on the Mysterious Ice block: Varbit 35048
|-
| 70
| Given Elon all the requested items.
|
* Given Elon the killerwatt energy: Varbit 35042
* Given Elon the 'fishvention' rod: Varbit 35043
* Given Elon the lemon sole runes: Varbit 35044
* Given Elon the ice box: Varbit 35045
* Given Elon the cool-ant: Varbit 35046
|-
| 75
| Deposited divine energy into the energy container.
|
* Deposited the energy: Varbit 35062
* Puzzle column 1 correct energy: Varbit 35049
* Puzzle column 2 correct energy: Varbit 35050
* Puzzle column 3 correct energy: Varbit 35051
* Puzzle column 4 correct energy: Varbit 35052
* Number of completed puzzle rounds: Varbit 35053
* Puzzle column 1 guessed energy: Varbit 35054
* Puzzle column 2 guessed energy: Varbit 35055
* Puzzle column 3 guessed energy: Varbit 35056
* Puzzle column 4 guessed energy: Varbit 35057
* Puzzle selected energy: Varbit 35058
|-
| 80
| Calibrated the control station.
|
|-
| 85
| Told Elon the control station is calibrated, told everyone else that the T.A.R.D.I.S. is ready to depart, and told Emperor Wing you will pilot it.
|
* Told Elon: Varbit 35040
* Told Gordon: Varbit 35038
* Told Hugh: Varbit 35041
* Told Emperor Wing: Varbit 35039
|-
| 90
| "WARNING: COOLANT LEAK DETECTED." dialogue has been triggered.
|
|-
| 95
| T.A.R.D.I.S. has been boarded and cutscene started.
|
|-
| 100
| T.A.R.D.I.S. cutscene ended.
| 
* Player is no longer in the past: Varbit 35037
|-
| 110
| Quest complete.
|
* Player has claimed the Invention XP reward after the quest: Varbit 35069
|}

{{Similar Vars}}
