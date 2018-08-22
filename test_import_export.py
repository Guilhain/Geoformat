# coding=utf-8
import time
import geoformat

folder_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/'
commune_shp_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/COMMUNE_2016_L93.shp'
gare_shp_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/GARES_L93.shp'


now_import_geo_datasource = time.time()
geo_datasource = geoformat.ogr_layers_to_geodatasource([commune_shp_path, gare_shp_path])
print 'time to import', time.time() - now_import_geo_datasource

# now_export_geo_datasource = time.time()
# geoformat.geodatasource_to_ogr_format(geo_datasource, folder_path, 'ESRI SHAPEFILE')
# print 'time to export', time.time( ) - now_export_geo_datasource