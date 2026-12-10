# Name: Rebecca Turville
#
# Sources:  wals.info, glottolog.org
#
# Data processing project which creates a contingency table and map to show connections between two WALS
# features (in this case feature 129A and 130A). It expects that the two features come from mostly the same sample of languages.
# Could be used later for other feature comparisons, with a some changes

import pandas as pd
import geopandas as gpd
import folium
import matplotlib.colors as colors
import matplotlib.pyplot as plt
from bs4 import BeautifulSoup
import requests
import numpy as np

# is global necessary?
FEATURE1 = '129A'
FEATURE2 = '130A'

# my API key is at the end of the carto link
CARTO = 'https://basemaps.cartocdn.com/rastertiles/light_all/{z}/{x}/{y}.png?key=cb1_5ju8_1_30754e125a1f3dd3a73085c5'
ATTR = '© CARTO, © OpenStreetMap contributors'
from requests import get, RequestException
from contextlib import closing
import time

# reusing this which was given for a previous assignment
def simple_get(url, max_retries=3):
    """
    Attempts to get the content at `url` by making an HTTP GET request.
    If the content-type of response is some kind of HTML/XML, return the
    text content, otherwise return None.
    Retry up to `max_retries` times on HTTP errors with a 1-second delay.
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/56.0.2924.76 Safari/537.36'
        }
        for _ in range(max_retries):
            with closing(get(url, stream=True, headers=headers)) as resp:
                if is_good_response(resp):
                    return resp.content
                else:
                    print(f"Recieved a HTTP {resp.status_code} ERROR for {url}.")
                    print("Retrying in 1 second...")
                    time.sleep(1)
        print("-------------------------------------")
        print(f"Retrieving {url} FAILED. Visit this URL in your browser to confirm correctness.")
        print("-------------------------------------")
        return None
    except RequestException as e:
        print(f"The following error occurred during HTTP GET request to {url}: {str(e)}")
        return None

# reusing this which was given for a previous assignment
def is_good_response(resp):
    """
    Returns true if the response seems to be HTML, false otherwise.
    """
    content_type = resp.headers['Content-Type'].lower()
    return (resp.status_code == 200
            and content_type is not None
            and content_type.find('html') > -1)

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
    source = simple_get(f'https://wals.info/feature/{feature_id}')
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
    Takes the WALS feature id, gets the WALS GeoJson from the associated feature page,
    returns a new cleaned geopandas df.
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

    # cleaning
    extraneous_columns = ['id', 'value_numeric', 'value_name', 'icon', 'language']
    gdf = gdf.drop(columns=extraneous_columns)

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

# merge wals feature data on language names
wals_gdf_combined = wals_gdf_1.merge(wals_gdf_2[['name', 'finger_and_hand']], on='name', how='inner').dropna() #is this dropna necessary?
print(wals_gdf_combined.info())
wals_gdf_combined.to_csv('wals_gdf_combo.csv', index=False)

# plotting overlap
crosstb_wals = pd.crosstab(wals_gdf_combined['finger_and_hand'], wals_gdf_combined['hand_and_arm'])
plt.show()

# combining wals feature data with family & macroarea data from glottolog
glotto_df = read_glottolog_languages()
gdf = wals_gdf_combined.merge(glotto_df, on='iso_codes', how='inner').dropna()

# cleaning the main df
# missing or "other" family name replaced with language name
gdf.replace({'family': {'Other': np.nan}})
gdf['family'] = gdf['family'].fillna(gdf['name'])

# as a result of dropping duplicates and empty ISO codes,
# a handful of languages are ignored for the sake of the macroarea inspection and making the map
# missing or duplicated iso_codes are removed, duplicates are dropped
gdf = gdf[gdf['iso_codes'] != '']
gdf = gdf.drop_duplicates(subset='iso_codes', keep='first')
gdf.to_csv('big_gdf.csv', index=False)

print()
print(pd.crosstab(gdf['finger_and_hand'], gdf['hand_and_arm']))

'''

families_gdf = gdf.dissolve(by='family', as_index=False).drop(columns=['name', 'iso_codes'])

# new idea: wals-gdf-1 explore
# followed by wals-gdf-2 explore
# followed by family explore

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
