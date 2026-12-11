# Data Processing final project
By: Rebecca Turville

### probably start with ```project_description.md```
I don't know what a readme usually looks like, but in any case, the rest of all this should (hopefully) make more sense after reading the project description.

### program part 1: ```wals_geo_data.py```
This is the first of two python programs. Basically all it needs is the two WALS feature id: in this case, feature '129A' and feature '130A', which correspond to 'hand and arm' data and 'finger and hand' data respectively.

### program part 2: ```visualize_and_map.py```
This is the second of the two python programs. It uses what was created in ```wals_geo_data.py``` in order to make a 2x2 heatmap, a barplot, and the interactive map 

### heatmap: ```vocab_distribution.png```
This 2x2 heatmap shows that it was most common for a language in this sample to have three distinct words for "finger", "hand", and "arm" (English being a great example of this); 309 languages fall into this category. The second most common was having no arm-hand distinction, but a separate word for "finger"; the other two combinations are very uncommon, although there are indeed 15 languages documented in this sample that use one word to mean "finger", "hand", and "arm."

**NOTE:** there are some languages that were valid for the heatmap (which only required WALS data), but which had to be dropped for the bar plot and map because they either had missing ISO codes or there were duplicates caused by several (closely related) languages sharing the same ISO code. So keep in mind about 18 languages out of the 550+ were dropped after the heatmap was made.

### bar chart: ```macroareas_barplot.png```
The bar plot shows a few different things. 
- One thing that is immediately visible is that most of the languages in this sample originate in the Americas, especially North America. This is something to keep in mind about the data.
- Looking at each lefthand-bar, you can see that it was by far more common to have different words for 'finger and hand' across all areas (represented by more blue), except for Australia, where a noticeably larger group of languages had no finger-hand vocabulary distinction.

### the interactive map: ```feature_family_map.html```
- Each colored dot represents a language; not necessarily the only location in which that language is spoken, but an approximate location from where it originates, or where the data on that language was recorded (I'm assuming this to be the case, but check wals.info to be certain where the point locations are sourced from).
- The gray circle around each language can be hovered over to highlight the entire language family that the language is in. The language family layer can be toggled off if desired in the layers menu (accessed with the layers icon on the upper right).
- Hover over a colored language dot to see the language name and the corresponding finger-hand-arm vocabulary, which is also indicated by color. Each finger-hand-arm vocabulary configuration is colored differently, which gives an overview of where in the world the least and most common vocab configurations come from.

### an apology
I'm sorry the png files & their captions, plus the map & its information, are all separate from each other! I tried to put paragraph captions into the plots but couldn't figure it out in time, and the map html comes as the output from the gdf.explore() function so I didn't want to mess with it directly. 

I'm also sorry that I turned this in a day late, which is purely because I was fully prepared to have it all polished and ready to go on 'Friday the 10th'. But Thursday was the 10th. And I only realized that on the Friday the 11th.
