# coding=utf-8
import GEOFORMAT.versionning.geoformat
import time
from osgeo import ogr
import json

commune_shp_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/COMMUNE_2016_L93.shp'
gare_shp_path = 'Y:/1_Users/GA/dev/GEOFORMAT/versionning/data/GARES_L93.shp'

now_import_geo_datasource = time.time()
geo_datasource = GEOFORMAT.versionning.geoformat.ogr_layers_to_geodatasource([commune_shp_path, gare_shp_path])
print 'time to import', time.time() - now_import_geo_datasource

# #list of layers name
# # create commune index
# grid_size = 5000
# now_grid_index = time.time()
# commune_layer = geo_datasource['layers']['COMMUNE_2016_L93']
# grid_index = geoformat.create_grid_index(commune_layer, grid_size)
# print 'nb stitch', len(grid_index)
# # add index to commune metadata
# commune_layer['metadata']['constraints'] = {'index': {'geometry': grid_index}}
# print 'time to create grid index', time.time() - now_grid_index
#
# gare_layer = geo_datasource['layers']['GARES_L93']
# print gare_layer.keys()

###########################
#
#   GRID INDEX LOOP
#
##########################

# now_grid_index_intersects = time.time()
# count_feature = 0
# count_intersects = 0
# # # loop on station layer
# for i_feat_gare in gare_layer['features']:
#     gare_geom = gare_layer['features'][i_feat_gare]['geometry']
#     geom_bbox = geoformat.coordinates_to_bbox(gare_geom['coordinates'])
#     # find i_feat_gare commmune in same grid index that gare layer
#     i_feat_com_list = []
#     for id_grid in geoformat.bbox_to_id_grid(geom_bbox, grid_size):
#         if id_grid in commune_layer['metadata']['constraints']['index']['geometry']:
#             i_feat_com_list += commune_layer['metadata']['constraints']['index']['geometry'][id_grid]
#
#     count_feature += len(i_feat_com_list)
#
#     # create grid ogr geom
#     ogr_gare_geom = ogr.CreateGeometryFromJson(json.dumps(gare_geom))
#     # test intersection
#     for i_feat_com in i_feat_com_list:
#         commune_geom = commune_layer['features'][i_feat_com]['geometry']
#         ogr_commune_geom = ogr.CreateGeometryFromJson(json.dumps(commune_geom))
#         if ogr_gare_geom.Intersects(ogr_commune_geom):
#             # print 'Yata', i_feat_gare, i_feat_com
#             count_intersects+= 1
#
#
# print 'nb test commune', count_feature
# print 'nb intersects', count_intersects
# print 'time grid index', time.time() - now_grid_index_intersects

# ###########################
# #
# #   DOUBLE LOOP
# #
# ##########################
#
# now_double_loop_intersects = time.time()
# count_feature = 0
# count_intersects = 0
# for i_feat_gare in gare_layer['features']:
#     for i_feat_com in commune_layer['features']:
#         gare_geom = gare_layer['features'][i_feat_gare]['geometry']
#         ogr_gare_geom = ogr.CreateGeometryFromJson(json.dumps(gare_geom))
#
#         commune_geom = commune_layer['features'][i_feat_com]['geometry']
#         ogr_commune_geom = ogr.CreateGeometryFromJson(json.dumps(commune_geom))
#
#         count_feature += 1
#
#         if ogr_gare_geom.Intersects(ogr_commune_geom):
#             print 'Yata', i_feat_gare, i_feat_com
#             count_intersects += 1
#
# print 'nb test commune', count_feature
# print 'nb intersects', count_intersects
# print 'time double loop index', time.time() - now_double_loop_intersects