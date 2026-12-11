Process book

At the start of the project, create a process book in which you keep track of your progress during the project. Note that it is not necessary to describe in detail what you have been working on every day. Just describe your most important findings and challenges during the project. And document the resources you’ve used (documentation, data resources, tutorials, videos etc.). Some things to keep in mind:

- Don’t forget the process book. Maintain it every day you’ve worked on the project. This is the main way for us to see what you’ve learned and is an important part of the evaluation.
- Don’t use it for everything. Don’t spend too much time on your process book! Ten minutes every day you’ve worked on the project on this, should be more than enough.
- Keep it simple and short. Use simple language, short sentences, and be as straightforward as possible when documenting your learning process.

(only spend 10 minutes on it in a day!)

---
Date of entry:
- What I’ve worked on:
- What problems I encountered:
- What I learned:
- Which resources did I use:

---
---

# Nov 27

**Worked on:**
- getting a feel for phyloxml output, as I plan to use PhyloXML module

**Problems encountered:** 
- unfamiliar territory

**Learned:**
- phyloxml has a similar structure to html; objects are embedded in recursive clades. the tag ```<name>``` is what indicates the name of the actual member, not just a group (in this case an individual language variety).

**Resources:** 
- biopytho pyhloxml intro: https://biopython.org/wiki/PhyloXML
- skimming through the output phyloxml files (was not intuitive finding how to get it per group)

(note from later: I did not use phyloXML at all, not even once)

---
---

# Nov 30

**Worked on:**
- trying to find a way to get the data off of WALS. not intuitive
  - looked through the html to gague feasibility/targets of scraping; explored downloads (of various formats)
- i think i'll use the xml files but I'm not sure

**Problems encountered:**
- the whole research question I was looking at doing might not work out well because very few of the languages displayed for feature 129A are the languages for feature 130A. So a contingency table is no longer an option. I'm just going to see what happens at this point.

---
---

# Dec 1

**Things worked on:**
- Looked at an uncountable amount of stack exchange posts trying to understand how to read xml data into python, but eventually figured it out
- Wrote 2 lines of code over the space of an hour
- Stared at the code and stack overflow for a very long time
- Still couldn't figure out how to properly gather the data from this xml file

**Problems encountered:**
 - I have no idea what's going on
 - geopandas explore() didn't work at all, OpenStreetMap gave me a completely blocked map, I don't know why, I don't know how to fix it
 - is it stupid that I'm not using the GeoJSON thing from my source? I just have no idea how it works

**Resources:**
- five million google searches 
- https://stackoverflow.com/questions/65745554/parse-xml-into-pandas-dataframe-python-3-8-elementtree
- https://stackoverflow.com/questions/2170610/access-elementtree-node-parent-node
- uva ai: I was asking how to use xml.etree.ElementTree etc., then ended up back on stack exchange because I was still confused
- https://plotly.com/python/lines-on-tile-maps/
- https://geopandas.org/en/stable/docs/user_guide/interactive_mapping.html
- https://geopandas.org/en/stable/getting_started/introduction.html#Concepts
- https://docs.python.org/3/library/xml.etree.elementtree.html
- https://geopandas.org/en/stable/gallery/create_geopandas_from_pandas.html

---
---

# Dec 2

**Things worked on:** 
- changing approaches from using WALS XML to the GeoJSON provided (so all my previous work was essentially pointless)
- finding out a map to use (Anastasia helped me work through one part, getting answers from Claude, which helped but left me not knowing how to continue)
- figuring out how to get other info that was stored on the 'language' objects (I think that's what they were?) using the GeoJSON
- created a text to do list to try to get my thoughts together

**Problems encountered:**
- the whole process was a struggle; I assumed every hurdle I encountered meant I was doing everything wrong, so I didn't know how to get through without guidance. For example, when I saw I would need an API key to retrieve the world map, I thought that meant I was using the totally wrong approach and started searching all over to try finding a different solution. But it turned out the best approach was to just request the key.

**Resources used:**
- UvA AI chat
- Claude (as prompted by Anastasia)
- https://docs.carto.com/carto-user-manual/developers/managing-credentials/api-access-tokens
- https://carto.com/basemaps/apikey/

**What I learned:**
- you need an API key to use interactive maps. Apparently this is a more recent development; all the searches (and chatbot responses) made it seem like you could create an interactive map easily, but Anastasia and I found out that there were more steps. I have the API key for one now, so I can use map tiles from Carto (apparently the map is a bunch of square images, or tiles, that you request from the people who have them)
- it was better to start with the JSON, making my previous work a waste of time.

---
---

# Dec 3

**Worked on:**
- getting family information from glottolog (finding the right downloads, turning into dataframe)
- trying to change the claude way into a method that made more sense to me
- reorganizing

**Problems:**
- not sure how organize everything; I started a separate file for functions, but couldn't figure out if that actually made sense
- don't know how json works
- don't know how to get the dictionary into the geopandas df (one of the columns is a column full of dictionaries, and I want values from said dictionary-column)
- at this point I'm worried, because everything I have so far looks like it's the equivalent of a quick afternoon activity

**Resources:**
- glottolog.org 
  - https://glottolog.org/meta/downloads
  - https://github.com/glottolog/glottolog-cldf/tree/master/cldf
  - uva ai chat (mainly looking for options on how to do different things, but I didn't implement much)

**Learned:**
- apparently you can merge a pandas df with a geopandas df and preserve the type of whichever one you call the merge on
- got a better understanding of geopandas gdf.explore(), which makes the interactive map
- my use of glottolog might be useless in this case, because WALS also had language family info. However, it did allow me to avoid scraping and just use glottolog's preexisting csv instead, which I also think would make more sense in the real world: if someone has already gathered the data for you, why scrape?

---
---

# Dec 4

**Worked on:**
- reading leaflet/folium documentation and looking into options of how to show the language families how I want to
 - trying to figure out what's possible
 - deciding what's realistic 

**Problems:**
- haven't changed much in the actual code since last time I worked on it
- I am realizing that the outcome I had wanted is too ambitious (if I want to stick to code I actually understand, and not copy paste large mysterious code chunks from chatbots)

**Learned:**
- ()

**Resources:**
- uva ai chat 
- https://carto.com/basemaps/
- https://stackoverflow.com/questions/71128054/column-color-based-when-ploting-a-geodataframe-with-explore-method
- https://siegal.bio.nyu.edu/color-palette/
- https://davidmathlogic.com/colorblind/#%23D81B60-%231E88E5-%23FFC107-%23004D40-%23C499E0-%238941B1-%23ECD845-%23D88D2B
- https://python-visualization.github.io/folium/latest/getting_started.html
- https://python-visualization.github.io/folium/latest/user_guide/plugins.html
- https://python-visualization.github.io/folium/latest/user_guide/geojson/geojson.html

---
---

# Dec 5

**Worked on:**
- grouping by language families
- cover

**Problems:**
- it was often very unclear if I should be looking for solutions related to GeoJson (the data), geopandas explore (which is how the interactive map is made), or folium (the engine powering the map, I believe?)
- had to try many different iterations of the map to troubleshoot and make tweaks
- a lot of troubleshooting with folium FeatureGroups; I tried at first to make one FeatureGroup per language family, which turned into a very long list of map layers that made the map very slow. in the end I'm still not using FeatureGroups (sigh)
- data is not totally clean, so a few things are buggy (e.g., a language somehow being part of the "Pama-Nguyan" family at the same time as a family called "other")
- mouse hover over one layer blocks the other layer, ruining my visualization of language family

**Learned:**
- you can dissolve the geopandas dataframe by categories in a column in order to get one object comprising all the points in that category. this is how i made language family highlights
- style options for the markers
- customizing the style options by mouse hover (aka, highlights)
- how to use folium LayerControl
- how to create multiple layers from different geopandas dataframes with gdf.explore()

**Resources:**
- uva ai chat (generally just leaves me with more questions than answers)
- https://leafletjs.com/reference-1.9.4.html#featuregroup
- so many geojson and folium documentation pages that I haven't kept track of and won't be able to remember anyway

---
---

# Dec 6

**Worked on:**
- a function to scrape two key pieces of info from a given WALS feature page, which are now used in the function that creates the geodataframe for that feature
- adding the second language feature instead of just one (for my original goal, which was to examine the relationship between WALS feature 129A and 130A)
- combining the data from the two features
  - editing and re-editing the data gathering parts for an eternity, in purgatory

**Problems:**
- hard to avoid redundancy (or a lot of duplication) in the code or in the dataframes
- I kept creating new problems by fixing old ones, particularly regarding parts that lead into other parts (getting feature info -> getting geodataframes -> combining data -> mapping data)
- spent a huge amount of time tpday trying to plan everything out, but every time I would start on the plan I would realize it had issues, and then I'd spend even longer making a new plan
- went down a long rabbit hole trying to find a new research question under the assumption that the one I'd been working toward wouldn't work (then found out it was actually fine)
- I seem to have forgotten a lot

**Learned:**
- my original research question is possible; I was wrong when I thought the two features I wanted to investigate had come from different samples of languages
- you can make contingency tables using pandas.crosstab()
- in order to use pandas.crosstab(), the two variables of comparison need to be their own columns
- in-line loop to rename df columns (for standardizing the names)

**Resources:**
- many google searches
- many quick glances at stackoverflow pages
- a handful of uva ai chat queries
- the video from this page of the course https://sp.proglab.nl/wikipedia/scraping

---
---

# Dec 7

**Worked on:**
- combination of data: troubleshooting
- revisualizing the map
- combining data on the map (did not succeed)
- discussing progress at science park

**Problems:**
- something is wrong with how I'm putting the data together, and I'm having issues troubleshooting what it is (I have more rows than expected but don't know why)
- I haven't yet found the best way to get the data from both variables onto the map, due to how geopandas explore() works
- made some changes that turned out to be a dead end, so I had to undo the changes
- it looks like I still have to change or add to my research question

**Learned:**
- 

**Resources**
- google searches
- pandas documentation
- geopandas documentation

---
---

# Dec 8

**Worked on:**
- brainstorming new ways to visualize/explore the data (the map alone does not seem to suffice)
- removing duplicates; cleaning data (sounds simple, but it was a long process involving many print statements and many tweaks)

**Problems:**
- took a lot of troubleshooting to find where things were going wrong
- had to decide how to handle language varieties that share the same ISO code
- even after a lot of hunting and searching, I need to decide if it's better to drop for the whole 

**Learned:**
- ISO-639-3 codes aren't perfectly unique to each language variety. Some (closely related) varieties share the same code, likely due to the fact that they aren't documented well and/or that it's disputed whether they are substantially different enough to be considered distinct languages.
- looks like it should be fairly straightforward to use pandas.crosstab() to make bar plots
- was reminded about the existence of pd.DataFrame.duplicated(), pd.DataFrame.drop_duplicates(), and the need for carefully checking that everything comes out as expected!

**Resources:**
- google searches
- stack overflow
- pandas documentation
- https://www.geeksforgeeks.org/python/using-pandas-crosstab-to-create-a-bar-plot/
- many many more pages I looked at briefly



---
---

# Dec 9

**Worked on:**
- rearranging cleaning of data
- plotting other aspects of the data

**Problems:**
- a site I acces using my code (wals.info) went down repeatedly, causing a lot of delays in working on things today
- I kept getting stuck coneptualizing/planning exactly how the data needed to be arranged in order to plot it in different ways
- I have not yet found a good way to put everything into one document

**Learned:**
- I've seen so many pages and examples and documentation but I doubt I'll remember most of it
- Not only was it difficult to make a bar chart with the primary language counts, a heatmap made more sense as a contingency table equivalent and was much much easier
- there is something called seaborn which also uses matplotlib and makes it easy to make heatmaps
- it's going to be 

**Some of the resources used:**
- pandas documentation
- many google searches
- many stack overflow pages looked at
- https://stackoverflow.com/questions/63014596/combining-two-stacked-bar-plots-for-a-grouped-stacked-bar-plot
- uva ai chat (mainly a massive waste of time, as usual)

---
---

# Dec 10
**Worked on:**
- plotting and organizing (test) data in order to plot (resulting in about 50 lines of code in my test file)

**Problems:**
- difficult to find exactly the information I wanted from various sources
- was difficult at first to keep values organized and not mix them up (since both of my features contain values named "Identical" and "Different", which of means something different per feature)

**Learned:**
- how to overlay two figures into one with matplotlib
- fun plot customization, like bar texture (hatch)
- pandas crosstab() result can be made directly into a dataframe. that was a close save, I almost went down the rabbit hole of trying to manually do all the data transformation to get it there

**Resources:**
- I looked at many more than listed here: google searches, stack overflows, reddit posts, matplotlib documentation, pandas documentation, etc.
- https://stackoverflow.com/questions/63014596/combining-two-stacked-bar-plots-for-a-grouped-stacked-bar-plot
- https://python-graph-gallery.com/6-change-bars-texture/
- https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.plot.html
- chatbot again, made things a lot harder sometimes. helped a little bit at one point for clarifying a thing or two

___
___

# Dec 11

**Worked on:**
Everything - I spent my entire day making changes and organizing and tweaking and labeling and organizing and so on. I hope it's at least nice to look at after today. 

**Problems:**
- don't save geo data to csv! then it's not geo data anymore!

**Resources:**
As usual, these are mostly just random examples; I haven't actually kept track of the dozens of different sites and pages I've actually looked at.
- https://geopandas.org/en/v1.1.1/docs/reference/api/geopandas.GeoDataFrame.to_file.html
- https://geopandas.org/en/v1.1.1/docs/reference/api/geopandas.read_file.html
- https://stackoverflow.com/questions/2969867/how-do-i-add-space-between-the-ticklabels-and-the-axes
- https://geopandas.org/en/stable/docs/reference/api/geopandas.GeoDataFrame.explore.html
- https://python-visualization.github.io/folium/latest/reference.html#folium.features.GeoJsonTooltip
- https://stackoverflow.com/questions/34010205/adding-caption-below-x-axis-for-a-scatter-plot-using-matplotlib
