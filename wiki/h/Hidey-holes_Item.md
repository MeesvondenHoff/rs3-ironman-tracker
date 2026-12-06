# Hidey-holes/Item

Bron: https://runescape.wiki/w/Hidey-holes/Item (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36044295 · 2023-04-18

<onlyinclude><includeonly>|-
| {{plink|{{{1}}}}}
| {{{2|1}}}
| {{#if:{{#vardefineecho:__hidey-holes_item_cost|{{GEP|{{{1}}}|{{{2|1}}}|dflt=}}}}
	| {{#ifexpr: {{{2|1}}} > 1
		| {{Coins|{{GEP|{{{1}}}}}}} {{!}}
		| colspan="{{{colspan|2}}}"
	}}{{!}} {{Coins|{{#if:{{{var|total}}}|{{+=|{{{var|total}}}|{{#var:__hidey-holes_item_cost}}}}|{{#var:__hidey-holes_item_cost}}}}}}
	{{#vardefine:__hidey-holes_item_cost|}}
	| colspan="{{{colspan|2}}}" {{!}} Not sold
}}
|-</includeonly></onlyinclude>
{{/doc}}
