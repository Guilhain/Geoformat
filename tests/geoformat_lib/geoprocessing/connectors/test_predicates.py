import geoformat
from tests.test_all import test_function

point_intersects_point_parameters = {
    0: {
        'point_a': (10, 10),
        'point_b': (10, 10),
        'return_value': True
    },
    1: {
        'point_a': (-5, 5),
        'point_b': (5, -5),
        'return_value': False
    },
}

point_intersects_segment_parameters = {
    0: {
        'point': (0, 0),
        'segment': ((-10, -10), (10, 10)),
        'return_value': True
    },
    1: {
        'point': (10, 10),
        'segment': ((-10, -10), (10, 10)),
        'return_value': True
    },
    2: {
        'point': (-10, -10),
        'segment': ((-10, -10), (10, 10)),
        'return_value': True
    },
    3: {
        'point': (-11, -11),
        'segment': ((-10, -10), (10, 10)),
        'return_value': False
    },
}

point_intersects_bbox_parameters = {
    0: {
        'point': (0, 0),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    1: {
        'point': (-10, -10),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    2: {
        'point': (-10, 10),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    3: {
        'point': (10, 10),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    4: {
        'point': (10, -10),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    5: {
        'point': (-10, 0),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    6: {
        'point': (0, 10),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    7: {
        'point': (10, 0),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    8: {
        'point': (0, -10),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    9: {
        'point': (-10, -20),
        'bbox': (-10, -10, 10, 10),
        'return_value': False
    }
}

segment_intersects_segment_parameters = {
    0: {
        'segment_a': ((10, 10), (-10, -10)),
        'segment_b': ((-10, 10), (10, -10)),
        'return_value': True
    },
    1: {
        'segment_a': ((10, 10), (-10, -10)),
        'segment_b': ((0, 10), (20, 10)),
        'return_value': True
    },
    2: {
        'segment_a': ((10, 10), (-10, -10)),
        'segment_b': ((-10, -10), (0, -10)),
        'return_value': True
    },
    3: {
        'segment_a': ((10, 10), (-10, -10)),
        'segment_b': ((10, 10), (20, 20)),
        'return_value': True
    },
    4: {
        'segment_a': ((10, 10), (-10, -10)),
        'segment_b': ((-10, -10), (-20, -20)),
        'return_value': True
    },
    5: {
        'segment_a': ((10, 10), (-10, -10)),
        'segment_b': ((3, 0), (5, -2)),
        'return_value': False
    },
}

segment_intersects_bbox_parameters = {
    0: {
        'segment': ((-2, 0), (2, 0)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    1: {
        'segment': ((-5, -10), (5, -10)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    2: {
        'segment': ((-10, -20), (-10, 20)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    3: {
        'segment': ((5, 10), (-20, 10)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    4: {
        'segment': ((10, 5), (10, 30)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    5: {
        'segment': ((-9, 11), (-11, 9)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    6: {
        'segment': ((-10, -10), (-20, -10)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    7: {
        'segment': ((11, -9), (9, 11)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    8: {
        'segment': ((10, 30), (10, 10)),
        'bbox': (-10, -10, 10, 10),
        'return_value': True
    },
    9: {
        'segment': ((20, 5), (30, 5)),
        'bbox': (-10, -10, 10, 10),
        'return_value': False
    },
}

bbox_intersects_bbox_parameters = {
    0: {
        'bbox_a': (-10, -10, 10, 10),
        'bbox_b': (-10, -10, 10, 10),
        'return_value': True
    },
    1: {
        'bbox_a': (-10, -10, 10, 10),
        'bbox_b': (-20, -20, 0, 0),
        'return_value': True
    },
    2: {
        'bbox_a': (-10, -10, 10, 10),
        'bbox_b': (-20, -20, 0, 0),
        'return_value': True
    },
    3: {
        'bbox_a': (-10, -10, 10, 10),
        'bbox_b': (-30, -30, -10, 0),
        'return_value': True
    },
    4: {
        'bbox_a': (-10, -10, 10, 10),
        'bbox_b': (11, 11, 40, 40),
        'return_value': False
    }
}

ccw_or_cw_segments_parameters = {
    0: {
        'segment_a': ((-5, -5), (5, 5)),
        'segment_b':  ((5, 5), (-1, 2)),
        'return_value': 'CCW'
    },
    1: {
        'segment_a': ((-5, -5), (5, 5)),
        'segment_b': ((5, 5), (5, -5)),
        'return_value': 'CW'
    },
    2: {
        'segment_a': ((-5, -5), (5, 5)),
        'segment_b': ((5, 5), (10, 10)),
        'return_value': 'NEITHER'
    },
    3: {
        'segment_a': ((-5, -5), (5, 5)),
        'segment_b': ((4, 4), (10, 10)),
        'return_value': None
    },
    4: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': ((-5, -5), (-1, 2)),
        'return_value': 'CW'
    },
    5: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': ((-5, -5), (5, -5)),
        'return_value': 'CCW'
    },
    6: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': ((-5, -5), (10, 10)),
        'return_value': 'NEITHER'
    },
    7: {
        'segment_a':  ((5, 5), (-5, -5)),
        'segment_b':  ((-4, -4), (10, 10)),
        'return_value': None
    },
}

point_position_segment_parameters = {
    0: {
        'segment': ((-5, -5), (5, 5)),
        'point':  (-1, 2),
        'return_value': 'LEFT'
    },
    1: {
        'segment': ((-5, -5), (5, 5)),
        'point':  (5, -5),
        'return_value': 'RIGHT'
    },
    2: {
        'segment': ((-5, -5), (5, 5)),
        'point': (10, 10),
        'return_value': 'NEITHER'
    },
    3: {
        'segment': ((-5, -5), (5, 5)),
        'point': (0, 0),
        'return_value': 'ON'
    },
    4: {
        'segment': ((5, 5), (-5, -5)),
        'point': (-1, 2),
        'return_value': 'RIGHT'
    },
    5: {
        'segment': ((5, 5), (-5, -5)),
        'point': (5, -5),
        'return_value': 'LEFT'
    },
    6: {
        'segment': ((5, 5), (-5, -5)),
        'point': (10, 10),
        'return_value': 'NEITHER'
    },
    7: {
        'segment': ((5, 5), (-5, -5)),
        'point': (0, 0),
        'return_value': 'ON'
    }
}


# point_intersects_point_parameters
print(test_function(geoformat.point_intersects_point, point_intersects_point_parameters))

# point_intersects_segment_parameters
print(test_function(geoformat.point_intersects_segment, point_intersects_segment_parameters))

# point_intersects_bbox_parameters
print(test_function(geoformat.point_intersects_bbox, point_intersects_bbox_parameters))

# segment_intersects_segment_parameters
print(test_function(geoformat.segment_intersects_segment, segment_intersects_segment_parameters))

# segment_intersects_bbox
print(test_function(geoformat.segment_intersects_bbox, segment_intersects_bbox_parameters))

# bbox_intersects_bbox
print(test_function(geoformat.bbox_intersects_bbox, bbox_intersects_bbox_parameters))

# ccw_or_cw_segments
print(test_function(geoformat.ccw_or_cw_segments, ccw_or_cw_segments_parameters))

# point_position_segment
print(test_function(geoformat.point_position_segment, point_position_segment_parameters))



bbox = (-61500.0, 5597250.0, -61450.0, 5597300.0)
segment = ([-62136.394556539126, 5596571.563702659], [-60626.17017134098, 5597872.545653571])
geolayer = {'metadata': {
                            'name': 'test',
                            'geometry_ref': {'type': 'Geometry'},
                            'fields': {'type': {'type': 4, 'width':50, 'precision': 0}}
                        },
            'features': {}
}

geolayer['features'][0] = {'attributes': {'type': 'bbox'}, 'geometry': {'type': 'Polygon', 'coordinates': geoformat.bbox_to_polygon_coordinates(bbox)}}
geolayer['features'][1] = {'attributes': {'type': 'segment'}, 'geometry': {'type': 'linestring', 'coordinates': segment}}
geoformat.geolayer_to_ogr_layer(geolayer, '/home/guilhain/PycharmProjects/Geoformat/data/', 'geojson')
print(geoformat.segment_intersects_bbox(segment, bbox))