from driver import geoformat_driver_geojson
import time
import geoformat
import glob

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
# file_path_list = ["data/geojson/traces-du-reseau-ferre-idf.geojson"]
# file_path_list = 'data/geojson/Feature_MultiLineString.geojson'

# for file_path in file_path_list:
#     print(file_path)
#     print(geojson_file_to_geolayer(file_path))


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
    geolayer = geoformat_driver_geojson.geojson_file_to_geolayer(
        path,
        field_name_filter=field_name_filter,
        bbox_extent=bbox_extent,
        bbox_filter=bbox_filter,
        feature_serialize=feature_serialize,
        feature_limit=feature_limit,
        feature_offset=feature_offset,
        clean_data=clean_data,
    )
    return geolayer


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

    geolayer = geoformat.ogr_layer_to_geolayer(
        path,
        field_name_filter=field_name_filter,
        bbox_extent=bbox_extent,
        bbox_filter=bbox_filter,
        feature_serialize=feature_serialize,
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


field_name_filter = ["extcode", "res_com", "mode"]
bbox_extent = True
bbox_filter = [2.3574, 48.8608, 2.373, 48.868]
feature_serialize = False
feature_limit = None
feature_offset = None
clean_data = False

number = 100
now = time.time()
for i in range(number):
    for path in file_path_list:
        test_geojson_file_to_geolayer(
            path,
            field_name_filter=field_name_filter,
            bbox_extent=bbox_extent,
            bbox_filter=bbox_filter,
            feature_serialize=feature_serialize,
            feature_limit=feature_limit,
            feature_offset=feature_offset,
            clean_data=clean_data,
        )
print("geojson_file_to_geolayer", time.time() - now)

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
print("geojson_file_with_ogr", time.time() - now)


now = time.time()
for i in range(number):
    test_geojson_file_to_geocontainer(
        file_path_list,
        field_name_filter=field_name_filter,
        bbox_extent=bbox_extent,
        bbox_filter=bbox_filter,
        feature_serialize=feature_serialize,
        feature_limit=feature_limit,
        feature_offset=feature_offset,
        clean_data=clean_data,
    )
print("geojson_file_to_geocontainer", time.time() - now)


now = time.time()
for i in range(number):
    test_geojson_file_to_geocontainer_with_ogr(
        file_path_list,
        field_name_filter=field_name_filter,
        bbox_extent=bbox_extent,
        bbox_filter=bbox_filter,
        feature_serialize=feature_serialize,
        feature_limit=feature_limit,
        feature_offset=feature_offset,
    )
print("geojson_file_to_geocontainer_with_ogr", time.time() - now)


# bbox_polygon_coordinates = geoformat.bbox_to_polygon_coordinates(bbox_filter)
# bbox_polygon = {"type": 'Polygon', 'coordinates': bbox_polygon_coordinates}
# bbox_feature = geometry_to_feature(bbox_polygon)
# geolayer = features_to_geolayer(bbox_feature, 'bbox')
#
# print(geolayer)
#
# geoformat.geolayer_to_ogr_layer(geolayer, '/home/gaverlant/PycharmProjects/GAV/Geoformat/', 'geojson')
# now = time.time()
# geocontainer = geoformat.geojson_file_to_geocontainer(
#     file_path_list,
#     field_name_filter=["extcode", "res_com"],
#     bbox_filter=bbox_filter,
#     bbox_extent=False,
#     feature_serialize=True,
# )
# print(time.time() - now)

# for layer_name in geocontainer["layers"]:
#     geolayer = geocontainer["layers"][layer_name]
#     print(geolayer["metadata"]["name"], len(geolayer["features"]))
#     for i_feat in geolayer['features']:
#         feature = geolayer['features'][i_feat]
#         print(type(feature), feature)
