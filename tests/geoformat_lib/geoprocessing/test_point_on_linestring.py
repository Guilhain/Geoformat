from geoformat_lib.geoprocessing.point_on_linestring import (
    point_on_segment_range,
    points_on_linestring_distance
)

from tests.test_all import test_function

point_on_segment_range_parameters = {
    0: {
        "segment": ((-10, 0), (10, 0)),
        "step_distance": 5,
        "offset_distance": None,
        "return_value": ((-5, 0), (0, 0), (5, 0))
    },
    1: {
        "segment": ((0, -10), (0, 10)),
        "step_distance": 5,
        "offset_distance": None,
        "return_value": ((0, -5), (0, 0), (0, 5))
    },
    2: {
        "segment": ((10, 0), (-10, 0)),
        "step_distance": 5,
        "offset_distance": None,
        "return_value": ((5, 0), (0, 0), (-5, 0))
    },
    3: {
        "segment": ((0, 10), (0, -10)),
        "step_distance": 5,
        "offset_distance": None,
        "return_value": ((0, 5), (0, 0), (0, -5))
    },
    4: {
        "segment": ((-10, 0), (10, 0)),
        "step_distance": 5,
        "offset_distance": 1,
        "return_value": ((-5., 1.), (0., 1.), (5., 1.))
    },
    5: {
        "segment": ((0, -10), (0, 10)),
        "step_distance": 5,
        "offset_distance": -1,
        "return_value": ((-1., -5), (-1., 0), (-1., 5))
    },
}

points_on_linestring_distance_parameters = {
    0: {

    }
}

def test_all():

    # point_on_segment_range
    print(test_function(point_on_segment_range, point_on_segment_range_parameters))

    # # points_on_linestring_distance
    # print(test_function(points_on_linestring_distance, points_on_linestring_distance_parameters))

if __name__ == '__main__':
    test_all()