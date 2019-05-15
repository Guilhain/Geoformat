import sys
import geojson

def retype_data(data, associate_medata=None):
    pass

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
            print(type(geojson_object['properties']), geojson_object['properties'])

        if 'geometry' in geojson_key_set:
            print(type(geojson_object['geometry']))
            feature['geometry'] = dict(geojson_object['geometry'])

        yield feature


def geojson_object_to_geolayer(geojson_object, name):


    geolayer = {'metadata': {'name': name} , 'features':{}}

    for i_feat, feature in enumerate(geojson_object_to_feature(geojson_object)):
        if i_feat == 0:
            if feature['attributes']:
                for field_name in feature:
                    geolayer['metadata']['fields'][field_name] =



def geojson_file_to_geolayer(path):
    import os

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



path = '/home/gaverlant/PycharmProjects/GAV/Geoformat/data/geojson/traces-du-reseau-ferre-idf_merdique.geojson'
geojson_file_to_geolayer(path)
