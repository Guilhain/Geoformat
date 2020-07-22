import geoformat

# empty linestring
linestring_empty = {
    "type": "LineString",
    "coordinates": [
    ],
}

# empty multilinestring
multilinestring_empty = {
    "type": "MultiLineString",
    "coordinates": [],
}

# empty geometry collection
geometrycollection_empty = {
    "type": "GeometryCollection",
    "geometries": [],
}

# basique multilinestring
multi_linestring_a = {
    "type": "MultiLineString",
    "coordinates": [
        [[2, 8], [4, 6]],
        [[4, 2], [7, 6]],
        [[4, 2], [4, 6]],
        [[2, 8], [1, 4]],
        [[6, 0], [4, 2]],
        [[10, 3], [7, 6]],
        [[5, 10], [7, 8]],
        [[7, 8], [9, 10]],
    ],
}
# ring with 4 parts
multi_linestring_b = {
    "type": "MultiLineString",
    "coordinates": [
        [[2, 3], [5, 2], [8, 4]],
        [[5, 9], [3, 6]],
        [[3, 6], [2, 3]],
        [[8, 4], [9, 7], [5, 9]],
    ],
}

# ring with 2 parts
multi_linestring_c = {
    "type": "MultiLineString",
    "coordinates": [
        [[3, 6], [2, 3], [5, 2], [8, 4]],
        [[8, 4], [9, 7], [5, 9], [3, 6]],
    ],
}
# ring with 2 parts but cancelled by a third part
multi_linestring_d = {
    "type": "MultiLineString",
    "coordinates": [
        [[3, 6], [2, 3], [5, 2], [8, 4]],
        [[8, 4], [9, 7], [5, 9], [3, 6]],
        [[5, 2], [0, 0]],
    ],
}

# ring with 2 parts but cancelled by a third part
multi_linestring_e = {
    "type": "MultiLineString",
    "coordinates": [
        [[3, 6], [2, 3], [5, 2], [8, 4]],
        [[8, 4], [9, 7], [5, 9], [3, 6]],
        [[5, 2], [0, 0]],
        [[3, 6], [2, 3], [5, 2], [8, 4]],  # doublonned part
        [[8, 4], [9, 7], [5, 9], [3, 6]],  # doublonned part
        [[5, 2], [0, 0]],  # doubloned part
    ],
}

# basic linestring with duplicate coordinates in it
linestring_a = {
    "type": "LineString",
    "bbox": (438477.2, 6789075.9, 438589.8, 6789320.8),
    "coordinates": [
        [438589.8, 6789320.8],
        [438565.2, 6789230.3],
        [438550.0, 6789190.5],
        [438519.7, 6789145.7],
        [438479.5, 6789106.1],
        [438477.2, 6789075.9],
        [438477.2, 6789075.9],
    ],
}

# basic multilinestring with dupclicate coordinates but no linestring to merge
multi_linestring_f = {
    "type": "MultiLineString",
    "coordinates": [
        [
            [650942.200000008, 6857645.800000944],
            [645325.1000000088, 6859675.200000941],
            [645325.1000000088, 6859675.200000941],
            [643644.0000000091, 6863500.900000929],
        ],
        [
            [670055.5000000049, 6856451.100000947],
            [671600.3000000048, 6851282.800000963],
            [671600.3000000048, 6851282.800000963],
        ],
        [
            [799606.7999999593, 6263118.800002612],
            [799606.7999999593, 6263118.800002612],
            [825917.6999999485, 6262029.800002615],
        ],
        [
            [869889.3999999303, 6258065.200002626],
            [869889.3999999303, 6258065.200002626],
            [866898.8999999315, 6258271.7000026265],
            [866898.8999999315, 6258271.7000026265],
            [866898.8999999315, 6258271.7000026265],
            [866104.2999999323, 6264876.400002609],
            [862373.7999999337, 6265459.30000261],
            [862373.7999999337, 6265459.30000261],
            [862373.7999999337, 6265459.30000261],
            [862373.7999999337, 6265459.30000261],
        ],
    ],
}

merged_multi_linestring = geoformat.line_merge(linestring_empty)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(multilinestring_empty)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(geometrycollection_empty)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(multi_linestring_a)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(multi_linestring_b)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(multi_linestring_c)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(multi_linestring_d)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(multi_linestring_e)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(multi_linestring_f)
print(merged_multi_linestring)
merged_multi_linestring = geoformat.line_merge(linestring_a)
print(merged_multi_linestring)
# #
# # # print('input:', multi_linestring_e)
# # # print('ouput:', merged_multi_linestring)# ring with 2 parts
# #
# #
# # # now we loop on true geometries and test it
# # path = '/home/guilhain/PycharmProjects/tc_data_processes/src/tools/algo_collision/data/tc_lines.geometry'
# # path = '/home/guilhain/PycharmProjects/MAP_1635_2049/data/input/tc_lines_14.geometry'
# # # path = '/home/guilhain/PycharmProjects/Geoformat/data/FRANCE_IGN/TRONCON_VOIE_FERREE.shp'
# # path = 'data/FRANCE_IGN/TRONCON_ROUTE_UTF8.shp'
# # #path = 'data/FRANCE_IGN/TRONCON_VOIE_FERREE_clean.shp'
# # path = "data/FRANCE_IGN/TRONCON_ROUTE_clean.shp"
# # #path = "data/NATURAL_EARTH_DATA/ne_110m_coastline/ne_110m_coastline.shp"
# path = "data/FRANCE_IGN/TRONCON_HYDROGRAPHIQUE_clean.shp"
#
# id_field_name = 'ID'
# id_filed_name_postgis = id_field_name.lower()
# input_layer_name = 'test'
#
# geolayer = geoformat.ogr_layer_to_geolayer(path, field_name_filter=['ID'], feature_serialize=True) # , feature_limit=2000000)
# print(len(geolayer['features']))
#
# for line in geoformat.print_metadata_field_table(geolayer):
#     print(line)
#
# geolayer['metadata']['name'] = input_layer_name
#
# # compare database
# host = 'db-prod-tc-001.mappy.priv'
# database = 'tcdev'
# user = 'tc'
# pwd = 'tc1234'
# port = 5432
# schema_map = 'map'
# schema_guilhain = 'guilhain'
# pg_adress_guilhain = "PG: host={} dbname={} user={} password={} port={} schemas={}".format(host,
#                                                                                            database,
#                                                                                            user,
#                                                                                            pwd,
#                                                                                            port,
#                                                                                            schema_guilhain)
# #
# # ogr_options = ['OVERWRITE=YES', 'GEOMETRY_NAME=geom']
# # print('nb entitees', len(geolayer['features']))
# # print(pg_adress_guilhain)
# # print('geolayer name', geolayer['metadata']['name'])
# # print('geom metadata', geolayer['metadata']['geometry_ref'])
# #
# # # feature = geolayer['features'][18985]
# # # feature_geometry = feature['geometry']
# # # print(feature_geometry)
# # # geoformat.line_merge(feature_geometry)
# #
# # geoformat.geolayer_to_ogr_layer(geolayer, pg_adress_guilhain, 'postgresql', ogr_options=ogr_options)
# # print('copy in db ok')
# # sql_request = """
# # DROP TABLE IF EXISTS test_merge_postgis;
# # CREATE TABLE test_merge_postgis AS
# # SELECT
# #     {id_field_name},
# #     st_linemerge(geom)
# # FROM
# #     {input_layer_name}
# # ;""".format(id_field_name=id_field_name, input_layer_name=input_layer_name)
# # print(sql_request)
# # now = time.time()
# # geoformat.sql(pg_adress_guilhain, sql_request)
# # print('postgis line merge', time.time() - now)
# # # create postgis line_merge
# # geolayer_postgis = geoformat.ogr_layer_to_geolayer(pg_adress_guilhain, layer_id='test_merge_postgis', feature_serialize=True)
# #
# # geolayer_geoformat = {'features': {},
# #                       'metadata': copy.deepcopy(geolayer['metadata'])}
# #
# # now = time.time()
# # time_line_merge = 0.
# # for i_feat in geolayer['features']:
# #     feature = geolayer['features'][i_feat]
# #     if 'feature_serialize' in geolayer['metadata']:
# #         feature = eval(feature)
# #     feature_geometry = feature['geometry']
# #     now_line_merge = time.time()
# #     merged_geometry = geoformat.line_merge(feature_geometry)
# #     time_line_merge += time.time() - now_line_merge
# #
# #     new_feature = copy.deepcopy(feature)
# #     new_feature['geometry'] = merged_geometry
# #     if 'feature_serialize' in geolayer['metadata']:
# #         new_feature = str(new_feature)
# #     geolayer_geoformat['features'][i_feat] = new_feature
# # print('geoformat linemerge', time.time() - now)
# # print('time line merge', time_line_merge)
# #
# # print(hash(str(geolayer_geoformat)))
# # print(hash(str(geolayer_postgis)))
# #
# # print(len(geolayer_geoformat['features']), len(geolayer_postgis['features']))
# #
# # postgis_pk = geoformat.create_pk(geolayer_postgis, id_filed_name_postgis)
# #
# # def return_centroid_set(geometry, geom_precision):
# #
# #     centroid_set = set()
# #     if 'MULTI' in geoformat_geometry['type'].upper():
# #         coordinates = geometry['coordinates']
# #     else:
# #         coordinates = [geometry['coordinates']]
# #
# #     for coord in coordinates:
# #         centroid = geoformat.coordinates_to_centroid(coord, precision=geom_precision)
# #         centroid_set.update({centroid})
# #
# #     return centroid_set
# #
# #
# # for i_feat in geolayer_geoformat['features']:
# #
# #     geoformat_feature = geolayer_geoformat['features'][i_feat]
# #     if 'feature_serialize' in geolayer_geoformat['metadata']:
# #         if geolayer_geoformat['metadata']['feature_serialize']:
# #             geoformat_feature = eval(geoformat_feature)
# #
# #     geoformat_feature_id = geoformat_feature['attributes'][id_field_name]
# #     postgis_i_feat = postgis_pk[geoformat_feature_id]
# #     postgis_feature = geolayer_postgis['features'][postgis_i_feat]
# #     if 'feature_serialize' in geolayer_postgis['metadata']:
# #         if geolayer_postgis['metadata']['feature_serialize']:
# #             postgis_feature = eval(postgis_feature)
# #
# #     geoformat_geometry = geoformat_feature['geometry']
# #     postgis_geometry = postgis_feature['geometry']
# #
# #     geoformat_centroid_set = return_centroid_set(geoformat_geometry, geom_precision=2)
# #     postgis_centroid_set = return_centroid_set(postgis_geometry, geom_precision=2)
# #
# #     # if len(geoformat_geometry['coordinates']) != len(postgis_geometry['coordinates']):
# #     #     print(geoformat_feature['attributes'][id_field_name], postgis_feature['attributes'][id_field_name])
# #     #     print('len geoformat :', len(geoformat_geometry['coordinates']), 'len postgis :', len(postgis_geometry['coordinates']))
# #     #     print('geoformat : ', geoformat_geometry)
# #     #     print('postgis: ', postgis_geometry)
# #
# #     if geoformat_centroid_set != postgis_centroid_set:
# #         print('diff centroid !')
# #         print('geoformat i_feat: ', i_feat)
# #         print('postgis i_feat', postgis_i_feat)
# #         print(geoformat_centroid_set)
# #         print(postgis_centroid_set)
# #         original_feature = geolayer['features'][i_feat]
# #         if 'feature_serialize' in geolayer['metadata']:
# #             if geolayer['metadata']['feature_serialize']:
# #                 original_feature = eval(original_feature)
# #         print('original: ', original_feature['geometry'])
# #         print('geoformat: ', geoformat_geometry)
# #         print('postgis: ', postgis_geometry)
# #     # else:
# #     #     print(len(geoformat_geometry['coordinates']), len(geoformat_centroid_set))
# #     #     print(len(postgis_geometry['coordinates']), len(postgis_centroid_set))
# #     #     print(geoformat_centroid_set)
# #     #     print(postgis_centroid_set)
# #
# #     if 'MULTI' in geoformat_geometry['type'].upper():
# #         len_geom = len(geoformat_geometry['coordinates'])
# #     else:
# #         len_geom = 1
# #
# #     if len_geom != len(geoformat_centroid_set):
# #         print(len_geom)
# #         print(len(geoformat_centroid_set))
# #         print(geoformat_geometry)
# #         break
# #
# #
