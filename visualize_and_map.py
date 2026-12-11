# Name: Rebecca Turville
#
# Data Sources:  wals.info, glottolog.org
#
# Data processing project part 2
# Uses the wals geopandas file, combines it with some glottolog data, and makes plots and an interactive map.

import pandas as pd
import geopandas as gpd
import folium
import matplotlib.colors as colors
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

def read_glottolog_languages():
    '''
    Returns a df from all the languages from the languages.csv glottolog file,
    keeping only the desired columns.
    '''
    desired_columns = ['Macroarea', 'Family', 'ISO_codes']
    lang_df = pd.read_csv('languages.csv', usecols=desired_columns)

    # rename the columns (found this way on stackoverflow)
    lang_df.columns = [c.lower().replace(' ', '_') for c in lang_df.columns]

    return lang_df

def save_heatmap(df):
    '''
    Takes a combined-wals-df, then creates and saves a heatmap for the two wals features.
    Plot title is currently specified for features 129A x 130A, but I had hoped to make it more generalizeable.
    '''
    # use a heatmap to plot how the two features' values overlap
    feature_combinations = pd.crosstab(df[FEAT1_TITLE], df[FEAT2_TITLE])
    sns.heatmap(feature_combinations, annot=True, fmt='.0f', cmap='BuPu')

    # keep in mind the order of feature titles has to be reverse of what it was in crosstab!
    xlabel = 'Word for ' + FEAT2_TITLE
    ylabel = 'Word for ' + FEAT1_TITLE
    plt.xlabel(xlabel, labelpad=8, size=13)
    plt.ylabel(ylabel, labelpad=8, size=13)
    plt.title('Vocabulary distribution', size = 16)

    plt.tight_layout()
    plt.savefig('vocab_distribution.png', dpi=600, pad_inches=0.2)

def save_macroareas_barplot(df):
    '''
    Takes a df containing values for feature 1, feature 2, and macroarea per language;
    creates a bar plot to show per macroarea what the proportions of feature 1 outcomes and feature 2 outcomes are.
    Currently specified for features 129A x 130A.
    '''
    figure_name = 'macroareas_barplot.png'
    legend_title = 'Vocabulary'
    group_column_name = 'macroarea'
    xlabel = 'Macroarea' # the same as group-column-name, but how it's supposed to look on the graph!

    feat1_colors = ['#0474BA', '#F17720']
    feat2_colors = ['#00A7E1', '#FFA630']

    # make crosstabs to get counts
    macroarea_crosstb_feat1 = pd.crosstab(df[group_column_name], df[FEAT1_TITLE])
    macroarea_crosstb_feat2 = pd.crosstab(df[group_column_name], df[FEAT2_TITLE])

    # turn them into dataframes, then rename columns for uniqueness
    crosstb_df_1 = pd.DataFrame(macroarea_crosstb_feat1)
    crosstb_df_2 = pd.DataFrame(macroarea_crosstb_feat2)
    crosstb_df_1 = crosstb_df_1.rename(columns=lambda col: FEAT1_TITLE + ' ' + col)
    crosstb_df_2 = crosstb_df_2.rename(columns=lambda col: FEAT2_TITLE + ' ' + col)

    # plot each bar chart as a subplot, shifted so bars are visible side by side
    fig, ax = plt.subplots()

    crosstb_df_1.plot(kind='bar', stacked=True, width=0.3, ax=ax, position=0, hatchcolor='white', hatch='/', color=feat1_colors)
    crosstb_df_2.plot(kind='bar', stacked=True, width=0.3, ax=ax, position=1, color=feat2_colors)
    ax.set_xlim(right=len(crosstb_df_1)-0.5)
    plt.xticks(rotation=45)
    plt.legend(title=legend_title)
    plt.xlabel(xlabel, size=12)
    plt.ylabel('Number of languages', size=12)

    plt.tight_layout()
    plt.savefig(figure_name, dpi=600, pad_inches=0.2)

def save_interactive_feature_map(gdf):
    '''
    Takes the main gdf and creates an interactive map showing the values of the two WALS features.
    Uses my personal Carto API key to get the raster tiles, which form the background of the map.
    Currently only works for binary language features (only two values per feature).
    If there were more, colors would have to be approached differently.
    The map is saved as html.
    '''
    # my API key is included at the end of the carto link
    carto_tiles = 'https://basemaps.cartocdn.com/rastertiles/dark_all/{z}/{x}/{y}.png?key=cb1_5ju8_1_30754e125a1f3dd3a73085c5'
    attribution = '© CARTO, © OpenStreetMap contributors'
    map_file_name = 'feature_family_map.html'

    # create a new column to distinguish between the features
    new_gdf = gdf
    new_gdf['feature_values'] = FEAT1_TITLE + ' ' + new_gdf[FEAT1_TITLE] +', ' + FEAT2_TITLE + ' ' + new_gdf[FEAT2_TITLE]

    # dissolve the point geometries of lang families into groups of points
    families_gdf = gdf.dissolve(by='family', as_index=False).drop(columns=['name', 'iso_codes'])

    feat1_colors = ['#0474BA', '#F17720']
    feat2_colors = ['#00A7E1', '#FFA630']

    five_contrasting_colors = ['#48BAF9', '#D82E61', '#7B43A2', '#F9C843', '#0A314A']

    # creates the interactive map starting with lang. family group
    m = families_gdf.explore(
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
             'color' : '#b5b5b5',
             'fillColor' : '#b5b5b5',
             'weight' : 4
         },
         name='Language families'
     )

    # really wanted to have the indiviual feature layers as well,
    # but the map was just too ugly with the legends overlapping :(
    '''
    # add feature 1 as a layer
    gdf.explore(
        m=m,
        column=FEAT1_TITLE,
        categorical=True,
        tiles=None,
        tooltip='name',
        tooltip_kwds={'aliases' : ['Language']},
        marker_kwds={'radius' : 4},
        #style_kwds={'fillOpacity' : 1.0},
        legend_kwds={
            'loc' : 'upper left',
            'bbox_to_anchor' : (1, 1)
        },
        cmap=colors.ListedColormap(feat1_colors),
        name=FEAT1_TITLE,
        show=False
    )

    # add feature 2 as a layer
    gdf.explore(
        m=m,
        column=FEAT2_TITLE,
        categorical=True,
        tiles=None,
        tooltip=['name', FEAT1_TITLE, FEAT2_TITLE],
        tooltip_kwds={'aliases' : ['Language', FEAT1_TITLE, FEAT2_TITLE]},
        marker_kwds={'radius' : 4},
        #style_kwds={'fillOpacity' : 1.0},
        cmap=colors.ListedColormap(feat2_colors),
        legend_kwds={
            'loc' : 'upper left',
            'bbox_to_anchor' : (0, 0)
        },
        name=FEAT2_TITLE,
        show=False
    )
    '''

    # add combined as a layer
    new_gdf.explore(
        m=m,
        column='feature_values',
        categorical=True,
        tiles=None,
        tooltip=['name', FEAT1_TITLE, FEAT2_TITLE],
        tooltip_kwds={'aliases' : ['Language', FEAT1_TITLE, FEAT2_TITLE]},
        marker_kwds={'radius' : 4},
        legend_kwds={'caption' : 'Vocabulary'},
        style_kwds={'fillOpacity' : 1.0},
        cmap=colors.ListedColormap(five_contrasting_colors[:5]),
        name='Vocabulary'
    )

    # raster tiles from Carto db are added separately, so the basemap name can be customized in the layercontrol
    folium.TileLayer(
        tiles = carto_tiles,
        attr = attribution,
        name = 'Basemap',
        overlay = False
    ).add_to(m)

    folium.LayerControl().add_to(m)

    m.save(map_file_name)

if __name__ == "__main__":

    feature_1 = '129A'
    feature_2 = '130A'

    FEAT1_TITLE = 'Hand and Arm'
    FEAT2_TITLE = 'Finger and Hand'

    wals_gdf_combined = gpd.read_file('wals_gdf_combined.gpkg')
    save_heatmap(wals_gdf_combined)

    # combine wals feature data with data from glottolog
    glotto_df = read_glottolog_languages()
    main_gdf = wals_gdf_combined.merge(glotto_df, on='iso_codes', how='inner').dropna()

    # clean the new main df
    main_gdf.replace({'family': {'other': np.nan, 'Other' : np.nan}})
    main_gdf['family'] = main_gdf['family'].fillna(main_gdf['name'])
    main_gdf = main_gdf[main_gdf['iso_codes'] != '']
    main_gdf = main_gdf.drop_duplicates(subset='iso_codes', keep='first')

    save_macroareas_barplot(main_gdf)

    #print(type(main_gdf))
    save_interactive_feature_map(main_gdf)
