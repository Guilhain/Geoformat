import geojson


path = '/home/gaverlant/PycharmProjects/GAV/Geoformat/data/geojson/traces-du-reseau-ferre-idf_merdique.geojson'

with open(path) as geojson_file:
    geojson_object = geojson.loads(geojson_file.read())

print(geojson_object.keys())

geolayer = {'metadata': {}, 'features': {}}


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

for feature in geojson_object_to_feature(geojson_object):
    print(feature)