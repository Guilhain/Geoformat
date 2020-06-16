import geoformat
import time
import tqdm


def add_id(geolayer, id_field_metadata):
    geolayer['metadata']['fields']['id'] = id_field_metadata
    for i_feat, feature in geolayer['features'].items():
        if 'feature_serialize' in geolayer['metadata']:
            if geolayer["metadata"]['feature_serialize'] is True:
                feature = eval(feature)

        feature['attributes']['id'] = i_feat

        if 'feature_serialize' in geolayer['metadata']:
            if geolayer["metadata"]['feature_serialize'] is True:
                feature = str(feature)

        geolayer['features'][i_feat] = feature

    return geolayer


host = 'data-prod-map-001.mappy.priv'
db_name = "world"
user = 'redpig'
password = 'Flostib4'
port = 5432
schema = 'map'
table_name = 'land_cover_3'
# connection parameters
pg = "PG: host={host} dbname={db_name} user={user} password={password} port={port}"
db_path = pg.format(host=host, db_name=db_name, user=user, password=password, port=port)
print(db_path)

# table to scan by type
ocean_table_name_list = [
    "ocean_3",
     "ocean_5",
     "ocean_6",
     "ocean_7",
     "ocean_9",
     "ocean_11",
     "ocean_13",
     "ocean_15",
     "ocean_16"
]

land_cover_table_name_list = ['land_cover_3',
                              'land_cover_5',
                              'land_cover_6',
                              'land_cover_7',
                              'land_cover_8',
                              'land_cover_9']

land_use_table_name_list = ['land_use_7',
                            'land_use_8',
                            'land_use_10',
                            'land_use_11',
                            'land_use_12',
                            'land_use_13',
                            'land_use_14']

build_up_area_table_name_list = ['builtup_area_12', "builtup_area_16"]
building_major_table_name_list = ['building_major_15', 'building_major_16']
building_minor_table_name_list = ['building_minor_15', 'building_minor_16']

# all table to scan
table_name_list = ocean_table_name_list + land_cover_table_name_list + land_use_table_name_list + build_up_area_table_name_list + building_major_table_name_list


# stat geolayer
stat_geolayer = {"metadata": {"name": "stat", "feature_serialize": True}, "features": {}}
fields_metadata = {
    'id': {'type': 0, 'width': 0, 'precision': 0, 'index': 0},
    'table_name': {'type': 4, 'width': 50, 'precision': 0, 'index': 1},
    'table_i_feat': {'type': 0, 'width': 0, 'precision': 0, 'index': 2},
    'geometry_type': {'type': 4, 'width': 20, 'precision': 0, 'index': 3},
    'nb_coordinates': {'type': 0, 'width': 0, 'precision': 0, 'index': 4},
    'time_geometry_to_wkt': {'type': 2, 'width': 10, 'precision': 8, 'index': 5},
    'time_wkt_to_geometry': {'type': 2, 'width': 10, 'precision': 8, 'index': 6},
    'time_force_rhr': {'type': 2, 'width': 10, 'precision': 8, 'index': 7},
    'time_serialize': {'type': 2, 'width': 10, 'precision': 8, 'index': 8},
    'time_deserialize': {'type': 2, 'width': 10, 'precision': 8, 'index': 9},
}
stat_geolayer['metadata']['fields'] = fields_metadata

stat_i_feat = 0
for table_name in table_name_list:
    request_landuse_rhr = """
    SELECT
    st_forcerhr(geom) as geom
    FROM
    {schema}.{table_name}
    """.format(schema=schema, table_name=table_name)


    layer_name = "{schema}.{table_name}".format(schema=schema, table_name=table_name)
    print('table', layer_name)
    id_field_name = {'type': 0, "width": 0, "precision": 0, "index": 0}
    now = time.time()
    geolayer = geoformat.ogr_layer_to_geolayer(db_path,
                                               layer_id=layer_name,
                                               field_name_filter=[''],
                                               feature_serialize=True,
                                               bbox_extent=False
                                               )
    geolayer = add_id(geolayer, id_field_name)
    print('\textract table OK', time.time() - now, '(s)')
    now = time.time()
    geolayer_rhr = geoformat.sql_select_to_geolayer(db_path,
                                                    request_landuse_rhr,
                                                    feature_serialize=True,
                                                    bbox_extent=False
                                                    )
    geolayer_rhr = add_id(geolayer_rhr, id_field_name)
    print('\textract rhr table OK', time.time() - now, '(s)')
    geolayer_rhr_index = geoformat.create_pk(geolayer_rhr, 'id')

    time_rhr = 0
    time_geometry_to_wkt = 0
    time_wkt_to_geometry = 0
    time_deserialize = 0
    time_serialize = 0
    now_loop = time.time()
    for i_feat, feature in tqdm.tqdm(geolayer["features"].items()):
        # deserialize
        now_deserialize = time.time()
        if 'feature_serialize' in geolayer['metadata']:
            if geolayer["metadata"]['feature_serialize'] is True:
                feature = eval(feature)
        feature_deserialize_time = time.time() - now_deserialize

        feature_geometry_type = feature['geometry']['type']
        feature_nb_coordinates = len(list(geoformat.coordinates_to_point(feature["geometry"]["coordinates"])))
        # rhr
        geometry = feature['geometry']
        now_rhr = time.time()
        geometry_rhr = geoformat.force_rhr(geometry)
        feature_rhr_time = time.time() - now_rhr
        time_rhr += feature_rhr_time

        # geometry to wkt
        now_geometry_to_wkt = time.time()
        geometry_wkt = geoformat.geometry_to_wkt(geometry_rhr)
        feature_geometry_to_wkt_time = time.time() - now_geometry_to_wkt
        time_geometry_to_wkt += feature_geometry_to_wkt_time

        # wkt to geometry
        now_wkt_to_geometry = time.time()
        geometry_2 = geoformat.wkt_to_geometry(geometry_wkt, bbox=False)
        feature_wkt_to_geometry_time = time.time() - now_wkt_to_geometry
        time_wkt_to_geometry += feature_wkt_to_geometry_time

        if geometry != geometry_rhr:
            print('from', geometry)
            print('to  ', geometry_rhr)

        if geometry_2 != geometry_rhr:
            print("houston we have a problem")
            print('from', geometry_rhr)
            print('to  ', geometry_2)

        feature_id = feature["attributes"]['id']
        geolayer_rhr_i_feat = geolayer_rhr_index[feature_id]

        # serialize time
        now_serialize = time.time()
        feature_rhr = geolayer_rhr['features'][geolayer_rhr_i_feat]
        if 'feature_serialize' in geolayer_rhr['metadata']:
            if geolayer_rhr["metadata"]['feature_serialize'] is True:
                feature_rhr = eval(feature_rhr)
        feature_serialize_time = time.time() - now_serialize
        time_serialize += feature_serialize_time

        if geometry_rhr != feature_rhr['geometry']:
            print('ERROR', i_feat)
            print('computed geometry:', geometry_rhr)
            print('geometry excepted:', feature_rhr['geometry'])
            raise Exception('ERROR on force_rhr')

        stat_feature = {
            "attributes": {
                'id': stat_i_feat,
                'table_name': table_name,
                'table_i_feat': i_feat,
                'geometry_type': feature_geometry_type,
                'nb_coordinates': feature_nb_coordinates,
                'time_geometry_to_wkt': feature_geometry_to_wkt_time * 1000,  # milliseconds
                'time_wkt_to_geometry': feature_wkt_to_geometry_time * 1000,  # milliseconds
                'time_force_rhr': feature_rhr_time * 1000,  # milliseconds
                'time_serialize': feature_serialize_time * 1000,  # milliseconds
                'time_deserialize': feature_deserialize_time * 1000,  # milliseconds
            }
        }
        if "feature_serialize" in stat_geolayer["metadata"]:
            if stat_geolayer["metadata"]["feature_serialize"] is True:
                stat_feature = str(stat_feature)

        stat_geolayer['features'][stat_i_feat] = stat_feature
        stat_i_feat += 1

    print('loop on features (nb : {nb_feature}) time (ms)'.format(nb_feature=len(geolayer['features'])), (time.time() - now_loop) * 1000)
    print('force rhr time (s)', time_rhr * 1000)
    print('\ttime per feature (ms)', round(time_rhr / len(geolayer['features']), 12) * 1000)
    print('convert geometry_to_wkt (s)', time_geometry_to_wkt)
    print('\ttime per feature (ms)', round(time_geometry_to_wkt / len(geolayer['features']), 12) * 1000)
    print('convert wkt_to_geometry (s)', time_wkt_to_geometry)
    print('\ttime per feature (ms)', round(time_wkt_to_geometry / len(geolayer['features']), 12) * 1000)
    print()
    print('\t {layer_name} FINISH !'.format(layer_name=layer_name))
    print()

# for line in geoformat.print_features_data_table(stat_geolayer):
#     print(line)

geoformat.geolayer_to_ogr_layer(stat_geolayer, 'stat.csv',  'CSV')