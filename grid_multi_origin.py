import geoformat

output_folder = 'data/geojson/'
path = 'data/geojson/Feature_MultiPolygon_2.geojson'

geolayer = geoformat.ogr_layer_to_geolayer(path)

feature = geolayer['features'][0]

d = {}
for i_geom, geom in enumerate(geoformat.multi_to_single_geom(feature['geometry'], bbox=False)):
    d[i_geom] = {'geometry': geom}

geolayer = {'metadata': geolayer['metadata'], 'features': d}
del geolayer['metadata']['fields']
del geolayer['metadata']['geometry_ref']['extent']
del geolayer['metadata']['geometry_ref']['crs']
geolayer['metadata']['geometry_ref']['type'] = 'Polygon'

print(geolayer)

grid_idx = geoformat.create_grid_index(geolayer, x_grid_origin=8, y_grid_origin=10)
print(grid_idx['metadata'])
grid_geolayer = geoformat.grid_index_to_geolayer(grid_idx)

geoformat.geolayer_to_ogr_layer(grid_geolayer, output_folder, 'geojson')