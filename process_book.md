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

Nov 27

Worked on: 
- getting a feel for phyloxml output, as I plan to use PhyloXML module

Problems encountered: 
- unfamiliar territory

Learned:
- phyloxml has a similar structure to html; objects are embedded in recursive clades. the tag ```<name>``` is what indicates the name of the actual member, not just a group (in this case an individual language variety).

Resources: 
- biopytho pyhloxml intro: https://biopython.org/wiki/PhyloXML
- skimming through the output phyloxml files (was not intuitive finding how to get it per group)

---
---

Nov 30

Worked on:
- trying to find a way to get the data off of WALS. not intuitive
- i think i'll use the xml files but I'm not sure

Problems encountered:
- the whole research question I was looking at doing might not work out well because very few of the languages displayed for feature 129A are the languages for feature 130A. So a contingency table is no longer an option. I'm just going to see what happens at this point.

---
---

Dec 1

Things worked on:
- Looked at an uncountable amount of stack exchange posts trying to understand how to read xml, but eventually figured it out
- Wrote 2 lines of code over the space of an hour
- Stared at the code and stack overflow for a very long time
- Still couldn't figure out how to properly gather the data from this xml file

Problems encountered:
 - I have no idea what's going on
 - geopandas explore() didn't work at all, OpenStreetMap gave me a completely blocked map, I don't know why, I don't know how to fix it
 - is it stupid that I'm not using the GeoJSON thing from my source? I just have no idea how it works

Resources:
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

Dec 2

Things worked on: 
- changing approaches from using WALS XML to the GeoJSON provided (so all my previous work was essentially pointless)
- finding out a map to use (Anastasia helped me work through one part, getting answers from Claude, which helped but left me not knowing how to continue)
- figuring out how to get other info that was stored on the 'language' objects (I think that's what they were?) using the GeoJSON
- created a text to do list to try to get my thoughts together

Problems encountered:
- the whole process was a struggle; I assumed every hurdle I encountered meant I was doing everything wrong, so I didn't know how to get through without guidance. For example, when I saw I would need an API key to retrieve the world map, I thought that meant I was using the totally wrong approach and started searching all over to try finding a different solution. But it turned out the best approach was to just request the key.

Resources used:
- UvA AI chat
- Claude (as prompted by Anastasia)

What I learned:
- you need an API key these days to use interactive maps. All the previous info (and chatbot produced info) made it seem like you could create an interactive map easily, but Anastasia and I found out that there were more steps. I have the API key for one now
- it was better to start with the JSON, making my previous work a waste of time.

---
---

Dec 3

Worked on:
- getting family information from glottolog (finding the right downloads, turning into dataframe)
- trying to change the claude way into a method that made more sense to me
- reorganizing

Problems:
- not sure how organize everything; I started a separate file for functions, but couldn't figure out if that actually made sense
- don't know how json works
- don't know how to get the dictionary into the geopandas df (one of the columns is a column full of dictionaries, and I want values from said dictionary-column)
- at this point I'm worried, because everything I have so far looks like it's the equivalent of a quick afternoon activity

Resources:
- glottolog.org 
  - https://glottolog.org/meta/downloads
  - https://github.com/glottolog/glottolog-cldf/tree/master/cldf
  - uva ai chat (mainly looking for options on how to do different things, but I didn't implement much)

Learned:
- apparently you can merge a pandas df with a geopandas df and preserve the type of whichever one you call the merge on
- my use of glottolog might be useless in this case, because WALS also had language family info. However, it did allow me to avoid scraping and just use glottolog's preexisting csv instead, which I also think would make more sense in the real world: if someone has already gathered the data for you, why scrape?

---
---

Dec 4

Worked on:
- reading leaflet/folium documentation and looking into options of how to show the language families how I want to
 - trying to figure out what's possible
 - deciding what's realistic 

Problems:
- haven't changed much in the actual code since last time I worked on it
- I am realizing that the outcome I had wanted is too ambitious (if I want to stick to code I actually understand, and not copy paste large mysterious code chunks from chatbots)

Resources:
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
