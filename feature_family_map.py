import pandas as pd
import geopandas as gpd
import matplotlib.colors as colors
#import functions.py as fun

# idk if this variable has to be global really
FEATURE = '129A'

# my API key
CARTO = 'https://basemaps.cartocdn.com/rastertiles/light_all/{z}/{x}/{y}.png?key=cb1_5ju8_1_30754e125a1f3dd3a73085c5'
ATTR = '© CARTO, © OpenStreetMap contributors'

def read_glottolog_languages():
    '''
    Returns a df from all the languages from the languages.csv glottolog file
    '''
    desired_columns = ['Macroarea', 'Latitude', 'Longitude', 'Family', 'Subfamily', 'ISO_codes']

    lang_df = pd.read_csv('languages.csv', usecols=desired_columns).fillna('')

    return lang_df

def wals_geo_df(feature):
    # I would like to get these two things from the html, using the feature code
    number_of_levels = 2
    title = 'Hand and Arm'

    data = []
    for level in range(1, number_of_levels+1):
        g = gpd.read_file(f'https://wals.info/feature/{feature}.geojson?domainelement={feature}-{level}')
        g['ISO_codes'] = g['language'].map(lambda lang: lang['iso_codes'])
        data.append(g)

    gdf = gpd.GeoDataFrame(pd.concat(data, ignore_index=True), crs='EPSG:4326')
    #print(gdf.info())

    return gdf

wals_gdf = wals_geo_df(FEATURE)

glotto_df = read_glottolog_languages()

gdf = wals_gdf.merge(glotto_df, on='ISO_codes', how='left')
#print(gdf.info())

# add the other things to the tooltip if you want to see them
m = gdf.explore(
    column='value_name',
    categorical=True,
    tiles=CARTO, attr=ATTR,
    tooltip=['name', 'Family'],
    marker_kwds={'radius' : 4},
    cmap=colors.ListedColormap(['#CA9FE6','#8941B1']),
)

m.save(f'wals_{FEATURE}.html')
