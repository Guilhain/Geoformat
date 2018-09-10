# coding: utf8
import geoformat
import time

# point_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/GARES_PT_L93.shp'
# multipoint_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/GARES_MPT_L93.shp'
# line_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/COMMUNE_2016_LI_L93.shp'
# multi_line_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/COMMUNE_2016_MLI_L93.shp'
# polygon_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/COMMUNE_2016_MPO_L93.shp'
# multipolygon_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/COMMUNE_2016_MPO_L93.shp'


point_path = 'C:/temp/data/GARES_PT_L93.shp'
multipoint_path = 'C:/temp/data/GARES_MPT_L93.shp'
line_path = 'C:/temp/data/COMMUNE_2016_LI_L93.shp'
multi_line_path = 'C:/temp/data/COMMUNE_2016_MLI_L93.shp'
polygon_path = 'C:/temp/data/COMMUNE_2016_MPO_L93.shp'
multipolygon_path = 'C:/temp/data/COMMUNE_2016_MPO_L93.shp'

geom_path_list = [point_path, multipoint_path, line_path, multi_line_path, polygon_path, multipolygon_path]
now = time.time()
container = geoformat.ogr_layers_to_geodatasource(geom_path_list)
print time.time() - now