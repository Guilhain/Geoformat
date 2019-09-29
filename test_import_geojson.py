import sys
import geojson
import geoformat
import os
import time

def convert_value_to_field_metadata(value, field_metadata):
    """

    OFSTBoolean = 1
    OFSTFloat32 = 3
    OFSTInt16 = 2
    OFSTNone = 0
    OFTBinary = 8
    OFTDate = 9
    OFTDateTime = 11
    OFTInteger = 0
    OFTInteger64 = 12
    OFTInteger64List = 13
    OFTIntegerList = 1
    OFTReal = 2
    OFTRealList = 3
    OFTString = 4
    OFTStringList = 5
    OFTTime = 10



    :param value:
    :param field_metadata:
    :return:
    """

    # empty field
    if value == '':  # or value == ' ':
        return None

    if field_metadata['type'] == 0:
        return int(value)

    elif field_metadata['type'] == 1:
        new_field_metadata = dict(field_metadata)
        new_field_metadata['type'] = 0
        return [convert_value_to_field_metadata(value, new_field_metadata) for value in value]

    elif field_metadata['type'] == 2:
        return float(value)

    elif field_metadata['type'] == 3:
        new_field_metadata = dict(field_metadata)
        new_field_metadata['type'] = 2
        return [convert_value_to_field_metadata(value, new_field_metadata) for value in value]

    elif field_metadata['type'] == 4:
        return str(value)

    elif field_metadata['type'] == 5:
        new_field_metadata = dict(field_metadata)
        new_field_metadata['type'] = 4
        return [convert_value_to_field_metadata(value, new_field_metadata) for value in value]

    elif field_metadata['type'] == 6:
        return str(value)

    elif field_metadata['type'] == 7:
        new_field_metadata = dict(field_metadata)
        new_field_metadata['type'] = 6
        return [convert_value_to_field_metadata(value, new_field_metadata) for value in value]

    elif field_metadata['type'] == 8:
        return value

    elif field_metadata['type'] == 9:
        return value

    elif field_metadata['type'] == 10:
        return value

    else:
        print('ERROR: field type unknown')

def fields_scan_to_fields_metadata(fields_scan):
    """
    Make translation between fields scan and metadata fields
    
    rules list(str(float(complex(int(bool)))

    :param fields_scan: 
    :return: 
    """
    
    # create final metadata dict
    metadata_dict = {}
    for field_name in fields_scan:

        # store all python types in each field
        type_value_list = []
        for type_value in fields_scan[field_name]['type_data']:
            if fields_scan[field_name]['type_data'][type_value]:
                type_value_list.append(type_value)
        type_value_set = set(type_value_list)

        # initialize sub dict for field_name
        metadata_dict[field_name] = {'type': None, 'width': 0, 'precision': 0, 'index': 0}

        if 'NoneType' in type_value_set:
            pass
        if 'bool' in type_value_set:
            metadata_dict[field_name]['type'] = 1
        if 'int' in type_value_set:
            if fields_scan[field_name]['int_bits'] >= 64:
                metadata_dict[field_name]['type'] = 12
            else:
                metadata_dict[field_name]['type'] = 0
            metadata_dict[field_name]['width'] = fields_scan[field_name]['int_bits']
        if 'complex' in type_value_set:
            metadata_dict[field_name]['type'] = 2
        if 'float' in type_value_set:
            metadata_dict[field_name]['type'] = 2
            metadata_dict[field_name]['width'] = fields_scan[field_name]['type_width']
            metadata_dict[field_name]['precision'] = fields_scan[field_name]['type_precision']
        if 'str' in type_value_set:
            metadata_dict[field_name]['type'] = 4
            metadata_dict[field_name]['width'] = fields_scan[field_name]['type_width']
        if 'list' in type_value_set:
            type_list_set = fields_scan[field_name]['list']['type_list']
            if 'int' in type_list_set:
                if fields_scan[field_name]['list']['type_list_int_bits'] >= 64:
                    metadata_dict[field_name]['type'] = 13
                else:
                    metadata_dict[field_name]['type'] = 1
            if 'float' in type_list_set:
                metadata_dict[field_name]['type'] = 3
            if 'str' in type_list_set:
                metadata_dict[field_name]['type'] = 5

        # add index value
        metadata_dict[field_name]['index'] = fields_scan[field_name]['index']

    return metadata_dict


def geolayer_fields_type_scan(geolayer):
    """
    Must be added WideString / Binary / Date

    ####  Data Type
        # OFSTBoolean = 1
        # OFSTFloat32 = 3
        # OFSTInt16 = 2
        # OFSTNone = 0
        # OFTBinary = 8
        # OFTDate = 9
        # OFTDateTime = 11
        # OFTInteger = 0
        # OFTInteger64 = 12
        # OFTInteger64List = 13
        # OFTIntegerList = 1
        # OFTReal = 2
        # OFTRealList = 3
        # OFTString = 4
        # OFTStringList = 5
        # OFTTime = 10
        # OFTWideString = 6
        # OFTWideStringList = 7


    :param geolayer:
    :param associate_medata:
    :return:
    """
    def define_type_list(values_list, dict_type):
        for value in values_list:
            if isinstance(value, str):
                dict_type['type_list'].update(set(['str']))
            if isinstance(value, float):
                dict_type['type_list'].update(set(['float']))
            if isinstance(value, int):
                dict_type['type_list'].update(set(['int']))
                int_size = sys.getsizeof(value)
                if int_size > dict_type['type_list_int_bits']:
                    dict_type['type_list_int_bits'] = int_size
            if isinstance(value, complex):
                dict_type['type_list'].update(set(['complex']))
            if isinstance(value, bool):
                dict_type['type_list'].update(set(['bool']))
            if isinstance(value, (list, tuple, set)):
                dict_type = define_type_list(value, dict_type=dict_type)
                dict_type['type_list'].update(dict_type)
                
        return dict_type

    fields_scan = {}
    field_index = 0
    for i_feat in geolayer['features']:
        feature = geolayer['features'][i_feat]
        if 'attributes' in feature:
            for i_field, field_name in enumerate(feature['attributes']):
                # first apparition initialise dico
                if field_name not in fields_scan:
                    fields_scan[field_name] = {
                        'type_data': {
                            'str': False,
                            'float': False,
                            'int': False,
                            'complex': False,
                            'NoneType': False,
                            'bool': False,
                            'list': False,
                        },
                        'list': {'type_list': set(), 'type_list_int_bits': 0},
                        'type_width': 0,
                        'type_precision': 0,
                        'int_bits': 0,
                        'index': field_index
                    }
                    field_index += 1


                ## Test value
                value = feature['attributes'][field_name]

                # Define Type
                if isinstance(value, str):
                    fields_scan[field_name]['type_data']['str'] = True
                if isinstance(value, float):
                    fields_scan[field_name]['type_data']['float'] = True
                if isinstance(value, int):
                    fields_scan[field_name]['type_data']['int'] = True
                    fields_scan[field_name]['int_bits'] = sys.getsizeof(value)
                if isinstance(value, complex):
                    fields_scan[field_name]['type_data']['complex'] = True
                if isinstance(value, bool):
                    fields_scan[field_name]['type_data']['bool'] = True
                if value is None:
                    fields_scan[field_name]['type_data']['NoneType'] = True
                if isinstance(value, (list, tuple, set)):
                    fields_scan[field_name]['type_data']['list'] = True
                    # define type_list
                    type_list_dict = define_type_list(value, fields_scan[field_name]['list'])
                    fields_scan[field_name]['list'] = type_list_dict

                # Define width
                width_value = len(str(value))
                if width_value > fields_scan[field_name]['type_width']:
                    fields_scan[field_name]['type_width'] = width_value

                # Define precision
                if isinstance(value, float):
                    precision_value = len(str(value).split('.')[-1])
                    if precision_value > fields_scan[field_name]['type_precision']:
                        fields_scan[field_name]['type_precision'] = precision_value

    return fields_scan


def feature_list_to_geolayer(feature_list, name, field_order=True, fields_metadata=None, extent_bbox=True, feature_serialize=False, clean_data=False):
    ## steps
    # scan all features
    # create metadata dict
    # make an entire scan of data and make a correction of data if fields_metadata = None

    geolayer = {'metadata': {'name': name}, 'features': {}}

    field_name_set = set()
    field_name_list = []
    geometry_type_set = set()
    extent = ()

    for i_feat, feature in enumerate(feature_list):
        geolayer['features'][i_feat] = {}

        if 'attributes' in feature:
            geolayer['features'][i_feat]['attributes'] = {}
            for field_name in feature['attributes']:
                geolayer['features'][i_feat]['attributes'][field_name] = feature['attributes'][field_name]
                if field_name not in field_name_set:
                    field_name_set.update(set([field_name]))
                    field_name_list.append(field_name)

        if 'geometry' in feature:
            geolayer['features'][i_feat]['geometry'] = feature['geometry']
            # add geometry type in geometry_type_set
            if geolayer['features'][i_feat]['geometry']['type'] not in geometry_type_set:
                geometry_type_set.update(set([feature['geometry']['type']]))

            if extent_bbox:
                if not 'bbox' in geolayer['features'][i_feat]['geometry']:
                    bbox = geoformat.coordinates_to_bbox(geolayer['features'][i_feat]['geometry']['coordinates'])
                    geolayer['features'][i_feat]['geometry']['bbox'] = bbox
                else:
                    bbox = geolayer['features'][i_feat]['geometry']['bbox']
                # update extent
                if len(extent) == 0:
                    extent = bbox
                else:
                    extent = geoformat.bbox_union(bbox, extent)

    # if fields then we have to create fields metadata
    if len(field_name_set) > 0:
        # if no fields_metadata we have to build one
        if not fields_metadata:
            # scan all data to have all data type for each field
            fields_type_scan = geolayer_fields_type_scan(geolayer)
            # Then deduce fields metadata
            fields_metadata = fields_scan_to_fields_metadata(fields_type_scan)
        # add fields metadata to geolayer
        geolayer['metadata']['fields'] = fields_metadata

        # clean / harmonize data with fields_metadata
        if field_order:
            field_name_list = [0] * len(fields_metadata)
            for field_name in fields_metadata:
                field_name_list[fields_metadata[field_name]['index']] = field_name
        else:
            field_name_list = fields_metadata.keys()

        # re-scan geolayer for data cleaning
        if clean_data:
            for i_feat in geolayer['features']:
                old_feature_attribute = geolayer['features'][i_feat]['attributes']
                new_feature_attributes = {}
                for field_name in field_name_list:
                    if field_name in old_feature_attribute:
                        old_value = old_feature_attribute[field_name]
                        new_value = convert_value_to_field_metadata(old_value, fields_metadata[field_name])
                        new_feature_attributes[field_name] = new_value
                    else:
                        old_feature_attribute[field_name] = None
                geolayer['features'][i_feat]['attributes'] = new_feature_attributes
                
    # geometry metadata
    if len(geometry_type_set) > 0:
        geometry_type_list = list(geometry_type_set)
        if len(geometry_type_set) == 1:
            geolayer['metadata']['geometry_ref'] = {"type": geometry_type_list[0]}
        else:
            geolayer['metadata']['geometry_ref'] = {"type": geometry_type_list}
        if extent_bbox:
            geolayer['metadata']['geometry_ref']['extent'] = extent

    return geolayer


def geojson_object_to_feature(geojson_object, bbox_extent=True):

    if isinstance(geojson_object, geojson.feature.FeatureCollection):

        for i_feat, geojson_feature in enumerate(geojson_object['features']):

            for feature in geojson_object_to_feature(geojson_feature):
                yield feature

    elif isinstance(geojson_object, geojson.feature.Feature):
        feature = {}
        geojson_key_set = set(geojson_object.keys())
        if 'properties' in geojson_key_set:
            for i_field, field_name in enumerate(geojson_object['properties']):
                if i_field == 0:
                    feature['attributes'] = {}

                feature['attributes'][field_name] = geojson_object['properties'][field_name]

        if 'geometry' in geojson_key_set:
            feature['geometry'] = dict(geojson_object['geometry'])
            if bbox_extent:
                feature['geometry']['bbox'] = geoformat.geometry_to_bbox(geojson_object['geometry'])

        yield feature

    # geojson_geometry_objects = (
    # geojson.geometry.Point,
    # geojson.geometry.MultiPoint,
    # geojson.geometry.LineString,
    # geojson.geometry.MultiLineString,
    # geojson.geometry.Polygon,
    # geojson.geometry.MultiPolygon,
    # geojson.geometry.GeometryCollection
    # )
    # if isinstance(geojson_object, geojson_geometry_objects):
    else:
        feature = {'geometry': dict(geojson_object)}
        yield feature

def geojson_file_to_geocontainer(path):
    import os
    import glob

    ## verify if path is a file or directory path
    if not os.path.isfile(path):
        # test relative path
        dirname = os.path.dirname(__file__)
        path = os.path.join(dirname, path)
        # recuperate all geojson file in directory
        geojson_path_list = glob.glob(path+'*.geojson')
    else:
        geojson_path_list = [path]

    # init geocontainer
    geocontainer = {'layers': {}, 'metadata': {}}

    for path in geojson_path_list:
        geolayer = geojson_file_to_geolayer(path)

def geojson_file_to_geolayer(path):

    # verify that path exist
    if os.path.isfile(path):
        basename = os.path.basename(path)
        basename_split = basename.split('.geojson')
        if basename_split[-1] == '':
            name = '.geojson'.join(basename_split[:-1])
        else:
            name = basename

        with open(path) as geojson_file:
            geojson_object = geojson.loads(geojson_file.read())

        features_list = geojson_object_to_feature(geojson_object)
        geolayer = feature_list_to_geolayer(features_list, name)

        return geolayer
    else:
        sys.exit('error: your path must be a file path')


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


import glob

file_path_list = [
'/home/guilhain/PycharmProjects/Geoformat/data/geojson/MultiPoint.geojson',
'/home/guilhain/PycharmProjects/Geoformat/data/geojson/MultiLineString.geojson',
'/home/guilhain/PycharmProjects/Geoformat/data/geojson/Point.geojson',
'/home/guilhain/PycharmProjects/Geoformat/data/geojson/MultiPolygon.geojson',
'/home/guilhain/PycharmProjects/Geoformat/data/geojson/LineString.geojson',
'/home/guilhain/PycharmProjects/Geoformat/data/geojson/Polygon.geojson'
]
file_path_list = glob.glob('/home/guilhain/PycharmProjects/Geoformat/data/geojson/*')
file_path_list = ['/home/guilhain/PycharmProjects/Geoformat/data/geojson/traces-du-reseau-ferre-idf.geojson']

# for file_path in file_path_list:
#     print(file_path)
#     print(geojson_file_to_geolayer(file_path))

def test_geojson_file_to_geolayer(path):
    geolayer = geojson_file_to_geolayer(path)
    return geolayer


def test_geojson_file_with_ogr(path):
    geolayer = geoformat.ogr_layer_to_geolayer(path)
    return geolayer



number = 100
now = time.time()
for i in range(number):
    for path in file_path_list:
        test_geojson_file_to_geolayer(path)['metadata']['name']
print(time.time() - now)

now = time.time()
for i in range(number):
    for path in file_path_list:
        test_geojson_file_with_ogr(path)['metadata']['name']
print(time.time() - now)