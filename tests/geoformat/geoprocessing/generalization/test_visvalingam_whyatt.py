from test_all import test_function
from geoformat.geoprocessing.generalization.visvalingam_whyatt import (
    visvalingam_whyatt,
    visvalingam_whyatt_2,
    visvalingam_whyatt_3
)

visvalingam_whyatt_parameters = {
    0: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 0.59,
        'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [7, 1.5], [8, 3.2]]
    },
    1: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 1.01,
        'return_value': [[1, 3], [3, 1], [5, 2.2], [7, 1.5], [8, 3.2]]
    },
    2: { # test triangle before
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [1.5, 5]]
    },
    3: {# test triangle after
        'coordinate_list': [[1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]],
        'tolerance': 7.3,
        'return_value': [[1.5, 5], [1, 3.5]]
    },
    4: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [4, 0]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [4, 0]]
    },
    5: {
        'coordinate_list': [[4, 0], [1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]],
        'tolerance': 7.3,
        'return_value': [[4, 0], [1, 3.5]]
    },
    6: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [4, 0], [0, 0]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [0, 0]]
    },
    7: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [0.5, 7.5], [0, 0]],
        'tolerance': 7.1,
        'return_value': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [0, 0]]
    },
}

visvalingam_whyatt_parameters_2 = {
    0: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 0.59,
        'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [7, 1.5], [8, 3.2]]
    },
    -1: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5]],
        'tolerance': 0.59,
        'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [7, 1.5]]
    },
    1: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 1.01,
        'return_value': [[1, 3], [3, 1], [5, 2.2], [7, 1.5], [8, 3.2]]
    },
    2: { # test triangle before
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [1.5, 5]]
    },
    3: {# test triangle after
        'coordinate_list': [[1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]],
        'tolerance': 7.3,
        'return_value': [[1.5, 5], [1, 3.5]]
    },
    4: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [4, 0]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [4, 0]]
    },
    5: {
        'coordinate_list': [[4, 0], [1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]],
        'tolerance': 7.3,
        'return_value': [[4, 0], [1, 3.5]]
    },
    6: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [4, 0], [0, 0]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [0, 0]]
    },
    7: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [0.5, 7.5], [0, 0]],
        'tolerance': 7.1,
        'return_value': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [0, 0]]
    },
}

visvalingam_whyatt_parameters_3 = {
    0: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 0.59,
        'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [7, 1.5], [8, 3.2]]
    },
    -1: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5]],
        'tolerance': 0.59,
        'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [7, 1.5]]
    },
    1: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 1.01,
        'return_value': [[1, 3], [3, 1], [5, 2.2], [7, 1.5], [8, 3.2]]
    },
    2: { # test triangle before
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [1.5, 5]]
    },
    3: {# test triangle after
        'coordinate_list': [[1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]],
        'tolerance': 7.3,
        'return_value': [[1.5, 5], [1, 3.5]]
    },
    4: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [4, 0]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [4, 0]]
    },
    5: {
        'coordinate_list': [[4, 0], [1.5, 5], [5, 4.5], [4, 0.5], [1, 3.5]],
        'tolerance': 7.3,
        'return_value': [[4, 0], [1, 3.5]]
    },
    6: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [4, 0], [0, 0]],
        'tolerance': 7.3,
        'return_value': [[1, 3.5], [0, 0]]
    },
    7: {
        'coordinate_list': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [0.5, 7.5], [0, 0]],
        'tolerance': 7.1,
        'return_value': [[1, 3.5], [4, 0.5], [5, 4.5], [1.5, 5], [0, 0]]
    },
}


def test_all():

    # visvalingam
    print(test_function(visvalingam_whyatt, visvalingam_whyatt_parameters))

    # visvalingam 2
    print(test_function(visvalingam_whyatt_2, visvalingam_whyatt_parameters_2))

    # visvalingam 3
    print(test_function(visvalingam_whyatt_3, visvalingam_whyatt_parameters_3))


if __name__ == '__main__':
    # test_all()
    iteration = 10000
    import time
    for key, parameters in visvalingam_whyatt_parameters.items():
        del parameters['return_value']

    for key, parameters in visvalingam_whyatt_parameters_2.items():
        del parameters['return_value']

    for key, parameters in visvalingam_whyatt_parameters_3.items():
        del parameters['return_value']

    now_1 = time.time()
    for i in range(iteration):
        # visvalingam
        for key, parameters in visvalingam_whyatt_parameters.items():
            visvalingam_whyatt(**parameters)
    print(time.time()-now_1)
    now_2 = time.time()
    for j in range(iteration):
        # visvalingam 2
        for key, parameters in visvalingam_whyatt_parameters_2.items():
            visvalingam_whyatt_2(**parameters)
    print(time.time()-now_2)

    now_3 = time.time()
    for k in range(iteration):
        # visvalingam 3
        for key, parameters in visvalingam_whyatt_parameters_3.items():
            visvalingam_whyatt_3(**parameters)
    print(time.time()-now_3)