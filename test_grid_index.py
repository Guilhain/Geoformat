import geoformat

folder_path = 'data/FRANCE_IGN/'

geolayer = geoformat.ogr_layer_to_geolayer(folder_path, layer_id='COMMUNE_2016_L93')
print(geolayer['metadata']['geometry_ref'])
geolayer = geoformat.reproject_geolayer(geolayer, out_crs=3857)
print(geolayer['metadata']['geometry_ref'])

# making grid with min option
geolayer_grid_index = geoformat.create_grid_index(geolayer)
print(len(geolayer_grid_index['index']))
print(geolayer_grid_index['metadata'])
print(type(list(geolayer_grid_index['index'].keys())[0]))
print(list(geolayer_grid_index['index'].keys())[0], geolayer_grid_index['index'][list(geolayer_grid_index['index'].keys())[0]])

# try to recreate then compare grid with mesh_size define above
mesh_size = geolayer_grid_index['metadata']['mesh_size']
mesh_size = 10000
geolayer_grid_index_verify = geoformat.create_grid_index(geolayer, mesh_size=mesh_size)
print(len(geolayer_grid_index_verify['index']))
print(geolayer_grid_index_verify['metadata'])
print(type(list(geolayer_grid_index_verify['index'].keys())[0]))
print(list(geolayer_grid_index_verify['index'].keys())[0], geolayer_grid_index_verify['index'][list(geolayer_grid_index_verify['index'].keys())[0]])

# verify is hash is exactly the same
print(hash(str(geolayer_grid_index)), hash(str(geolayer_grid_index_verify)))

# transform grid to geolayer
grid_index_geolayer = geoformat.grid_index_to_geolayer(geolayer_grid_index, crs=geolayer['metadata']['geometry_ref']['crs'])
grid_index_geolayer['metadata']['name'] = geolayer['metadata']['name'] + '_' + grid_index_geolayer['metadata']['name']
print(grid_index_geolayer['metadata']['fields'])

grid_index_geolayer['metadata']['fields']['i_feat_list']['type'] = 4
grid_index_geolayer['metadata']['fields']['i_feat_list']['width'] = 254
grid_index_geolayer['metadata']['fields']['i_feat_lis'] = dict(grid_index_geolayer['metadata']['fields']['i_feat_list'])
del grid_index_geolayer['metadata']['fields']['i_feat_list']
print(grid_index_geolayer['metadata']['fields']['i_feat_lis'])
for i_feat in grid_index_geolayer['features']:
    grid_index_geolayer['features'][i_feat]['attributes']['i_feat_lis'] = str(grid_index_geolayer['features'][i_feat]['attributes']['i_feat_list'] )
    del grid_index_geolayer['features'][i_feat]['attributes']['i_feat_list']

grid_index_geolayer = geoformat.reproject_geolayer(grid_index_geolayer, 2154)
output_path = 'data/'
geoformat.geolayer_to_ogr_layer(grid_index_geolayer, folder_path, 'esri shapefile')

# create adjacency matrix
adjacency_matrix = geoformat.create_adjacency_matrix(geolayer)
print(adjacency_matrix['metadata'])
print(adjacency_matrix['matrix'])
