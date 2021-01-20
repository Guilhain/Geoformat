from driver import geoformat_driver_geojson
import time
import geoformat
from geoformat_lib.driver.ogr.ogr_driver import ogr_layer_to_geolayer
import glob

from geoformat_lib.conf.decorator import measure_time

# path = 'data/geojson/traces-du-reseau-ferre-idf.geojson'
# path = '/home/guilhain/PycharmProjects/Geoformat/data/geojson/traces-du-reseau-ferre-idf.geojson'
# path_directory = 'data/geojson/'
# geolayer = geojson_file_to_geolayer(path)
#
# print(geolayer['metadata']['name'])
# print(geolayer['metadata'].keys())
# print(geolayer['metadata']['fields'].keys())
# print(geolayer['metadata']['geometry_ref'])
# print(len(geolayer['features']), 'features')


# file_path_list = [
# '/home/guilhain/PycharmProjects/Geoformat/data/geojson/MultiPoint.geojson',
# '/home/guilhain/PycharmProjects/Geoformat/data/geojson/MultiLineString.geojson',
# '/home/guilhain/PycharmProjects/Geoformat/data/geojson/Point.geojson',
# '/home/guilhain/PycharmProjects/Geoformat/data/geojson/MultiPolygon.geojson',
# '/home/guilhain/PycharmProjects/Geoformat/data/geojson/LineString.geojson',
# '/home/guilhain/PycharmProjects/Geoformat/data/geojson/Polygon.geojson'
# ]
file_path_list = glob.glob("data/geojson/*")
folder_path = "/home/gaverlant/PycharmProjects/GAV/Geoformat/data/geojson/"
file_path_list = ["data/geojson/traces-du-reseau-ferre-idf.geojson"]
# file_path_list = 'data/geojson/Feature_MultiLineString.geojson'

# for file_path in file_path_list:
#     print(file_path)
#     print(geojson_file_to_geolayer(file_path))

# @measure_time
def test_geojson_file_to_geolayer(
    path,
    field_name_filter=None,
    bbox_extent=True,
    bbox_filter=None,
    feature_serialize=False,
    feature_limit=None,
    feature_offset=None,
    clean_data=False,
):
    geolayer, now_loading, now_feature_list, now_features_to_geolayer, now_time_first_loop, now_fields_type_scan, now_clean_data, now_feature_validator, now_feature, now_now_geolayer_metadata = geoformat_driver_geojson.geojson_file_to_geolayer(
        path,
        field_name_filter=field_name_filter,
        bbox_extent=bbox_extent,
        bbox_filter=bbox_filter,
        feature_serialize=feature_serialize,
        feature_limit=feature_limit,
        feature_offset=feature_offset,
        clean_data=clean_data,
    )


    return (
        geolayer,
        now_loading,
        now_feature_list,
        now_features_to_geolayer,
        now_time_first_loop,
        now_fields_type_scan,
        now_clean_data,
        now_feature_validator,
        now_feature,
        now_now_geolayer_metadata
    )

# @measure_time
def test_geojson_file_with_ogr(
    path,
    field_name_filter=None,
    bbox_extent=True,
    bbox_filter=None,
    feature_serialize=False,
    feature_limit=None,
    feature_offset=None,
    clean_data=False,
):

    geolayer = ogr_layer_to_geolayer(
        path,
        field_name_filter=field_name_filter,
        bbox_extent=bbox_extent,
        bbox_filter=bbox_filter,
        serialize=feature_serialize,
        feature_limit=feature_limit,
        feature_offset=feature_offset,
    )

    return geolayer

# @measure_time
def test_geojson_file_to_geocontainer(
    path,
    field_name_filter=None,
    bbox_extent=True,
    bbox_filter=None,
    feature_serialize=False,
    feature_limit=None,
    feature_offset=None,
    clean_data=False,
):

    geocontainer = geoformat.geojson_file_to_geocontainer(
        path,
        field_name_filter=field_name_filter,
        bbox_extent=bbox_extent,
        bbox_filter=bbox_filter,
        feature_serialize=feature_serialize,
        feature_limit=feature_limit,
        feature_offset=feature_offset,
        clean_data=clean_data,
    )
    return geocontainer

# @measure_time
def test_geojson_file_to_geocontainer_with_ogr(
    path,
    field_name_filter=None,
    bbox_extent=True,
    bbox_filter=None,
    feature_serialize=False,
    feature_limit=None,
    feature_offset=None,
):
    geocontainer = geoformat.ogr_layers_to_geocontainer(
        path,
        field_name_filter=field_name_filter,
        bbox_extent=bbox_extent,
        bbox_filter=bbox_filter,
        feature_serialize=feature_serialize,
        feature_limit=feature_limit,
        feature_offset=feature_offset,
    )
    return geocontainer



if __name__ == '__main__':

    field_name_filter = ["extcode", "res_com", "mode"]
    bbox_extent = False
    bbox_filter = [2.3574, 48.8608, 2.373, 48.868]
    feature_serialize = False
    feature_limit = None
    feature_offset = None
    clean_data = True

    now = time.time()
    now_now_loading = 0
    now_now_feature_list = 0
    now_now_features_to_geolayer = 0
    now_now_time_first_loop = 0
    now_now_fields_type_scan = 0
    now_now_clean_data = 0
    now_now_feature_validator = 0
    now_now_feature = 0
    now_now_geolayer_metadata = 0

    number = 1

    for i in range(number):
        for path in file_path_list:
            geolayer, now_loading, now_feature_list, now_features_to_geolayer, now_time_first_loop, now_fields_type_scan, now_clean_data, now_feature_validator, now_feature, now_geolayer_metadata = test_geojson_file_to_geolayer(
                path,
                field_name_filter=field_name_filter,
                bbox_extent=bbox_extent,
                bbox_filter=bbox_filter,
                feature_serialize=feature_serialize,
                feature_limit=feature_limit,
                feature_offset=feature_offset,
                clean_data=clean_data,
            )

            now_now_loading += now_loading
            now_now_feature_list += now_feature_list
            now_now_features_to_geolayer += now_features_to_geolayer
            now_time_first_loop += now_time_first_loop
            now_now_fields_type_scan += now_fields_type_scan
            now_now_clean_data += now_clean_data
            now_now_feature_validator += now_feature_validator
            now_now_feature += now_feature
            now_now_geolayer_metadata += now_geolayer_metadata

    print("geojson_file_to_geolayer", time.time() - now)
    print("\t loading", now_now_loading)
    print("\t feature_list", now_now_feature_list)
    print("\t features_to_geolayer", now_now_features_to_geolayer)
    print("\t\t first time loop", now_now_time_first_loop)
    print("\t\t\t feature_validator", now_now_feature_validator)
    print("\t\t\t feature", now_now_feature)
    print("\t\t now_geolayer_metadata", now_now_geolayer_metadata)
    print("\t\t fields_type_scan", now_now_fields_type_scan)
    print("\t\t now_clean_data", now_now_clean_data)

    now = time.time()
    for i in range(number):
        for path in file_path_list:
            test_geojson_file_with_ogr(
                path,
                field_name_filter=field_name_filter,
                bbox_extent=bbox_extent,
                bbox_filter=bbox_filter,
                feature_serialize=feature_serialize,
                feature_limit=feature_limit,
                feature_offset=feature_offset,
                clean_data=clean_data,
            )
    # print("\ngeojson_file_with_ogr", time.time() - now)

    #
    #
    # now = time.time()
    # for i in range(number):
    #     test_geojson_file_to_geocontainer(
    #         folder_path,
    #         field_name_filter=field_name_filter,
    #         bbox_extent=bbox_extent,
    #         bbox_filter=bbox_filter,
    #         feature_serialize=feature_serialize,
    #         feature_limit=feature_limit,
    #         feature_offset=feature_offset,
    #         clean_data=clean_data,
    #     )
    # print("geojson_file_to_geocontainer", time.time() - now)
    #
    #
    # now = time.time()
    # field_name_filter = [field_name_filter] * len(file_path_list)
    # for i in range(number):
    #     test_geojson_file_to_geocontainer_with_ogr(
    #         file_path_list,
    #         field_name_filter=field_name_filter,
    #         bbox_extent=bbox_extent,
    #         bbox_filter=bbox_filter,
    #         feature_serialize=feature_serialize,
    #         feature_limit=feature_limit,
    #         feature_offset=feature_offset,
    #     )
    # print("geojson_file_to_geocontainer_with_ogr", time.time() - now)
