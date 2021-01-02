from tests.test_all import test_function

from tests.data.features import (
    feature_dpt_data_only_a,
    feature_dpt_data_and_geometry_a,
    feature_dpt_geometry_only_a,
)

from geoformat_lib.filter.feature import (
    feature_filter_geometry,
    feature_filter_attributes,
    feature_filter
)

from tests.data.features import (
    feature_geometry_only_collection,
    feature_geometry_only_collection_with_empty_geometries
)

feature_filter_geometry_parameters = {
    0: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    1: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": 'Point',
        "bbox_filter": None,
        "return_value": {}
    },
    2: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": 'MultiPolygon',
        "bbox_filter": None,
        "return_value": {}
    },
    3: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": None,
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    4: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": {'MultiPolygon', 'Polygon'},
        "bbox_filter": None,
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    5: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": None,
        "bbox_filter": (381932, 6742442, 473394, 6832996),
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    6: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": None,
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": {}
    },
    7: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": None,
        "bbox_filter": {(-10, -10, 10, 10), (381932, 6742442, 473394, 6832996)},
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    8: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": 'Point',
        "bbox_filter": (381932, 6742442, 473394, 6832996),
        "return_value": {}
    },
    9: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": 'MultiPolygon',
        "bbox_filter":  (381932, 6742442, 473394, 6832996),
        "return_value": {}
    },
    10: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (381932, 6742442, 473394, 6832996),
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    11: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": {}
    },
    12: {
        "feature": feature_dpt_geometry_only_a,
        "geometry_type_filter": {'MultiPolygon', 'Polygon'},
        "bbox_filter": {(-10, -10, 10, 10), (381932, 6742442, 473394, 6832996)},
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    13: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    14: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": 'Point',
        "bbox_filter": None,
        "return_value": {}
    },
    15: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": 'MultiPolygon',
        "bbox_filter": None,
        "return_value": {}
    },
    16: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": None,
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    17: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": {'MultiPolygon', 'Polygon'},
        "bbox_filter": None,
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    18: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": None,
        "bbox_filter": (381932, 6742442, 473394, 6832996),
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    19: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": None,
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": {}
    },
    20: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": None,
        "bbox_filter": {(-10, -10, 10, 10), (381932, 6742442, 473394, 6832996)},
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    21: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": 'Point',
        "bbox_filter": (381932, 6742442, 473394, 6832996),
        "return_value": {}
    },
    22: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": 'MultiPolygon',
        "bbox_filter":  (381932, 6742442, 473394, 6832996),
        "return_value": {}
    },
    23: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (381932, 6742442, 473394, 6832996),
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    24: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": {}
    },
    25: {
        "feature": feature_dpt_data_and_geometry_a,
        "geometry_type_filter": {'MultiPolygon', 'Polygon'},
        "bbox_filter": {(-10, -10, 10, 10), (381932, 6742442, 473394, 6832996)},
        "return_value": feature_dpt_geometry_only_a['geometry']
    },
    26: {
        "feature": feature_geometry_only_collection,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "bbox": False,
        "return_value": feature_geometry_only_collection['geometry'],
    },
    27: {
        "feature": feature_geometry_only_collection,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "bbox": True,
        "return_value": {'type': 'GeometryCollection', 'geometries': [
            {'type': 'Point', 'coordinates': [-115.81, 37.24], 'bbox': (-115.81, 37.24, -115.81, 37.24)},
            {'type': 'LineString', 'coordinates': [[8.919, 44.4074], [8.923, 44.4075]],
             'bbox': (8.919, 44.4074, 8.923, 44.4075)}, {'type': 'Polygon', 'coordinates': [
                [[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]],
                                                         'bbox': (-120.43, -20.28, 23.194, 57.322)},
            {'type': 'MultiPoint', 'coordinates': [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]],
             'bbox': (-157.97, 19.61, -155.52, 21.46)}, {'type': 'MultiLineString',
                                                         'coordinates': [[[3.75, 9.25], [-130.95, 1.52]],
                                                                         [[23.15, -34.25], [-1.35, -4.65],
                                                                          [3.45, 77.95]]],
                                                         'bbox': (-130.95, -34.25, 23.15, 77.95)},
            {'type': 'MultiPolygon', 'coordinates': [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]], [
                [[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]],
             'bbox': (-130.91, -34.29, 35.12, 77.91)}], 'bbox': (-157.97, -34.29, 35.12, 77.95)}
    },
    28: {
        "feature": feature_geometry_only_collection_with_empty_geometries,
        "geometry_type_filter": None,
        "bbox_filter": None,
        "bbox": True,
        "return_value": {'type': 'GeometryCollection', 'geometries': [{'type': 'Point', 'coordinates': []},
                                                                      {'type': 'LineString',
                                                                       'coordinates': [[8.919, 44.4074],
                                                                                       [8.923, 44.4075]],
                                                                       'bbox': (8.919, 44.4074, 8.923, 44.4075)},
                                                                      {'type': 'Polygon', 'coordinates': [
                                                                          [[2.38, 57.322], [23.194, -20.28],
                                                                           [-120.43, 19.15], [2.38, 57.322]],
                                                                          [[-5.21, 23.51], [15.21, -10.81],
                                                                           [-20.51, 1.51], [-5.21, 23.51]]],
                                                                       'bbox': (-120.43, -20.28, 23.194, 57.322)},
                                                                      {'type': 'MultiPoint', 'coordinates': []},
                                                                      {'type': 'MultiLineString',
                                                                       'coordinates': [[[3.75, 9.25], [-130.95, 1.52]],
                                                                                       [[23.15, -34.25], [-1.35, -4.65],
                                                                                        [3.45, 77.95]]],
                                                                       'bbox': (-130.95, -34.25, 23.15, 77.95)},
                                                                      {'type': 'MultiPolygon', 'coordinates': []}],
                         'bbox': (-130.95, -34.25, 23.194, 77.95)}
    }

}

feature_filter_attributes_parameters = {
    0: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": None,
        "return_value": {"CODE_DEPT": "53", "NOM_DEPT": "MAYENNE"}
    },
    1: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": 'CODE_DEPT',
        "return_value": {"CODE_DEPT": "53"}
    },
    2: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": ['CODE_DEPT'],
        "return_value": {"CODE_DEPT": "53"}
    },
    3: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": ['foo'],
        "return_value": {}
    },
    4: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": ['foo', "NOM_DEPT"],
        "return_value": {"NOM_DEPT": "MAYENNE"}
    },
    5: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": None,
        "return_value": {"CODE_DEPT": "53", "NOM_DEPT": "MAYENNE"}
    },
    6: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": 'CODE_DEPT',
        "return_value": {"CODE_DEPT": "53"}
    },
    7: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['CODE_DEPT'],
        "return_value": {"CODE_DEPT": "53"}
    },
    8: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo'],
        "return_value": {}
    },
    9: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo', "NOM_DEPT"],
        "return_value": {"NOM_DEPT": "MAYENNE"}
    },
    10: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": ['foo', "NOM_DEPT"],
        "return_value": {}
    }
}

feature_filter_parameters = {
    0: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": ['CODE_DEPT', 'NOM_DEPT'],
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": feature_dpt_data_only_a
    },
    1: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": ('NOM_DEPT',),
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": {"attributes": {"NOM_DEPT": "MAYENNE"}}
    },
    2: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": None,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": None,
        "return_value": None
    },
    3: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": 'foo',
        "geometry_type_filter": 'Polygon',
        "bbox_filter": None,
        "return_value": None
    },
    4: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": ('NOM_DEPT', 'foo'),
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": {"attributes": {"NOM_DEPT": "MAYENNE"}}
    },
    5: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": None,
        "geometry_type_filter": None,
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": None
    },
    6: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": ('NOM_DEPT',),
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": None
    },
    7: {
        "feature": feature_dpt_data_only_a,
        "field_name_filter": ('NOM_DEPT',),
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": None
    },
    8: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": None,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": None,
        "return_value": feature_dpt_geometry_only_a
    },
    9: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": None,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (382900, 6743400, 474400, 6834000),
        "return_value": feature_dpt_geometry_only_a
    },
    10: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": None,
        "geometry_type_filter": 'Point',
        "bbox_filter": (382900, 6743400, 474400, 6834000),
        "return_value": None
    },
    11: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": None,
        "geometry_type_filter": 'MultiPolygon',
        "bbox_filter": (382900, 6743400, 474400, 6834000),
        "return_value": None
    },
    12: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": None,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": None
    },
    13: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": None,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": None,
    },
    14: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": 'foo',
        "geometry_type_filter": 'Polygon',
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": None
    },
    15: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": None,
        "geometry_type_filter": None,
        "bbox_filter": [(-10, -10, 10, 10), (382900, 6743400, 474400, 6834000)],
        "return_value": feature_dpt_geometry_only_a
    },
    16: {
        "feature": feature_dpt_geometry_only_a,
        "field_name_filter": 'foo',
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": feature_dpt_geometry_only_a
    },
    17: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo', 'bar'],
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": {"geometry": feature_dpt_data_and_geometry_a['geometry']}
    },
    18: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo', 'bar', 'NOM_DEPT'],
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": {
            "attributes": {'NOM_DEPT': feature_dpt_data_and_geometry_a['attributes']['NOM_DEPT']},
            "geometry": feature_dpt_data_and_geometry_a['geometry']
        }
    },
    19: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo', 'bar', 'NOM_DEPT'],
        "geometry_type_filter": 'Polygon',
        "bbox_filter": None,
        "return_value": {
            "attributes": {'NOM_DEPT': feature_dpt_data_and_geometry_a['attributes']['NOM_DEPT']},
            "geometry": feature_dpt_data_and_geometry_a['geometry']
        }
    },
    20: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo', 'bar', 'NOM_DEPT'],
        "geometry_type_filter": 'LineString',
        "bbox_filter": None,
        "return_value": None
    },
    21: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo', 'bar', 'NOM_DEPT'],
        "geometry_type_filter": None,
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": None
    },
    22: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo', 'bar', 'NOM_DEPT'],
        "geometry_type_filter": None,
        "bbox_filter": (-10, -10, 10, 10),
        "return_value": None
    },
    23: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": None,
        "geometry_type_filter": "MultiPolygon",
        "bbox_filter": None,
        "return_value": None
    },
    24: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": 'foo',
        "geometry_type_filter": None,
        "bbox_filter": None,
        "return_value": {"geometry": feature_dpt_data_and_geometry_a['geometry']}
    },
    25: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": None,
        "geometry_type_filter": 'Polygon',
        "bbox_filter": [(-10, -10, 10, 10), (382900, 6743400, 474400, 6834000)],
        "return_value": feature_dpt_data_and_geometry_a
    },
    26: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": 'foo',
        "geometry_type_filter": 'Polygon',
        "bbox_filter": [(-10, -10, 10, 10), (382900, 6743400, 474400, 6834000)],
        "return_value": {'geometry': feature_dpt_data_and_geometry_a['geometry']}
    },
    27: {
        "feature": feature_dpt_data_and_geometry_a,
        "field_name_filter": ['foo', 'NOM_DEPT'],
        "geometry_type_filter": 'Polygon',
        "bbox_filter": [(-10, -10, 10, 10), (382900, 6743400, 474400, 6834000)],
        "return_value": {"attributes": {'NOM_DEPT': feature_dpt_data_and_geometry_a['attributes']['NOM_DEPT']},
                         'geometry': feature_dpt_data_and_geometry_a['geometry']}
    },
}


def test_all():
    # feature_filter_geometry
    print(test_function(feature_filter_geometry, feature_filter_geometry_parameters))

    # feature_filter_attributes
    print(test_function(feature_filter_attributes, feature_filter_attributes_parameters))

    # feature_filter
    print(test_function(feature_filter, feature_filter_parameters))


if __name__ == '__main__':
    test_all()
