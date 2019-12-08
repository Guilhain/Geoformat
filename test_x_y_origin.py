import geoformat

folder_path = '/home/guilhain/PycharmProjects/MAP_1635_2049/doc/'
geolayer = geoformat.ogr_layer_to_geolayer(folder_path, layer_id='tc_lines')
geolayer_grid_index = geoformat.create_grid_index(geolayer, mesh_size=10)
grid_geolayer = geoformat.grid_index_to_geolayer(geolayer_grid_index)

geoformat.geolayer_to_ogr_layer(grid_geolayer, folder_path, 'geojson')