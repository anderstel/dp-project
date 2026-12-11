# Name: Rebecca Turville
#
# Data Sources:  wals.info, glottolog.org
#
# Data processing project part 1
# Gets the data from wals from the two specified features,
# combines them into a nice geopandas dataframe, then saves it to a file.

import pandas as pd
import geopandas as gpd
from bs4 import BeautifulSoup
import requests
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

    # retrieve the geojson for each level in the feature
    data = []
    for level in range(1, nr_of_levels+1):
        g = gpd.read_file(f'https://wals.info/feature/{feature_id}.geojson?domainelement={feature_id}-{level}')
        g['iso_codes'] = g['language'].map(lambda lang: lang['iso_codes'])
        data.append(g)

    gdf = gpd.GeoDataFrame(pd.concat(data, ignore_index=True), crs='EPSG:4326')

    # organize
    gdf[f'{title}'] = gdf['value_name']

    extraneous_columns = ['id', 'value_numeric', 'value_name', 'icon', 'language']
    gdf = gdf.drop(columns=extraneous_columns)

    return gdf, title

def report_uniques(df):
    '''
    Helper function used for sniffing out issues. Takes a dataframe and prints how many unique values there are per column.
    '''
    print(f'Total rows: {len(df)}')

    for column_name, column in df.items():
        print(f'Unique "{column_name}" values: {column.nunique()}')

    print()

if __name__ == "__main__":
    # choose the two features
    # in this case, 129A is 'hand and arm' vocabulary, and 130A is 'finger and hand' vocabulary
    feature_1 = '129A'
    feature_2 = '130A'

    # get wals gdf of both features, merge on language names
    wals_gdf_1, FEAT1_TITLE = wals_geo_df(feature_1)
    wals_gdf_2, FEAT2_TITLE = wals_geo_df(feature_2)
    wals_gdf_combined = wals_gdf_1.merge(wals_gdf_2[['name', FEAT2_TITLE]], on='name', how='inner')
    #print(wals_gdf_combined.info())

    # save the gdf as a file
    wals_gdf_combined.to_file('wals_gdf_combined.gpkg', driver='GPKG')
