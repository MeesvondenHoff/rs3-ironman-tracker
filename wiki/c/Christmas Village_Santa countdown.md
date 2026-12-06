# Christmas Village/Santa countdown

Bron: https://runescape.wiki/w/Christmas_Village/Santa_countdown (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36591078 · 2024-11-29
Categorieën: Christmas Village

{{#ifeq:{{lc:{{{box}}}}}|yes|<table class="wikitable" style="width:300px; max-width:300px; float:right; clear:right; margin:0.5em 0 1em 1em;"><tr><td>
}}{{#ifexpr:{{DateDiff|29 December 2024 22:00}} >= 0
  |Santa has departed for the final time this year.
  |{{#ifeq:{{#time:l}}|Sunday
    |{{#ifexpr:{{#time:G}} < 22
      |{{#vardefine:_santa_day|{{#time:j}}}}
      |{{#vardefine:_santa_day|{{#time:j|+7 days}}}}
    }}
    |{{#vardefine:_santa_day|{{#time:j|next Sunday}}}}
  }}Time until Santa's next arrival:{{#ifeq:{{lc:{{{box}}}}}|yes|<br>|<nowiki> </nowiki>}}{{Countdown|December {{#var:_santa_day}} 2024 20:00|noup=yes|endmsg=Santa is expected to be at his lodge now (until 22:00 game time)!}} <sup>{{Purge}}</sup>
}}{{#ifeq:{{lc:{{{box}}}}}|yes|</td></tr></table>
}}<noinclude></noinclude>
