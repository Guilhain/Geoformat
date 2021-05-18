from tests.test_all import test_function
from geoformat_lib.geoprocessing.simplify.ramer_douglas_peucker import ramer_douglas_peucker

ramer_douglas_peucker_parameters = {
    0: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 0.1,
        'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]]
    },
    1: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 0.2,
        'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [6, 2.1], [7, 1.5], [8, 3.2]],
    },
    2: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 0.3,
        'return_value': [[1, 3], [3, 1], [4, 2.1], [6, 2.1], [7, 1.5], [8, 3.2]]
    },
    3: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 1.5,
        'return_value': [[1, 3], [3, 1], [8, 3.2]]
    },
    4: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 2.5,
        'return_value': [[1, 3], [8, 3.2]]
    },
    5: {
        'coordinate_list': [],
        'tolerance': 2.5,
        'return_value': []
    }
}


def test_all():
    # ramer_douglas_peucker
    print(test_function(ramer_douglas_peucker, ramer_douglas_peucker_parameters))


if __name__ == '__main__':
    test_all()

