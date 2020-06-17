from geoformat_lib.geoprocessing.geoparameters.boundaries import ccw_or_cw_boundary

from tests.test_all import test_function

ccw_or_cw_boundary_parameters = {
    0: {
        "ring_coordinates": [[-1, 1], [1, 1], [1, -1], [-1, -1]],  # convex boundary
        "return_value": 'CW'
    },
    1: {
        "ring_coordinates": [[-1, -1], [1, -1], [1, 1], [-1, 1]],  # reverse convex boundary
        "return_value": 'CCW'
    },
    2: {
        "ring_coordinates": [[-1, -1], [0, 0], [1, -1], [1, 1], [-1, 1]],  # concave boundary
        "return_value": 'CCW'
    },
    3: {
        "ring_coordinates": [[-1, 1], [1, 1], [1, -1], [0, 0], [-1, -1]],  # reverse concave boundary
        "return_value": 'CW'
    }
}

print(test_function(ccw_or_cw_boundary, ccw_or_cw_boundary_parameters))
