# Rebecca Turville (with much help from the internet)
# NOTE!! discarding this program, decided to use geojson instead of xml

import pandas as pd
import xml.etree.ElementTree as ET
import html

import geopandas
import matplotlib.pyplot as plt
from geodatasets import get_path

# TO DO: make it into a function called 'read wals xml' or something like that,
# so it takes the feature id as arg, and can be reused
tree = ET.parse('129A.xml')
root = tree.getroot()

feature_name = root.attrib['name']
values = root.findall('v')
langs = root.findall('.//l')

data = []

# loop through all the language tags and get their info
for value in values:
    for language in langs:

        data.append({
            'wals_code' : language.get('c'),
            'name' : language.get('n'),
            'Longitude' : language.get('lng'),
            'Latitude' : language.get('lat'),
            'feature_value' : value.get('description')
        })

df = pd.DataFrame(data)

# to do: clean up dataframe

gdf = geopandas.GeoDataFrame(
    df,
    geometry=geopandas.points_from_xy(df.Longitude, df.Latitude),
    crs="EPSG:4326"
)

# not working!!!!!!!!
# m = gdf.explore()
# m.save('map.html')
