import geoformat



pg_adress_guilhain = "PG: host={} dbname={} user={} password={} port={} schemas={}".format(host,
                                                                                           database,
                                                                                           user,
                                                                                           pwd,
                                                                                           port,
                                                                                           schema_guilhain)


geolayer = geoformat.ogr_layer_to_geolayer(pg_adress_guilhain, layer_id='tc_lines_topo_geoformat')
geolayer_2 = geoformat.ogr_layer_to_geolayer(pg_adress_guilhain, layer_id='tc_lines_topo')

geolayer_2_pk = geoformat.create_pk(geolayer_2, 'id_line_topo')

for i_feat in geolayer['features']:
    feature = geolayer['features'][i_feat]
    feature_pk = feature['attributes']['id_line_topo']
    geolayer_2_i_feat = geolayer_2_pk[feature_pk]
    feature_2 = geolayer_2['features'][geolayer_2_i_feat]
    hash_geom_1 = hash(str(feature['geometry']))
    hash_geom_2 = hash(str(feature_2['geometry']))
    if hash_geom_1 != hash_geom_2:
        # print('merde')
        # print(feature['attributes'])
        # print(feature_2['attributes'])
        feature_2_nb_coord = geoformat.len_coordinates_in_geometry(feature_2['geometry'])
        feature_2_length = geoformat.geometry_length(feature_2['geometry'])
        feature_2_centroid = geoformat.coordinates_to_centroid(feature_2['geometry']['coordinates'])
        print(feature_2_nb_coord, feature_2_length, feature_2_centroid)
        if feature['attributes']['length'] != feature_2_length:
            print('ici', feature['attributes']['length'], feature_2_length)
            if feature['attributes']['nb_coordinates'] != feature_2_nb_coord:
                print('merde')
        print(feature['attributes'])
        print(feature_2['attributes'])
        if round(feature['attributes']['centroid_x'], 2) != round(feature_2['attributes']['centroid_x'], 2):
            print('diff 1')
        if round(feature['attributes']['centroid_y'], 2) != round(feature_2['attributes']['centroid_y'], 2):
            print('diff 2')

        print(feature['attributes']['centroid_x'])
        print(sum([coord[0] for coord in feature_2['geometry']['coordinates']]) / feature_2_nb_coord)

