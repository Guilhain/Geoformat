import geoformat


path = '/home/gaverlant/PycharmProjects/GAV/Geoformat/data/FRANCE_IGN/TRONCON_HYDROGRAPHIQUE.shp'
geolayer = geoformat.ogr_layer_to_geolayer(path, field_name_filter=['ID'], feature_serialize=True, bbox_extent=False, feature_limit=None)

geolayer_2D = geoformat.geolayer_to_2d_geolayer(geolayer)

geoformat.geolayer_to_ogr_layer(geolayer_2D, 'data/FRANCE_IGN/TRONCON_HYDROGRAPHIQUE_CLEAN.shp', 'ESRI SHAPEFILE')
# print(geoformat.print_features_data_table(geolayer=geolayer_2D, display_geo_data=True))