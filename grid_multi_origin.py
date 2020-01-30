import geoformat
import time
output_folder = 'data/geojson/'
path = 'data/geojson/Feature_MultiPolygon_2.geojson'

geolayer = geoformat.ogr_layer_to_geolayer(path)
now = time.time()
for i in range(1000000):
    grid_idx = geoformat.create_grid_index(geolayer,  mesh_size=1, x_grid_origin=8, y_grid_origin=10)
print(time.time() - now)
grid_geolayer = geoformat.grid_index_to_geolayer(grid_idx)

geoformat.geolayer_to_ogr_layer(grid_geolayer, output_folder, 'geojson')