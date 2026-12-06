# Well (Edgeville)

Bron: https://runescape.wiki/w/Well_(Edgeville) (runescape.wiki, CC BY-NC-SA 3.0) · revisie 37270921 · 2026-11-13
Categorieën: Water source

{{Infobox Scenery
|name = Well
|image = 
|release = 4 January 2001
|update = Runescape beta is now online!
|members = No
|quest = Garden of Tranquillity
|location = Edgeville 
|leagueRegion = Misthalin
|options = Fill
|examine = Best used with a bucket.
|map = {{Object map|objectname=Well|objectid=26945|x=3083|y=3500}}
|configname = edge_well
|id = 26945
}}
A well can be found in Edgeville, just west of the bank. It can be used as a water source.

During the Garden of Tranquillity, the player must drop their ring of charos (a) down this well in order to speak to Brother Althric. It can be retrieved later by using a fishing rod or fly fishing rod on the well (the tool belt won't work). This can take a few attempts.

==Success chance==
{{DropLogProject|success=yes|jagex=yes}}
Fishing for the ring of Charos depends on your Fishing level, and is surprisingly complex compared to regular fishing.
# Start fishing. Set counter to 0 and check every 2 ticks.
# If counter is under 4, or if you fail the Fishing success roll, you say one of these phrases (if counter is the specific value) and skip to step 6:
#* Counter=1: {{RSChat|la-de-da}}
#* Counter=3: {{RSChat|dum-de-dum}}
#* Counter=7: {{RSChat|Nice day for it.}}
#* Counter=11: {{RSChat|(whistles a happy tune)}}
#* Counter=15: {{RSChat|Oh come on...}}
#* Counter=19: {{RSChat|doo-de-doo}}
# Otherwise (you have been fishing for several attempts and your Fishing roll succeeded), you get the message {{RSFont|The hook catches on to something...}}
# Then there is a 1/3 chance to catch the ring with the message {{RSFont|You retrieve the Ring of Charos!}} and you finish fishing.
# Otherwise you get the message {{RSFont|...but it drops back into the water with a splash.}}
# If counter is 22 or more, go back to step 2 with counter=0; otherwise go back to step 2 with counter=counter+1.

The raw success chance in the chart is the chance to succeed the fishing roll; the modified success chance includes the 1/3 chance to actually get the ring.
{{Skilling success chart|label=Fishing up the ring of Charos|showbefore=no
|label1=Raw success chance|low1=32|high1=96|req1=1|image1=Fishing rod.png
|label2=Modified success chance|low2=32|high2=96|req2=1|image2=Fly fishing rod.png|mult1=3
}}

==Update history==
{{UH|
* {{UL|type=patch|update=Patch Notes (19 May 2009)|date=19 May 2009}}
** Improved the sound effects for dropping the Ring of Charos down the well and later retrieving it.

* {{UL|type=update|update=Runescape beta is now online!|date=4 January 2001}}
** Added to game.
}}

{{Edgeville}}
{{Garden of Tranquillity}}
