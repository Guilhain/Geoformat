import geoformat

path = 'data/FRANCE_IGN/REGION_2016_L93.shp'

geolayer = geoformat.ogr_layer_to_geolayer(path)
for line in geoformat.print_features_data_table(geolayer, display_geo_data=True, max_width_coordinates_printing=100):
    print(line)

for line in geoformat.print_metadata_field_table(geolayer):
    print(line)
