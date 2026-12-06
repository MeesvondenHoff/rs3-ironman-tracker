# Reward book

Bron: https://runescape.wiki/w/Reward_book (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37200475 · 2026-10-08
Categorieën: Troll Invasion

{{Otheruses|the Troll Invasion reward}}
{{Infobox Item
|name = Reward book
|image = 
|release = 14 June 2011
|update = Troll Invasion
|members = No
|quest = No
|tradeable = No
|equipable = No
|stackable = No
|disassembly = No
|actions = Read, Destroy
|value = 1
|destroy = You cannot get a replacement for this book. Read it to get your reward, it is destroyed in the process.
|kept = always
|examine = Your reward for defending the gatehouse.
|weight = 
|id = 20935, 20936
}}

The reward book is a book given to a player after they have defended the gatehouse in the Troll Invasion distraction and diversion. The player has the option of choosing which skill they wish to gain experience on.

The reward book can be banked, unlike many other experience-giving items. The book will give experience based on your skill level when it is used, not when it was earned.

The amount of experience received from the reward book is
: <math>xp = 8\times \frac{W_{reached}}{W_{max}} (L^2 - 2L + 100)</math>,
where <math>L</math> is the level of the skill on which it is being used, <math>W_{reached}</math> is the wave completed (or trolls killed in defending) and <math>W_{max}</math> is the total number of waves (20 on easy, 7 on hard, 1500 in defend). Note that for Invention, any experience received is halved. Virtual levels in the chosen skill are not counted when calculating the experience.

<pre class="jcConfig">
template = Troll Invasion calc
form = calcForm
result = calcResult
param = diff|Difficulty|Easy|select|Easy,Hard,Defend
param = wave|Wave reached (fight)/Trolls killed (defend)|20|int|1-1500
param = level|Skill Level|1|int|1-120
</pre>
{| class="wikitable"
!Experience
|-
|<span id="calcForm">Calculator failed to load.</span>
|-
!Result
|-
|align="center"|<span id="calcResult">Please submit the form</span>
|}
When a player tries to play the activity again without having used the Reward books experience or destroyed the book, Captain Jute states, "Sorry, lad/lass. I can't let you defend us from the troll hordes until you've used up your reward from last time. Can't have these things piling up, you see." This occurs even if you try again in the same month and would not be eligible to the reward either way.

==Book info==
{{Infobox Book
|name = Reward book
|author = 
|readable = yes
|bookcase = no
}}

==Update history==
{{UH|
* {{UL|type=patch|update=Kandarin Area Graphical Update - This Week In RuneScape|date=15 January 2024}}
** The XP from the Troll Invasion reward book is now correctly based on the progress made.

* {{UL|type=ninja|update=Ninja Strike & 2.25XP for FSW! - This Week In RuneScape|date=31 October 2022}}
** The reward XP from the troll invasion reward book has been made easier to read.

* {{UL|type=update|update=Troll Invasion|date=14 June 2011}}
** Added to game.
}}

{{Experience book}}
