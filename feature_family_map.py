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
    desired_columns = ['Macroarea', 'Latitude', 'Longitude', 'Family', 'ISO_codes']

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

    # would be a problem if using more than two variables!
    # gdf['final_category'] = title + ': ' + gdf[f'{title.lower().replace(" ", "_")}']
    #print(gdf.info())

    # cleaning
    # NOTE: dropping the duplicates here results in the loss of valid language data, which will only become invalid
    # once it is time to combine with the glottolog data. Would it be better to cut all the extra from the start, or keep these languages
    # for the first table (contingency table) and only remove duplicates and iso-less languages later?
    extraneous_columns = ['id', 'value_numeric', 'value_name', 'icon', 'language']
    gdf = gdf.drop(columns=extraneous_columns).drop_duplicates(subset='iso_codes', keep=False)
    gdf = gdf[gdf['iso_codes'] != '']

    return gdf

def report_uniques(df):
    '''
    Helper function used for sniffing out issues. Takes a dataframe and prints how many unique values there are per column.
    '''

    print(f'Total rows: {len(df)}')

    for column_name, column in df.items():
        print(f'Unique "{column_name}" values: {column.nunique()}')

    print()

# get wals gdf of both features
wals_gdf_1 = wals_geo_df(FEATURE1)
wals_gdf_2 = wals_geo_df(FEATURE2)

wals_gdf_combined = wals_gdf_1.merge(wals_gdf_2[['iso_codes', 'finger_and_hand']], on='iso_codes', how='inner').dropna()

# simple crosstab works for this df, but i need it to work for the final df so i can split by macroarea
# I also need to preserve the four iso codes
print(pd.crosstab(wals_gdf_combined['finger_and_hand'], wals_gdf_combined['hand_and_arm']))

glotto_df = read_glottolog_languages()

gdf = wals_gdf_combined.merge(glotto_df, on='iso_codes', how='left').dropna()
gdf['family'] = gdf['family'].fillna(gdf['name'])

'''
families_gdf = gdf.dissolve(by='family', as_index=False).drop(columns=['name', 'iso_codes'])

# creates the interactive map
m = gdf.explore(
    column='hand_and_arm',
    categorical=True,
    tiles=None,
    tooltip=['name', 'family'],
    tooltip_kwds={'aliases' : ['Language', 'Family']},
    marker_kwds={'radius' : 4},
    #legend_kwds={'caption' : 'Vocabulary'},
    style_kwds={'fillOpacity' : 1.0},
    cmap=colors.ListedColormap(['#540d6e','#ee4266', '#ffd23f', '#3bceac']),
    name='Languages'
)

# add the family groups using the first map
families_gdf.explore(
    m=m,
    tiles=None,
    tooltip=['family'],
    tooltip_kwds={'aliases' : ['Family']},
    marker_kwds={'radius' : 9},
    style_kwds={
        'fillOpacity' : 0,
        'color' : '#545454',
        'weight' : 1
    },
    highlight_kwds={
        'fillOpacity' : 0.5,
        'color' : '#2b2b2b',
        'fillColor' : '#2b2b2b'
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

m.save(f'wals_map_2.html')
'''
