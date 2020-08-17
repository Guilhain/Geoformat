from geoformat_lib.geoprocessing.measure.length import (
    segment_length,
    geometry_length
)

from tests.data.geometries import (
    POINT,
    POINT_EMPTY,
    LINESTRING,
    LINESTRING_EMPTY,
    POLYGON,
    POLYGON_EMPTY,
    MULTIPOINT,
    MULTIPOINT_EMPTY,
    MULTILINESTRING,
    MULTILINESTRING_EMPTY,
    MULTIPOLYGON,
    MULTIPOLYGON_EMPTY,
    GEOMETRYCOLLECTION,
    GEOMETRYCOLLECTION_EMPTY
)

from tests.data.segments import (
    segment_a,
    segment_b,
    segment_c,
    segment_d,
    segment_e,
    segment_f,
    segment_g,
    segment_h,
    segment_i
)
from tests.test_all import test_function


segment_length_parameters = {
    0: {
        'segment': segment_a,
        'distance_type': 'EUCLIDEAN',
        'return_value': 1.
    },
    1: {
        'segment': segment_b,
        'distance_type': 'EUCLIDEAN',
        'return_value': 1.
    },
    2: {
        'segment': segment_c,
        'distance_type': 'EUCLIDEAN',
        'return_value': 1.
    },
    3: {
        'segment': segment_d,
        'distance_type': 'EUCLIDEAN',
        'return_value': 1.
    },
    4: {
        'segment': segment_e,
        'distance_type': 'EUCLIDEAN',
        'return_value': 2.8284271247461903
    },
    5: {
        'segment': segment_f,
        'distance_type': 'EUCLIDEAN',
        'return_value': 2.8284271247461903
    },
    6: {
        'segment': segment_g,
        'distance_type': 'EUCLIDEAN',
        'return_value': 2.8284271247461903
    },
    7: {
        'segment': segment_h,
        'distance_type': 'EUCLIDEAN',
        'return_value': 2.
    },
    8: {
        'segment': segment_i,
        'distance_type': 'EUCLIDEAN',
        'return_value': 2.
    }
}


geometry_length_parameters = {
    0: {
        "geometry": POINT,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0,
    },
    2: {
        "geometry": POINT_EMPTY,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0,
    },
    3: {
        "geometry": LINESTRING,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0.004001249804747976
    },
    4: {
        "geometry": LINESTRING_EMPTY,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0
    },
    5: {
        "geometry": POLYGON,
        "distance_type": 'EUCLIDEAN',
        "return_value": 462.40615942416747
    },
    6: {
        "geometry": POLYGON_EMPTY,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0,
    },
    7: {
        "geometry": MULTIPOINT,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0
    },
    8: {
        "geometry": MULTIPOINT_EMPTY,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0
    },
    9: {
        "geometry": MULTILINESTRING,
        "distance_type": 'EUCLIDEAN',
        "return_value": 256.0850483743341
    },
    10: {
        "geometry": MULTILINESTRING_EMPTY,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0
    },
    11: {
        "geometry": MULTIPOLYGON,
        "distance_type": 'EUCLIDEAN',
        "return_value": 620.7613322414908
    },
    12: {
        "geometry": MULTIPOLYGON_EMPTY,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0
    },
    13: {
        "geometry": GEOMETRYCOLLECTION,
        "distance_type": 'EUCLIDEAN',
        "return_value": 1339.256541289797
    },
    14: {
        "geometry": GEOMETRYCOLLECTION_EMPTY,
        "distance_type": 'EUCLIDEAN',
        "return_value": 0
    },
}


# segment length
print(test_function(segment_length, segment_length_parameters))

# geometry length
print(test_function(geometry_length, geometry_length_parameters))
