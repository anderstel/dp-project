import pandas as pd
import geopandas as gpd

# got this using Anastasia's Claude prompts. not 100% sure how it all works

# my API key
CARTO = 'https://basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png?key=cb1_5ju8_1_30754e125a1f3dd3a73085c5'
ATTR = '© CARTO, © OpenStreetMap contributors'

# this is what Claude gave, but I want it to be able to figure this out itself using the data available...
# after all, I want to be able to repurpose this for other features if I feel like it
feature = '129A'
values = {
    '129A-1' : 'Identical',
    '129A-2' : 'Different'
}

frames = []
for de, label in values.items():
    g = gpd.read_file(f'https://wals.info/feature/{feature}.geojson?domainelement={de}')
    g['value'] = label
    g['language_name'] = g['language'].map(lambda lang: lang['name'])
    g['wals_id'] = g['language'].map(lambda lang: lang['id'])
    g['iso_639-3'] = g['language'].map(lambda lang: lang['iso_codes'])
    frames.append(g)

gdf = gpd.GeoDataFrame(pd.concat(frames, ignore_index=True), crs='EPSG:4326')
#print(gdf.head())

#uva ai chat gpt6 recommended this to see what's going on
#print(g.columns.tolist())
#print(g.iloc[0].drop(labels="geometry").to_dict())

# add the other things to the tooltip if you want to see them
m = gdf.explore(column='value', categorical=True, tiles=CARTO, attr=ATTR,
    tooltip=['language_name', 'iso_639-3'], marker_kwds={'radius' : 4})
m.save('wals_129A.html')
