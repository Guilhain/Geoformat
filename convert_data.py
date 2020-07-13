import geoformat


path = '/home/gaverlant/PycharmProjects/GAV/Geoformat/data/FRANCE_IGN/TRONCON_HYDROGRAPHIQUE.shp'
geolayer = geoformat.ogr_layer_to_geolayer(path, feature_serialize=True, feature_limit=100)

geolayer_2D = geoformat.geolayer_to_2d_geolayer(geolayer)

for line in geoformat.print_features_data_table(geolayer=geolayer_2D, display_geo_data=True):
    print(line)