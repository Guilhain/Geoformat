import geoformat

dpt_bd_topo_path = 'data/FRANCE_IGN/DEPARTEMENT_2016_L93.shp'
geolayer_dpt_bd_topo = geoformat.ogr_layer_to_geolayer(dpt_bd_topo_path)

for line in geoformat.print_features_data_table(geolayer_dpt_bd_topo):
    print(line)

dico_dpt = {}
for i_feat, feature in  geolayer_dpt_bd_topo.items():
        dico_dpt[i_feat] = (feature['attributes']['CODE_DEPT'], feature['attributes']['NOM_DEPT'])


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

new_geolayer = {'metadata': {}, 'features': {}}
for i_feat, feature in geolayer['features'].items():
    for i_geom, geometry in enumerate(feature['geometry']['geometries']):
        print(i_geom, geometry)
