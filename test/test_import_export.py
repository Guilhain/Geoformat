# coding=utf-8
import time
import geoformat

folder_path = 'C:/temp/data/'
folder_write_path = 'C:/temp/data/'
# folder_path = 'FR_LTE_800_112_NBS_100m.shpY:/1_Users/GA/dev/GEOFORMAT/versionning/data/'
# folder_write_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/write/'
commune_poly_shp_path = folder_path+'COMMUNE_2016_MPO_L93.shp'
commune_line_shp_path = folder_path+'COMMUNE_2016_LI_L93.shp'
commune_multiline_shp_path = folder_path+'COMMUNE_2016_MLI_L93.shp'
gare_multipoint_shp_path = folder_path+'GARES_MPT_L93.shp'
gare_point_shp_path = folder_path+'GARES_PT_L93.shp'


now_import_geo_datasource = time.time()
geo_datasource = geoformat.ogr_layers_to_geodatasource([gare_point_shp_path, gare_multipoint_shp_path, commune_line_shp_path, commune_multiline_shp_path, commune_poly_shp_path])
print 'time to import', time.time() - now_import_geo_datasource

now_export_geo_datasource = time.time()
geoformat.geodatasource_to_ogr_format(geo_datasource, folder_write_path, 'ESRI SHAPEFILE')
print 'time to export', time.time() - now_export_geo_datasource