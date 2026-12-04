At the moment, this basically recreates the wals.info map for feature 129A
(which indicates whether certain languages use the same word or different words for
'hand' and 'arm'). It uses glottolog data (languages.csv, not my data) to get other information about the languages, such as the language family; I want to visually group the languages by language family, but it's taking a very long time to figure out how to do that.

The program to run is feature_family_map.py, which saves an html file of the map.
