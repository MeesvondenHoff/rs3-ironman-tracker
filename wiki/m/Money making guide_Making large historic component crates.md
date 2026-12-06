# Money making guide/Making large historic component crates

Bron: https://runescape.wiki/w/Money_making_guide/Making_large_historic_component_crates (runescape.wiki, CC BY-NC-SA 3.0) · revisie 36967262 · 2026-03-14
Categorieën: MMG/Skilling

{{Mmgtable
|Activity = Making large historic component crates
|Image = 
|isperkill       = yes
|kph             = 63
|kph name        = Artefacts per hour
|Define variables= {{#vardefine:mats per artefact|{{#expr:150/63}}}} 
|Skill           =
* {{mmgreq|Archaeology|5}} ({{mmgreq|Archaeology|70|required=recommended}})
* {{mmgreq|Invention|20}}
|Item            =
* Augmented mattock 
* {{mmgreq|Honed|required=recommended}}, rank 6 for 12% (13.2%) increased materials
* {{mmgreq|Hasty|required=recommended}}, rank 5 for 10% (11%) increased artefacts per hour
* {{mmgreq|Preservationist|required=recommended}}, rank 5 for 5% (5.5%) of artefacts automatically restored for no materials
* Flow State relic power recommended for 20% precision (more artefacts per hour)
*{{mmgreq|Auto-screener v1.080|required=recommended}} for faster screening and less hassle
*{{mmgreq|or|{{mmgreq|Grace of the elves}} or {{mmgreq|Sign of the porter VII}}|required=recommended}} for less banking
*{{mmgreq|Master archaeologist's hat|link=Master archaeologist's outfit|required=recommended}}
*{{mmgreq|Luck of the Dwarves|required=recommended}} (or other tier 4 luck item)
|Quest =
|Other =
|Experience1 = Archaeology
|Experience1num = 396
|Experience2 = Invention
|Experience2num = 63
|Input1 = Binding contract (waterfiend)
|Input1num = {{#expr:60/80}}
|Input1note = Increases archaeology gathering speed by 5%
|Input1isph = yes
|Input2 = Padded parts
|Input2num = {{#expr:1/63*100}}
|Input2value = {{Matcost|Padded parts|raw}}
|Input3 = Protective components
|Input3num = {{#expr:1/63*2}}
|Input3value = {{Matcost|Protective components|raw}}
|Input6 = Sign of the porter VII
|Input6num = {{#expr:742/50}}
|Input6isph = y
|Input6value = {CVP¦Sign of the porter VII}
|Input6note = Created using 120 incandescent energy and 1 dragonstone necklace, other alternatives are available
|Input4 = Third Age iron
|Input4num = {{#expr:14*.945}}
|Input4note = With Preservationist 5
|Input5 = Zarosian insignia
|Input5num = {{#expr:14*.945}}
|Input5note = With Preservationist 5
|Output1 = Large crate (historic components)
|Output1num = {{#expr:1/63}}
|Output2 = Classic components
|Output2num = {{#expr:57/63}}
|Output2value = {Matcost¦Classic components¦raw}
|Output2note = Classic components can be turned into small and large crates much like the historical components
|Output3 = Timeworn components
|Output3num = 0.01
|Output3value = {Matcost¦Timeworn components¦raw}
|Output3note = Timeworn components can be turned into small and large crates much like the historical components
|Output4 = Vintage components
|Output4num = 0.01
|Output4value = {Matcost¦Vintage components¦raw}
|Output4note = Vintage components can be turned into small and large crates much like the historical components
|Output5 = Zarosian insignia
|Output5num = 371
|Output5isph = y
|Output6 = Third Age iron
|Output6num = 371
|Output6isph = y
|Location = Kharid-et Dig Site
|Category = Processing
|Members = Yes
|Intensity = Low
|Details = The profit rate assumes around {{#expr:{{#var:mats per artefact}} round 1}} Third Age iron and Zarosian insignia combined are received per artefact, reducing the amount you need to buy.

You can use Calculator:Archaeology/Hotspot to figure out how many artefacts per hour you can dig up. Disable "Hide low level excavations?" so you can see the venator remains hotspot and enable "Stats for Nerds" to see the artefacts rate. Multiply by 50 or 60 to give yourself 10 minutes to restore artefacts, disassemble items and create the crates.

In this method you create signs of the porter in an amount sufficient for upkeep of an hour, gathering of artefacts from venator remains in the Kharid-et Dig Site (starting from level 5). Then repair the artefacts and disassemble them, followed by disassembling items for protective components and padded parts, to create a large crate (historic components).

==Gathering==
This method uses Excavating Venator remains as a basis, however instead of selling the materials, you will be repairing the artefacts venator dagger and venator light crossbow to get historical, classic, timeworn, and vintage components from their disassembly.

The auto-screener v1.080 will automatically turn all potential ancient gravel into Third Age iron and Zarosian insignia with a 50/50 chance. This will often increase your monetary yield compared to sifting the ancient gravel, as it can also award many other items - see Money making guide/Screening ancient gravel for comparison.

Gathering is recommended in 65 minute intervals to minimise wasting waterfiend time.

At level 99, players may be able to get 119 artefacts in 65 minutes with least effort (but holding space bar) this equates to about 91 artefacts in 50 minutes as outlined. Check excavation speed to see how much you are expected to make as this method is streamlined for level 70 and 62 artefacts in the 50 minute interval. 

==Processing==
This method requires the disassembly of about 200 items which takes approximately 3 minutes. The prices of protective components and padded parts displayed above are a rough estimation, you should use these calculators to find better options to obtain these materials: protective, padded.

The restoration and disassembly of another 63 artefacts which takes another 7 minutes. The creation of a large crate of historical components requires fewer materials so it is probably more worth-while. After multiple hours, multiple crates of different materials will need to be made to be able to profit from those components, especially classic components.
{{#vardefine:hist_lg|{{#expr:({{GEP|Large crate (historic components)}} - 100*{{Matcost|Padded parts|raw}} - 2*{{Matcost|Protective components|raw}})/1000 }} }}{{#vardefine:class_lg|{{#expr:({{GEP|Large crate (classic components)}} - 100*{{Matcost|Padded parts|raw}} - 2*{{Matcost|Protective components|raw}})/1000 }} }}{{#vardefine:tw_lg|{{#expr:({{GEP|Large crate (timeworn components)}} - 100*{{Matcost|Padded parts|raw}} - 2*{{Matcost|Protective components|raw}})/25 }} }}{{#vardefine:vint_lg|{{#expr:({{GEP|Large crate (vintage components)}} - 100*{{Matcost|Padded parts|raw}} - 2*{{Matcost|Protective components|raw}})/25 }} }}{{#vardefine:componentValue|{{#expr:0.8*20*{{#var:hist_lg}} + 0.18*5*{{#var:class_lg}} + 0.01*1*{{#var:tw_lg}} + 0.01*1*{{#var:vint_lg}}}}}}
The average value of disassembling a venator dagger or light crossbow is {{Coins|{{#var:componentValue}} round 0}} while the cost of creation is {{Coins|-{{#vardefineecho:matCost|{{#expr:{{GEP|Third Age iron|14}} + {{GEP|Zarosian insignia|14}}}}}}}} promising a profit of roughly {{Coins|{{#var:componentValue}}-{{#var:matCost}} round 0}} per repaired and disassembled piece.
}}
