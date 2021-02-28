from geoformat_lib.driver import geoformat_to_geojson
import time
import geoformat
from geoformat_lib.driver.ogr.ogr_driver import ogr_layer_to_geolayer
import glob
import copy

from geoformat_lib.conf.decorator import timeit
from geoformat_lib.conf.timer import Timer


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

    #######
    #
    # TEST FEATURE
    #
    #######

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
    #
    # file_path_list = glob.glob("data/geojson/*")
    # folder_path = "/home/gaverlant/PycharmProjects/GAV/Geoformat/data/geojson/"

    #######
    #
    # METRO
    #
    #######

    # file_path_list = ["data/geojson/traces-du-reseau-ferre-idf.geojson"]
    #
    # field_name_filter = ["extcode", "res_com", "mode"]
    # bbox_extent = False
    # bbox_filter = [2.3574, 48.8608, 2.373, 48.868]
    # serialize = False
    # feature_limit = None
    # feature_offset = None
    # clean_data = True

    #######
    #
    # COASTLINE
    #
    #######

    coast_line_10_path = 'data/NATURAL_EARTH_DATA/ne_10m_coastline/ne_10m_coastline.shp'
    coast_line_10_geojson_path = 'data/geojson/ne_10m_coastline.geojson'

    # coast_line_10_geolayer = geoformat.ogr_layer_to_geolayer(coast_line_10_path)
    # geoformat.geolayer_to_ogr_layer(coast_line_10_geolayer, coast_line_10_geojson_path, 'geojson')

    path = coast_line_10_geojson_path
    file_path_list = [coast_line_10_geojson_path]
    field_name_filter = None
    geometry_type_filter = None
    bbox_extent = False
    bbox_filter = None
    serialize = False
    feature_limit = None
    feature_offset = None
    clean_data = True

    log_time = Timer(timer_name='test')
    # log_time = None
    now = time.time()
    for path in file_path_list:
        geolayer = geoformat_to_geojson.geojson_file_to_geolayer(
            path,
            field_name_filter=field_name_filter,
            geometry_type_filter=geometry_type_filter,
            bbox_extent=bbox_extent,
            bbox_filter=bbox_filter,
            serialize=serialize,
            feature_limit=feature_limit,
            feature_offset=feature_offset,
            clean_data=clean_data,
            log_time=log_time
        )
    print(time.time()-now)
    features_list = log_time.print(time_unit='ms')
    from geoformat_lib.conversion.feature_conversion import feature_list_to_geolayer
    from geoformat_lib.explore_data.print_data import print_features_data_table
    print(print_features_data_table(geolayer=feature_list_to_geolayer(features_list, geolayer_name='timer')))

        # print(geoformat.print_metadata_field_table(geolayer))
        # print(geoformat.print_features_data_table(geolayer))

    # ogr_geolayer = geoformat.ogr_layer_to_geolayer(coast_line_10_path)


    # now = time.time()
    # for i in range(number):
    #     for path in file_path_list:
    #         test_geojson_file_with_ogr(
    #             path,
    #             field_name_filter=field_name_filter,
    #             bbox_extent=bbox_extent,
    #             bbox_filter=bbox_filter,
    #             feature_serialize=feature_serialize,
    #             feature_limit=feature_limit,
    #             feature_offset=feature_offset,
    #             clean_data=clean_data,
    #         )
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
