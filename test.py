# testing ground for functions

import pandas as pd
import geopandas as gpd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns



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
#
'''

feature1_name = 'Hand and Arm'
feature1_col = 'hand_arm'
feat1_colors = ['#00A7E1', '#FFA630']

feature2_name = 'Finger and Hand'
feature2_col = 'fing_hand'
feat2_colors = ['#0474BA', '#F17720']


# test dataframe
# corresponds to the format of the one called 'gdf': has the info of both features, plus family, plus macroarea.
df = pd.DataFrame({
    'name' : ['Kisi', 'Zulu', 'Yupik', 'Halo', 'Halee', 'Halaa', 'Abba', 'Sting'],
    'fing_hand' : ['Diff', 'Diff', 'Ident', 'Ident', 'Ident', 'Diff', 'Diff', 'Diff'],
    'hand_arm' : ['Ident', 'Diff', 'Diff', 'Ident', 'Diff', 'Ident', 'Diff', 'Diff'],
    'family' : ['fam1', 'fam2', 'fam3', 'fam3', 'fam4', 'fam5', 'fam2', 'fam6'],
    'macroarea' : ['Area1', 'Africa', 'Noram', 'Africa', 'Africa', 'Area1', 'Africa', 'Noram']
})

# plotting a heatmap of the two features and how they combine!
feature_combinations = pd.crosstab(df[feature1_col], df[feature2_col])
sns.heatmap(feature_combinations, annot=True, cmap='BuPu')

plt.xlabel(feature1_name, size=14)
plt.ylabel(feature2_name, size=14)
#plt.tight_layout()
#plt.show()

# make crosstabs to get counts
macroarea_crosstb_feat1 = pd.crosstab(df['macroarea'], df[feature1_col])
macroarea_crosstb_feat2 = pd.crosstab(df['macroarea'], df[feature2_col])

# turn them into dataframes and rename columns for uniqueness
crosstb_df_1 = pd.DataFrame(macroarea_crosstb_feat1)
crosstb_df_2 = pd.DataFrame(macroarea_crosstb_feat2)
crosstb_df_1 = crosstb_df_1.rename(columns=lambda col: feature1_name + ' ' + col)
crosstb_df_2 = crosstb_df_2.rename(columns=lambda col: feature2_name + ' ' + col)

# subplots are needed or it will create the two charts separately
# source: stack overflow
fig, ax = plt.subplots()

crosstb_df_1.plot(kind='bar', stacked=True, width=0.3, ax=ax, position=0, color=feat1_colors)
crosstb_df_2.plot(kind='bar', stacked=True, width=0.3, ax=ax, position=1, hatch='/', hatchcolor='white', color=feat2_colors)
ax.set_xlim(right=len(crosstb_df_1)-0.5)
plt.xticks(rotation='horizontal')
plt.legend(title='Vocabulary')
plt.xlabel('Macroarea', size=13)
plt.ylabel('Number of languages', size=13)
#plt.show()





# chatbot-fueled attempt at making the bar plot I wanted, and for what?
# I spent forever trying to make sure I understood it all,
# and it didn't even give me anything useful
'''
# chatbot solution, i gave it a generic thing and filled in my own values
# and the result was garbage! why did I waste my time thinking it would work!
category_col = 'macroarea'
feature1_col = 'hand_arm'
feature2_col = 'fing_hand'

# so I guess this is rotating it so that instead of two columns,
#   the two features are values within one column, which I decided to call 'feature'
long = df.melt(
    id_vars=category_col,
    value_vars=[feature1_col, feature2_col],
    var_name='feature',
    value_name='result'
)

long['feature'] = long['feature'].map({
    feature1_col: feature1_name,
    feature2_col: feature2_name
})

# ah, so this is how you crosstab with groups within groups? still it looks odd to me in the melted df
counts = pd.crosstab(
    [long[category_col], long['feature']],
    long['result']
)
#print(counts)

# dropna necessary or no? should be done before this point, but chatbot put it in there bc it doesn't know?
# I don't get precisely what this is doing
macroareas = df[category_col].dropna().drop_duplicates()
bar_order = pd.MultiIndex.from_product(
    [macroareas, [feature1_name, feature2_name]],
    names=[category_col, 'result']
)
counts = counts.reindex(index=bar_order, columns=['Identical', 'Different'])

counts.index = [f'{macroarea}\n{feature}' for macroarea, feature in counts.index]

ax = counts.plot(kind="bar", stacked=True, figsize=(12, 6))
ax.set_xlabel("Macroarea")
ax.set_ylabel("Number of languages")
ax.legend(title="Vocabulary")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()
'''
