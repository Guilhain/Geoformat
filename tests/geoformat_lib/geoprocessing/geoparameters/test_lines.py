import geoformat
from tests.test_all import test_function


line_parameters_parameters = {
    0: {
        'segment': ([645285, 6779558], [647006, 6779454]),
        'return_value': {'slope': -0.06042998256827426, 'intercept': 6818552.5613015685}
    },
    1: {
        'segment': ((10, 10), (100, 20)),
        'return_value': {'slope': 0.1111111111111111, 'intercept': 8.88888888888889}
    },
    2: {
        'segment': ((0, 1), (9, 4)),
        'return_value': {'slope': 1/3, 'intercept': 1.}
    },
    3: {
        'segment': ((-5, 0), (5, 0)),
        'return_value': {'slope': 0.0, 'intercept': 0.0}
    },
    4: {
        'segment': ((0, -5), (0, 5)),
        'return_value': {'slope': 'VERTICAL', 'intercept': 0.0}
    }
}


perpendicular_line_parameters_at_point_parameters = {
    0: {
        'line_parameters':{'slope': 1/3, 'intercept': 1.},
        'point': (3, 2),
        'return_value': {'slope': -3.0, 'intercept': 11.0}
    },
    1: {
        'line_parameters': {'slope': 0.0, 'intercept': 0.0},
        'point': (0, 0),
        'return_value': {'slope': 'VERTICAL', 'intercept': 0.}
    },
    2:  {
        'line_parameters':  {'slope': 'VERTICAL', 'intercept': 5},
        'point': (0, 0),
        'return_value': {'slope': 0., 'intercept': 0.}
    }

}

# line_parameters
print(test_function(geoformat.line_parameters, line_parameters_parameters))

# perpendicular_line_parameters_at_point
print(test_function(geoformat.perpendicular_line_parameters_at_point, perpendicular_line_parameters_at_point_parameters))