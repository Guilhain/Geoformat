import sys
import geojson


def geolayer_attributes_metadata(geolayer):
    """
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
    metadata_full_test = {}
    for i_feat in geolayer['features']:
        feature = geolayer['features'][i_feat]
        if 'attributes' in feature:
            for field_name in feature['attributes']:

                # first apparition initialise dico
                if field_name not in metadata_full_test:
                    metadata_full_test[field_name] = {
                        'type_data': {
                            'str': False,
                            'float': False,
                            'int': False,
                            'complex': False,
                            'NoneType': False,
                            'bool': False,
                            'list': False,
                        },
                        'type_width': 0,
                        'type_precision': 0
                    }

                ## Test value
                value = feature['attributes'][field_name]

                # Define Type
                if isinstance(value, str):
                    metadata_full_test[field_name]['type_data']['str'] = True
                if isinstance(value, float):
                    metadata_full_test[field_name]['type_data']['float'] = True
                if isinstance(value, int):
                    metadata_full_test[field_name]['type_data']['int'] = True
                if isinstance(value, complex):
                    metadata_full_test[field_name]['type_data']['complex'] = True
                if isinstance(value, bool):
                    metadata_full_test[field_name]['type_data']['bool'] = True
                if value is None:
                    metadata_full_test[field_name]['type_data']['NoneType'] = True
                if isinstance(value, (list, tuple)):
                    metadata_full_test[field_name]['type_data']['list'] = True


                # Define width
                width_value = len(str(value))
                if width_value > metadata_full_test[field_name]['type_width']:
                    metadata_full_test[field_name]['type_width'] = width_value

                # Define precision
                if isinstance(value, float):
                    precision_value = len(str(value).split('.')[-1])
                    if precision_value >  metadata_full_test[field_name]['type_precision']:
                        metadata_full_test[field_name]['type_precision'] = len(str(value).split('.')[-1])

    return metadata_full_test









def geojson_object_to_feature(geojson_object):

    if isinstance(geojson_object, geojson.feature.FeatureCollection):

        for i_feat, geojson_feature in enumerate(geojson_object['features']):

            for feature in geojson_object_to_feature(geojson_feature):
                yield feature

    if isinstance(geojson_object, geojson.feature.Feature):

        feature = {}
        geojson_key_set = set(geojson_object.keys())
        if 'properties' in geojson_key_set:
            for i_field, field_name in enumerate(geojson_object['properties']):
                if i_field == 0:
                    feature['attributes'] = {}

                feature['attributes'][field_name] = geojson_object['properties'][field_name]

        if 'geometry' in geojson_key_set:
            feature['geometry'] = dict(geojson_object['geometry'])

        yield feature


def geojson_object_to_geolayer(geojson_object, name):

    geolayer = {'metadata': {'name': name}, 'features': {}}

    field_name_set = set()
    field_name_list = []
    geometry_type_set = set()

    for i_feat, feature in enumerate(geojson_object_to_feature(geojson_object)):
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

            if geolayer['features'][i_feat]['geometry']['type'] not in geometry_type_set:
                geometry_type_set.update(set([feature['geometry']['type']]))

    # field metadata
    if len(field_name_set) > 0:
        geolayer['metadata']['fields'] = {}
        for field_name in field_name_list:
            geolayer['metadata']['fields'][field_name] = {}

        metadata_scan = geolayer_attributes_metadata(geolayer)
        for i_field, field_name in enumerate(metadata_scan):
            for type_data in metadata_scan[field_name]['type_data']:
                if metadata_scan[field_name]['type_data'][type_data]:
                    print(i_field, field_name, type_data)
    # geometry metadata

def geojson_file_to_geolayer(path):
    import os

    if not os.path.isfile(path):
        # test relative path
        dirname = os.path.dirname(__file__)
        path = os.path.join(dirname, path)
        print(path)

    if os.path.isfile(path):

        basename = os.path.basename(path)
        basename_split = basename.split('.geojson')
        if basename_split[-1] == '':
            name = '.geojson'.join(basename_split[:-1])
        else:
            name = basename

        with open(path) as geojson_file:
            geojson_object = geojson.loads(geojson_file.read())

        geolayer = geojson_object_to_geolayer(geojson_object, name)

        return geolayer
    else:
        sys.exit('error: your path must be a file path')


path = 'data/geojson/traces-du-reseau-ferre-idf.geojson'
geojson_file_to_geolayer(path)