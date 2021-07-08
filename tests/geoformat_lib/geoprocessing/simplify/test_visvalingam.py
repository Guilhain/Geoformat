from tests.test_all import test_function
from geoformat_lib.geoprocessing.simplify.visvalingam import visvalingam

from tests.data.coordinates import (
    point_coordinates,
    linestring_coordinates,
    polygon_coordinates
)


visvalingam_parameters = {
    # 0: {
    #     'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
    #     'tolerance': 0.4,
    #     'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [7, 1.5], [8, 3.2]]
    # },
    1: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 1.2,
        'return_value': None
    },
    # 2: {
    #     'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
    #     'tolerance': 0.3,
    #     'return_value': None
    # },
    # 3: {
    #     'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
    #     'tolerance': 1.5,
    #     'return_value': None
    # },
    # 4: {
    #     'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
    #     'tolerance': 2.5,
    #     'return_value': None
    # },
    # 5: {
    #     'coordinate_list': [],
    #     'tolerance': 2.5,
    #     'return_value': None
    # },
    # 6: {
    #     'coordinate_list': point_coordinates,
    #     'tolerance': 2.5,
    #     'return_value': None
    # },
    # 7: {
    #     'coordinate_list': linestring_coordinates,
    #     'tolerance': 2.5,
    #     'return_value': None
    # },
    # 8: {
    #     'coordinate_list': [[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
    #     'tolerance': 0,
    #     'return_value': [[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]]
    # },
}


def test_all():

    # visvalingam
    print(test_function(visvalingam, visvalingam_parameters))

if __name__ == '__main__':
    test_all()

