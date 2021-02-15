import glob
import json
import os
import sys
import geojson
import geoformat



from geoformat_lib.conversion.feature_conversion import feature_list_to_geolayer, features_filter
from geoformat_lib.conf.geometry_variable import GEOFORMAT_GEOMETRY_TYPE


from geoformat_lib.conf.decorator import timeit

def get_layer_name(path, data):

    pass


def path_checker(path):

    pass

@timeit
def load_data(path, log_time=None):

    # verify that path exist
    if os.path.isfile(path):
        # get file name
        basename = os.path.basename(path)
        basename_split = basename.split(".geojson")
        if basename_split[-1] == "":
            name = ".geojson".join(basename_split[:-1])
        else:
            name = basename

        # open file
        with open(path, 'r') as geojson_file:
            json_object = json.loads(geojson_file.read())

    else:
        raise Exception('path is not a file')

    return json_object, name


# def feature_validator(
#     feature,
#     field_name_filter=None,
#     bbox_extent=False,
#     bbox_filter=None,
#     feature_serialize=None,
# ):
#     """
#     This function is here to adapt feature to some parameters at one time with this table of priorities
#
#
#     """
#     return_feature = True
#     if feature:
#         # Attribute Part
#         if "attributes" in feature:
#             if field_name_filter:
#                 feature_field_name_list = [
#                     str(field_name) for field_name in feature["attributes"].keys()
#                 ]
#                 for field_name in feature_field_name_list:
#                     if field_name not in field_name_filter:
#                         del feature["attributes"][field_name]
#
#         # Geometry Part
#         if "geometry" in feature:
#             if bbox_extent:
#                 bbox_feature = geoformat.geometry_to_bbox(feature["geometry"])
#                 feature["bbox"] = bbox_feature
#
#             if bbox_filter:
#                 return_feature = False
#                 if "bbox" in feature["geometry"]:
#                     bbox_feature = feature["geometry"]["bbox"]
#                 else:
#                     bbox_feature = geoformat.geometry_to_bbox(feature["geometry"])
#
#                 if geoformat.bbox_intersects_bbox(bbox_filter, bbox_feature):
#                     return_feature = True
#
#         # both
#         if return_feature:
#             if feature_serialize:
#                 return str(feature)
#             else:
#                 return feature
#
#     else:
#         return None


def geometry_to_feature(geometry, attributes=None):

    feature = {"geometry": geometry}
    if attributes:
        feature["attributes"] = attributes

    return feature


def attributes_to_feature(attributes, geometry=None):
    feature = {"attributes": attributes}
    if geometry:
        feature["geometry"] = geometry

    return geometry


# def convert_value_to_field_metadata(value, field_metadata):
#     """
#
#     OFSTBoolean = 1
#     OFSTFloat32 = 3
#     OFSTInt16 = 2
#     OFSTNone = 0
#     OFTBinary = 8
#     OFTDate = 9
#     OFTDateTime = 11
#     OFTInteger = 0
#     OFTInteger64 = 12
#     OFTInteger64List = 13
#     OFTIntegerList = 1
#     OFTReal = 2
#     OFTRealList = 3
#     OFTString = 4
#     OFTStringList = 5
#     OFTTime = 10
#
#
#
#     :param value:
#     :param field_metadata:
#     :return:
#     """
#
#     # empty field
#     if value == "":  # or value == ' ':
#         return None
#
#     if field_metadata["type"] == 0:
#         return int(value)
#
#     elif field_metadata["type"] == 1:
#         new_field_metadata = dict(field_metadata)
#         new_field_metadata["type"] = 0
#         return [
#             convert_value_to_field_metadata(value, new_field_metadata)
#             for value in value
#         ]
#
#     elif field_metadata["type"] == 2:
#         return float(value)
#
#     elif field_metadata["type"] == 3:
#         new_field_metadata = dict(field_metadata)
#         new_field_metadata["type"] = 2
#         return [
#             convert_value_to_field_metadata(value, new_field_metadata)
#             for value in value
#         ]
#
#     elif field_metadata["type"] == 4:
#         return str(value)
#
#     elif field_metadata["type"] == 5:
#         new_field_metadata = dict(field_metadata)
#         new_field_metadata["type"] = 4
#         return [
#             convert_value_to_field_metadata(value, new_field_metadata)
#             for value in value
#         ]
#
#     elif field_metadata["type"] == 6:
#         return str(value)
#
#     elif field_metadata["type"] == 7:
#         new_field_metadata = dict(field_metadata)
#         new_field_metadata["type"] = 6
#         return [
#             convert_value_to_field_metadata(value, new_field_metadata)
#             for value in value
#         ]
#
#     elif field_metadata["type"] == 8:
#         return value
#
#     elif field_metadata["type"] == 9:
#         return value
#
#     elif field_metadata["type"] == 10:
#         return value
#
#     else:
#         sys.exit("ERROR: field type unknown")


# def fields_scan_to_fields_metadata(fields_scan):
#     """
#     Make translation between fields scan and metadata fields
#
#     rules list(str(float(complex(int(bool)))
#
#     :param fields_scan:
#     :return:
#     """
#
#     # create final metadata dict
#     metadata_dict = {}
#     for field_name in fields_scan:
#
#         # store all python types in each field
#         type_value_list = []
#         for type_value in fields_scan[field_name]["type_data"]:
#             if fields_scan[field_name]["type_data"][type_value]:
#                 type_value_list.append(type_value)
#         type_value_set = set(type_value_list)
#
#         # initialize sub dict for field_name
#         metadata_dict[field_name] = {
#             "type": None,
#             "width": 0,
#             "precision": 0,
#             "index": 0,
#         }
#
#         if "NoneType" in type_value_set:
#             pass
#         if "bool" in type_value_set:
#             metadata_dict[field_name]["type"] = 1
#         if "int" in type_value_set:
#             if fields_scan[field_name]["int_bits"] >= 64:
#                 metadata_dict[field_name]["type"] = 12
#             else:
#                 metadata_dict[field_name]["type"] = 0
#             metadata_dict[field_name]["width"] = fields_scan[field_name]["int_bits"]
#         if "complex" in type_value_set:
#             metadata_dict[field_name]["type"] = 2
#         if "float" in type_value_set:
#             metadata_dict[field_name]["type"] = 2
#             metadata_dict[field_name]["width"] = fields_scan[field_name]["type_width"]
#             metadata_dict[field_name]["precision"] = fields_scan[field_name][
#                 "type_precision"
#             ]
#         if "str" in type_value_set:
#             metadata_dict[field_name]["type"] = 4
#             metadata_dict[field_name]["width"] = fields_scan[field_name]["type_width"]
#         if "list" in type_value_set:
#             type_list_set = fields_scan[field_name]["list"]["type_list"]
#             if "int" in type_list_set:
#                 if fields_scan[field_name]["list"]["type_list_int_bits"] >= 64:
#                     metadata_dict[field_name]["type"] = 13
#                 else:
#                     metadata_dict[field_name]["type"] = 1
#             if "float" in type_list_set:
#                 metadata_dict[field_name]["type"] = 3
#             if "str" in type_list_set:
#                 metadata_dict[field_name]["type"] = 5
#
#         # add index value
#         metadata_dict[field_name]["index"] = fields_scan[field_name]["index"]
#
#     return metadata_dict


# def geolayer_fields_type_scan(geolayer, field_name=None):
#     """
#     Must be added WideString / Binary / Date
#
#     ####  Data Type
#         # OFSTBoolean = 1
#         # OFSTFloat32 = 3
#         # OFSTInt16 = 2
#         # OFSTNone = 0
#         # OFTBinary = 8
#         # OFTDate = 9
#         # OFTDateTime = 11
#         # OFTInteger = 0
#         # OFTInteger64 = 12
#         # OFTInteger64List = 13
#         # OFTIntegerList = 1
#         # OFTReal = 2
#         # OFTRealList = 3
#         # OFTString = 4
#         # OFTStringList = 5
#         # OFTTime = 10
#         # OFTWideString = 6
#         # OFTWideStringList = 7
#
#
#     :param geolayer:
#     :param associate_medata:
#     :return:
#     """
#
#     def define_type_list(values_list, dict_type):
#         for value in values_list:
#             if isinstance(value, str):
#                 dict_type["type_list"].update(set(["str"]))
#             if isinstance(value, float):
#                 dict_type["type_list"].update(set(["float"]))
#             if isinstance(value, int):
#                 dict_type["type_list"].update(set(["int"]))
#                 int_size = sys.getsizeof(value)
#                 if int_size > dict_type["type_list_int_bits"]:
#                     dict_type["type_list_int_bits"] = int_size
#             if isinstance(value, complex):
#                 dict_type["type_list"].update(set(["complex"]))
#             if isinstance(value, bool):
#                 dict_type["type_list"].update(set(["bool"]))
#             if isinstance(value, (list, tuple, set)):
#                 dict_type = define_type_list(value, dict_type=dict_type)
#                 dict_type["type_list"].update(dict_type)
#
#         return dict_type
#
#     fields_scan = {}
#     field_index = 0
#
#     if field_name:
#         if isinstance(field_name, str):
#             field_name_list = [field_name]
#         elif isinstance(field_name, (list, tuple, set)):
#             field_name_list = list(field_name)
#         else:
#             print('field_name must be string value or list')
#     else:
#         field_name_list = None
#
#     for i_feat in geolayer["features"]:
#         feature = geolayer["features"][i_feat]
#         if "attributes" in feature:
#             if not field_name_list:
#                 field_name_list = list(feature["attributes"].keys())
#             for i_field, field_name in enumerate(field_name_list):
#                 # first apparition initialise dico
#                 if field_name not in fields_scan:
#                     fields_scan[field_name] = {
#                         "type_data": {
#                             "str": False,
#                             "float": False,
#                             "int": False,
#                             "complex": False,
#                             "NoneType": False,
#                             "bool": False,
#                             "list": False,
#                         },
#                         "list": {"type_list": set(), "type_list_int_bits": 0},
#                         "type_width": 0,
#                         "type_precision": 0,
#                         "int_bits": 0,
#                         "index": field_index,
#                     }
#                     field_index += 1
#
#                 ## Test value
#                 value = feature["attributes"][field_name]
#
#                 # Define Type
#                 if isinstance(value, str):
#                     fields_scan[field_name]["type_data"]["str"] = True
#                 if isinstance(value, float):
#                     fields_scan[field_name]["type_data"]["float"] = True
#                 if isinstance(value, int):
#                     fields_scan[field_name]["type_data"]["int"] = True
#                     fields_scan[field_name]["int_bits"] = sys.getsizeof(value)
#                 if isinstance(value, complex):
#                     fields_scan[field_name]["type_data"]["complex"] = True
#                 if isinstance(value, bool):
#                     fields_scan[field_name]["type_data"]["bool"] = True
#                 if value is None:
#                     fields_scan[field_name]["type_data"]["NoneType"] = True
#                 if isinstance(value, (list, tuple, set)):
#                     fields_scan[field_name]["type_data"]["list"] = True
#                     # define type_list
#                     type_list_dict = define_type_list(
#                         value, fields_scan[field_name]["list"]
#                     )
#                     fields_scan[field_name]["list"] = type_list_dict
#
#                 # Define width
#                 width_value = len(str(value))
#                 if width_value > fields_scan[field_name]["type_width"]:
#                     fields_scan[field_name]["type_width"] = width_value
#
#                 # Define precision
#                 if isinstance(value, float):
#                     precision_value = len(str(value).split(".")[-1])
#                     if precision_value > fields_scan[field_name]["type_precision"]:
#                         fields_scan[field_name]["type_precision"] = precision_value
#
#     return fields_scan


# def features_to_geolayer(
#     feature_list,
#     name,
#     field_order=True,
#     fields_metadata=None,
#     field_name_filter=None,
#     bbox_extent=True,
#     bbox_filter=None,
#     feature_serialize=False,
#     clean_data=False,
# ):
#
#     # if feature just a single feature inside
#     if isinstance(feature_list, dict) and (
#         "attributes" in feature_list or "geometry" in feature_list
#     ):
#         feature_list = [feature_list]
#
#     ## steps
#     # scan all features
#     # create metadata dict
#     # make an entire scan of data and make a correction of data if fields_metadata = None
#     # clean features data if clean_data = True
#
#     geolayer = {"metadata": {"name": name}, "features": {}}
#     existing_field = False
#     geometry_type_set = set()
#     extent = ()
#
#     now_feature_validator = 0
#     now_feature = 0
#     now_fields_type_scan = 0
#     now_clean_data = 0
#
#     i_feat = 0
#     now_loop = time.time()
#     for feature in feature_list:
#         now_feat_v = time.time()
#         feature = feature_validator(
#             feature,
#             field_name_filter=field_name_filter,
#             bbox_extent=bbox_extent,
#             bbox_filter=bbox_filter,
#             feature_serialize=False,
#         )
#         now_feature_validator += time.time() - now_feat_v
#
#         now_feat = time.time()
#         if feature:
#             geolayer["features"][i_feat] = {}
#
#             if "attributes" in feature:
#                 existing_field = True
#                 geolayer["features"][i_feat]["attributes"] = {}
#                 for field_name in feature["attributes"]:
#                     geolayer["features"][i_feat]["attributes"][field_name] = feature[
#                         "attributes"
#                     ][field_name]
#
#             if "geometry" in feature:
#                 geolayer["features"][i_feat]["geometry"] = feature["geometry"]
#                 # add geometry type in geometry_type_set
#                 if (
#                     geolayer["features"][i_feat]["geometry"]["type"]
#                     not in geometry_type_set
#                 ):
#                     geometry_type_set.update(set([feature["geometry"]["type"]]))
#
#                 if bbox_extent:
#                     if not "bbox" in geolayer["features"][i_feat]["geometry"]:
#                         bbox = geoformat.geometry_to_bbox(
#                             geolayer["features"][i_feat]["geometry"]
#                         )
#                     else:
#                         bbox = geolayer["features"][i_feat]["geometry"]["bbox"]
#                     # update extent
#                     if len(extent) == 0:
#                         extent = bbox
#                     else:
#                         extent = geoformat.bbox_union(bbox, extent)
#             i_feat += 1
#         now_feature += time.time() - now_feat
#
#     now_time_first_loop = time.time() - now_loop
#
#
#     now_metadata = time.time()
#     # if fields then we have to create fields metadata
#     if existing_field:
#         # if no fields_metadata we have to build one
#         if not fields_metadata:
#             # scan all data to have all data type for each field
#             fields_type_scan = geolayer_fields_type_scan(geolayer)
#             # Then deduce fields metadata
#             fields_metadata = fields_scan_to_fields_metadata(fields_type_scan)
#         # add fields metadata to geolayer
#         geolayer["metadata"]["fields"] = fields_metadata
#
#         # re-scan geolayer for data cleaning
#         if clean_data:
#             # clean / harmonize data with fields_metadata
#             if field_order:
#                 field_name_list = [0] * len(fields_metadata)
#                 for field_name in fields_metadata:
#                     field_name_list[fields_metadata[field_name]["index"]] = field_name
#             else:
#                 field_name_list = fields_metadata.keys()
#             for i_feat in geolayer["features"]:
#                 old_feature_attribute = geolayer["features"][i_feat]["attributes"]
#                 new_feature_attributes = {}
#                 for field_name in field_name_list:
#                     if field_name in old_feature_attribute:
#                         old_value = old_feature_attribute[field_name]
#                         new_value = convert_value_to_field_metadata(
#                             old_value, fields_metadata[field_name]
#                         )
#                         new_feature_attributes[field_name] = new_value
#                     else:
#                         old_feature_attribute[field_name] = None
#                 geolayer["features"][i_feat]["attributes"] = new_feature_attributes
#     now_geolayer_metadata = time.time() - now_metadata
#
#     # geometry metadata
#     if len(geometry_type_set) > 0:
#         geometry_type_list = list(geometry_type_set)
#         if len(geometry_type_set) == 1:
#             geolayer["metadata"]["geometry_ref"] = {"type": geometry_type_list[0]}
#         else:
#             geolayer["metadata"]["geometry_ref"] = {"type": geometry_type_list}
#         if bbox_extent:
#             geolayer["metadata"]["geometry_ref"]["extent"] = extent
#
#     # feature serialize
#     if feature_serialize:
#         for i_feat in geolayer["features"]:
#             feature = geolayer["features"][i_feat]
#             feature = feature_validator(feature, feature_serialize=feature_serialize)
#             geolayer["features"][i_feat] = feature
#
#     return geolayer

def json_object_to_feature_generator(
        json_object,
):
    # if it's a Feature Collection
    if json_object["type"] == "FeatureCollection":
        for i_feat, json_feature in enumerate(json_object["features"]):
            for feature in json_object_to_feature_generator(json_feature):
                if feature:
                    yield feature

    # if it's a Feature
    elif json_object["type"] == "Feature":
        feature = {}
        if "properties" in json_object:
            feature["attributes"] = dict(json_object["properties"])

        if "geometry" in json_object:
            feature["geometry"] = dict(json_object["geometry"])

        if feature:
            yield feature

    # if it's a geometry
    elif json_object["type"].upper() in GEOFORMAT_GEOMETRY_TYPE:
        feature = {"geometry": dict(json_object)}

        if feature:
            yield feature
    else:
        raise Exception("no geojson compatible data")


def geojson_object_to_feature(geojson_object, bbox_extent=True):

    if isinstance(geojson_object, geojson.feature.FeatureCollection):

        for i_feat, geojson_feature in enumerate(geojson_object["features"]):
            for feature in geojson_object_to_feature(
                geojson_feature, bbox_extent=bbox_extent
            ):
                yield feature

    elif isinstance(geojson_object, geojson.feature.Feature):
        feature = {}
        if "properties" in geojson_object:
            for i_field, field_name in enumerate(geojson_object["properties"]):
                if i_field == 0:
                    feature["attributes"] = {}

                feature["attributes"][field_name] = geojson_object["properties"][
                    field_name
                ]

        if "geometry" in geojson_object:
            feature["geometry"] = dict(geojson_object["geometry"])
            if bbox_extent:
                feature["geometry"]["bbox"] = geoformat.geometry_to_bbox(
                    geojson_object["geometry"]
                )

        yield feature
    # else if it's a geometry object
    else:
        feature = {"geometry": dict(geojson_object)}
        if bbox_extent:
            feature["geometry"]["bbox"] = geoformat.geometry_to_bbox(
                feature["geometry"]
            )
        yield feature


def geojson_file_to_geocontainer(
    path,
    field_name_filter=None,
    bbox_extent=True,
    bbox_filter=None,
    feature_serialize=False,
    feature_limit=None,
    feature_offset=None,
    clean_data=False
):
    """

    """

    ## verify if path is a file or directory path
    if isinstance(path, (list, tuple, set)):
        geojson_path_list = path
    elif os.path.isdir(path):
        # test relative path
        dirname = os.path.dirname(__file__)
        path = os.path.join(dirname, path)
        # recuperate all geojson file in directory
        geojson_path_list = glob.glob(path + "*.geojson")
    elif os.path.isfile(path):
        geojson_path_list = [path]
    else:
        sys.exit("error: your path must be a dir/file path or a list of path")

    # init geocontainer
    geocontainer = {"layers": {}, "metadata": {}}
    # is usefull to determine if there is a geometric geolayer in geocontainer (to compute bbox_extent)

    # init GEOMETRIC option
    geometry_first = True
    geocontainer_extent = False
    geometry_in_geocontainer = False
    geometry_in_geolayer = False
    for path in geojson_path_list:
        # recuperate geolayer
        geolayer = geojson_file_to_geolayer(
            path,
            clean_data=clean_data,
            field_name_filter=field_name_filter,
            bbox_extent=bbox_extent,
            bbox_filter=bbox_filter,
            feature_serialize=feature_serialize,
        )
        geolayer_name = geolayer["metadata"]["name"]
        # GEOMETRY TEST
        # test if geometry is present in geolayer
        if "geometry_ref" in geolayer["metadata"]:
            geometry_in_geolayer = True
            geometry_in_geocontainer = True

            # if bbox_extent and geometry is present in geolayer
            if bbox_extent and geometry_first and geometry_in_geolayer:
                geocontainer_extent = geolayer["metadata"]["geometry_ref"]["extent"]
                geometry_first = False
            # if bbox_extent and not first
            if bbox_extent and not geometry_first and geometry_in_geolayer:
                geocontainer_extent = geoformat.bbox_union(
                    geocontainer_extent, geolayer["metadata"]["geometry_ref"]["extent"]
                )

        geocontainer["layers"][geolayer_name] = geolayer

        # reinit geometry_in_geolayer
        geometry_in_geolayer = False

    if bbox_extent and geometry_in_geocontainer:
        geocontainer["metadata"]["extent"] = geocontainer_extent

    # if geolayer in geocontaire
    if len(geocontainer["layers"]) > 0:
        return geocontainer


@timeit
def from_geojson_get_features_list(
        geojson_in_dict,
        field_name_filter,
        geometry_type_filter,
        bbox_filter, serialize,
        bbox_extent,
        feature_limit,
        feature_offset,
        log_time=None
):

    # create feature generator from file
    features_generator = json_object_to_feature_generator(
        json_object=geojson_in_dict
    )

    # get features list
    features_list = [
        feature for feature in features_filter(
            geolayer_feature_list_or_generator=features_generator,
            field_name_filter=field_name_filter,
            geometry_type_filter=geometry_type_filter,
            bbox_filter=bbox_filter,
            serialize=serialize,
            bbox_extent=bbox_extent,
            feature_limit=feature_limit,
            feature_offset=feature_offset,
            log_time=log_time
        )
    ]

    return features_list

@timeit
def geojson_file_to_geolayer(
    path,
    field_name_filter=None,
    geometry_type_filter=None,
    bbox_extent=True,
    bbox_filter=None,
    serialize=False,
    feature_limit=None,
    feature_offset=None,
    clean_data=False,
    log_time=None
):

    # load data and get name
    data_geojson_in_dict, name = load_data(path, log_time=log_time)

    if data_geojson_in_dict:
        # filter features
        features_list = from_geojson_get_features_list(
            geojson_in_dict=data_geojson_in_dict,
            field_name_filter=field_name_filter,
            geometry_type_filter=geometry_type_filter,
            bbox_filter=bbox_filter,
            serialize=None,
            bbox_extent=False,
            feature_limit=feature_limit,
            feature_offset=feature_offset,
            log_time=log_time
        )

        # create geolayer from filter feature list
        geolayer = feature_list_to_geolayer(
            feature_list=features_list,
            geolayer_name=name,
            field_name_filter=None,
            force_field_conversion=False,
            geometry_type_filter=None,
            bbox_filter=None,
            bbox_extent=bbox_extent,
            crs=None,
            serialize=serialize,
            log_time=log_time
        )

        return geolayer
