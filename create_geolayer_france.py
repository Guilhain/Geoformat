import geoformat

path = 'data/FRANCE/FRANCE_DPT_GENERALIZE_LAMB93.json'

geolayer = geoformat.ogr_layer_to_geolayer(path)

for i_feat, feature in geolayer['features'].items():
    if "geometry" in feature:
        if feature['geometry']['type'] == 'GeometryCollection':
            for geometry in feature['geometry']['geometries']:
                coordinates = geoformat.format_coordinates(geometry['coordinates'], precision=0, delete_duplicated_coordinates=True)
                print(coordinates)