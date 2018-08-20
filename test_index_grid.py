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
commune_layer = geo_datasource['layers']['COMMUNE_2016_L93']
grid_index = geoformat.create_grid_index(commune_layer, grid_size)
# add index to commune metadata
commune_layer['metadata']['constraints'] = {'index': {'geometry': grid_index}}
print 'time to create grid index', time.time() - now_grid_index

gare_layer = geo_datasource['layers']['GARES_L93']
# # loop on station layer
for i_feat in gare_layer:
    geom = gare_layer['features'][i_feat]
    geom_bbox = geoformat.coordinates_to_bbox(geom['coordinates'])

    i_feat_com_list = []
    for i_grid in geoformat.bbox_to_id_grid(geom_bbox, grid_size):
        if i_grid in commune_layer['metadata']['constraints']['index']['geometry']:
            i_feat_com_list.append(commune_layer['metadata']['constraints']['index']['geometry'][id_grid])
    print i_feat, i_feat_com_list