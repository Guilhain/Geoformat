import geoformat
import time

commune_shp_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/COMMUNE_2016_L93.shp'
gare_shp_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/GARES_L93.shp'

now_import_geo_datasource = time.time()
geo_datasource = geoformat.ogr_layers_to_geodatasource([commune_shp_path, gare_shp_path])
print 'time to import', time.time() - now_import_geo_datasource

#list of layers name
print geo_datasource['layers'].keys()
# create commune index
grid_size = 10000
now_grid_index = time.time()
geoformat.create_grid_index(geo_datasource['layers']['COMMUNE_2016_L93'], grid_size)
print 'time to create grid index', time.time() - now_grid_index