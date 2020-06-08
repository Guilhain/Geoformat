import geoformat

path = 'data/FRANCE/FRANCE_DPT_GENERALIZE_LAMB93.geojson'
output_path = 'data/FRANCE/'
geolayer = geoformat.ogr_layer_to_geolayer(path)

for i_feat, feature in geolayer['features'].items():
    if "geometry" in feature:
        if feature['geometry']['type'] == 'GeometryCollection':
            for geometry in feature['geometry']['geometries']:
                coordinates = geoformat.format_coordinates(geometry['coordinates'], precision=0, delete_duplicated_coordinates=True)
                # rewrite coordinates in geometry
                geometry['coordinates'] = coordinates
# rename
geolayer['metadata']['name'] = 'FRANCE_DPT_GENERALIZE_LAMB93_ROUND'
geoformat.geolayer_to_ogr_layer(geolayer, output_path, 'geojson')
geoformat.geolayer_to_ogr_layer(geolayer, output_path, 'ESRI SHAPEFILE')