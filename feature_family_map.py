# Name: Rebecca Turville
#
# Sources:  wals.info, glottolog.org
#
# Data processing project which creates a contingency table and map to show connections between two WALS
# features (in this case feature 129A and 130A). It requires that the two features come from the exact same sample of languages.
# Could be used later for other feature comparisons, with a few changes.

import pandas as pd
import geopandas as gpd
import folium
import matplotlib.colors as colors
from bs4 import BeautifulSoup
import requests

# is global necessary?
FEATURE1 = '129A'
FEATURE2 = '130A'

# my API key is at the end of the carto link
CARTO = 'https://basemaps.cartocdn.com/rastertiles/light_all/{z}/{x}/{y}.png?key=cb1_5ju8_1_30754e125a1f3dd3a73085c5'
ATTR = '© CARTO, © OpenStreetMap contributors'

def read_glottolog_languages():
    '''
    Returns a df from all the languages from the languages.csv glottolog file
    '''
    desired_columns = ['Latitude', 'Longitude', 'Family', 'ISO_codes']

    # if language doesn't have a family, leave blank
    lang_df = pd.read_csv('languages.csv', usecols=desired_columns)

    # rename the columns (found this way on stackoverflow)
    lang_df.columns = [c.lower().replace(' ', '_') for c in lang_df.columns]

    return lang_df

def wals_feature_info(feature_id):
    '''
    Takes the specified WALS feature id and returns the feature title and
    how many levels/values there are in the feature. I can't decide if this function
    really needs to exist when the user could just put in the info manually..
    '''
    source = requests.get(f'https://wals.info/feature/{feature_id}').text
    soup = BeautifulSoup(source, 'lxml')

    # find number of levels, used to loop through later
    values_table = soup.find('table')
    nr_of_levels = len(values_table.find_all('tr'))

    # find the title, only keep the subtitle
    full_title = soup.find('h2').text
    title = full_title.split(':')[1].strip()

    return nr_of_levels, title

def wals_geo_df(feature_id):
    '''
    Takes the WALS feature id, returns a new geopandas df
    using the WALS GeoJson from the feature page.
    '''
    nr_of_levels, title = wals_feature_info(feature_id)

    # for the amount of feature levels, this will retrieve the geojson for that feature
    data = []
    for level in range(1, nr_of_levels+1):
        g = gpd.read_file(f'https://wals.info/feature/{feature_id}.geojson?domainelement={feature_id}-{level}')
        g['iso_codes'] = g['language'].map(lambda lang: lang['iso_codes'])
        data.append(g)

    gdf = gpd.GeoDataFrame(pd.concat(data, ignore_index=True), crs='EPSG:4326')

    # maybe fix later: inefficient to store the name repeated in the whole column
    gdf[f'{title.lower().replace(" ", "_")}'] = gdf['value_name']
    #print(gdf.info())

    extraneous_columns = ['id', 'value_numeric', 'value_name', 'icon', 'language']
    gdf = gdf.drop(columns=extraneous_columns)

    return gdf

# get wals gdf of both features
wals_gdf_1 = wals_geo_df(FEATURE1)
wals_gdf_2 = wals_geo_df(FEATURE2)

wals_gdf_combined = wals_gdf_1.merge(wals_gdf_2[['iso_codes', 'finger_and_hand']], on='iso_codes')

glotto_df = read_glottolog_languages()

gdf = wals_gdf_combined.merge(glotto_df, on='iso_codes', how='left')
gdf['family'] = gdf['family'].fillna(gdf['name'])
print(gdf.info())

'''
families_gdf = gdf.dissolve(by='Family', as_index=False).drop(columns=['id', 'value_numeric', 'value_name', 'icon', 'language', 'name', 'iso_codes'])

# creates the interactive map
m = gdf.explore(
    column='value_name',
    categorical=True,
    tiles=None,
    tooltip=['name', 'Family'],
    marker_kwds={'radius' : 4},
    legend_kwds={'caption' : feature_title}
    cmap=colors.ListedColormap(['#B58BD0','#FFB000']),
    name='Languages'
)

# add the family groups using the first map
families_gdf.explore(
    m=m,
    tiles=None,
    tooltip=False,
    color='#303030',
    marker_kwds={'radius' : 5},
    style_kwds={
        'fillOpacity' : 0,
        'stroke' : False
    },
    highlight_kwds={
        'stroke' : True,
        'fillOpacity' : 0
    },
    name='Language families'
)

# this adds the raster tiles from carto db separately, so the name can be customized in the layercontrol
folium.TileLayer(
    tiles = CARTO,
    attr = ATTR,
    name = 'Basemap',
    overlay = False
).add_to(m)

folium.LayerControl().add_to(m)

m.save(f'wals_{FEATURE}.html')
'''
