from tests.test_all import test_function
from geoformat_lib.geoprocessing.geoparameters.bbox import bbox_union, extent_bbox, point_bbox_position

extent_bbox_parameters = {
    0: {
        'bbox': (-1, -1, 1, 1),
        'extent': 10,
        'return_value': (-11, -11, 11, 11)
    },
    1: {
        'bbox': (-11, -11, 11, 11),
        'extent': -1,
        'return_value': (-10, -10, 10, 10)
    },
    2: {
        'bbox': (),
        'extent': 1,
        'return_value': (-1, -1, 1, 1)
    }
}


bbox_union_parameters = {
    0: {
        'bbox_a': (-10, -10, 0, 0),
        'bbox_b': (0, 0, 10, 10),
        'return_value': (-10, -10, 10, 10)
    },
    1: {
        'bbox_a': (-10, 0, 0, 10),
        'bbox_b': (0, -10, 10, 0),
        'return_value': (-10, -10, 10, 10)
    },
    2: {
        'bbox_a': (-1, -1, 1, 1),
        'bbox_b': (0, 0, 1, 1),
        'return_value': (-1, -1, 1, 1)
    },
    3: {
        'bbox_a': (-1, -1, 1, 1),
        'bbox_b': (-1, -1, 0, 0),
        'return_value': (-1, -1, 1, 1)
    },
    4: {
        'bbox_a': (-1, -1, 1, 1),
        'bbox_b': (-2, 1, 5, 2),
        'return_value': (-2, -1, 5, 2)
    },
    5: {
        'bbox_a': (-1, -1, 1, 1),
        'bbox_b': (2, -10, 10, -3),
        'return_value': (-1, -10, 10, 1)
    },
    6: {
        'bbox_a': (2, -10, 10, -3),
        'bbox_b': (-1, -1, 1, 1),
        'return_value': (-1, -10, 10, 1)
    },
    7: {
        'bbox_a': (),
        'bbox_b': (-1, -1, 1, 1),
        'return_value': (-1, -1, 1, 1)
    },
    8: {
        'bbox_a':  (2, -10, 10, -3),
        'bbox_b': (),
        'return_value': (2, -10, 10, -3)
    },
    9: {
        'bbox_a':  (),
        'bbox_b': (),
        'return_value': ()
    }
}

point_bbox_position_parameters = {
    0: {
        "point": (-10, 10),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Interior', None)
    },
    1: {
        "point": (-10, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Interior', None)
    },
    2: {
        "point": (10, 5),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Interior', None)
    },
    3: {
        "point": (0, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Interior', None)
    },
    4: {
        "point": (-11, 11),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Exterior', None)
    },
    5: {
        "point": (0, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Exterior', None)
    },
    6: {
        "point": (0, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Exterior', None)
    },
    7: {
        "point": (0, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Exterior', None)
    },
    8: {
        "point": (0, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Exterior', None)
    },
    9: {
        "point": (0, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Exterior', None)
    },
    10: {
        "point": (0, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Exterior', None)
    },
    11: {
        "point": (0, 0),
        "bbox": (-10, -10, 10, 10),
        "return_value":  ('Exterior', None)
    },
}

# bbox_extent
print(test_function(extent_bbox, extent_bbox_parameters))

# bbox_union
print(test_function(bbox_union, bbox_union_parameters))

# point_bbox_position
print(test_function(point_bbox_position, point_bbox_position_parameters))