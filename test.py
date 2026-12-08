# testing ground for functions

import pandas as pd
import geopandas as gpd
import requests
from bs4 import BeautifulSoup


# a bunch of sanity checks
'''
print(wals_gdf_1.info())
dupes_1 = wals_gdf_1[wals_gdf_1.duplicated(subset='iso_codes', keep=False)==True]
print(dupes_1[['name', 'iso_codes', 'hand_and_arm']])
#report_uniques(wals_gdf_1)
#print(wals_gdf_1[400:410])

#print(wals_gdf_2[255:260])
print(wals_gdf_2.info())
dupes_2 = wals_gdf_2[wals_gdf_2.duplicated(subset='iso_codes', keep=False)==True]
print(dupes_2[['name', 'iso_codes', 'finger_and_hand']])
#report_uniques(wals_gdf_2)

#print(wals_gdf_combined.info())
#print(wals_gdf_combined['final_category'].head())
#print(wals_gdf_combined[wals_gdf_combined.duplicated()==True])

#print(glotto_df.info())

#print(gdf.info())
#report_uniques(wals_gdf_combined)
'''
