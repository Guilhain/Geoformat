import geoformat

from tests.data.geometries import \
    POINT,\
    MULTIPOINT, \
    LINESTRING,\
    MULTILINESTRING,\
    POLYGON, \
    MULTIPOLYGON,\
    GEOMETRYCOLLECTION

from tests.test_all import print_errors

coordinates_to_point_parameters = {
    0: {
        'geometry': POINT,
        'return_values_set': {(-115.81, 37.24)},
        'return_nb_coordinates': 1
    },
    1: {
        'geometry': MULTIPOINT,
        'return_values_set': {(-156.22, 20.74), (-157.97, 21.46), (-155.52, 19.61)},
        'return_nb_coordinates': 3
    },
    2: {
        'geometry': LINESTRING,
        'return_values_set': {(8.919, 44.4074), (8.923, 44.4075)},
        'return_nb_coordinates': 2,
    },
    3: {
        'geometry': MULTILINESTRING,
        'return_values_set': {(-1.35, -4.65), (-130.95, 1.52), (23.15, -34.25), (3.45, 77.95), (3.75, 9.25)},
        'return_nb_coordinates': 5
    },
    4: {
        'geometry': POLYGON,
        'return_values_set': {(-5.21, 23.51), (15.21, -10.81), (-20.51, 1.51), (-120.43, 19.15), (2.38, 57.322), (23.194, -20.28)},
        'return_nb_coordinates': 8
    },
    5: {
        'geometry': MULTIPOLYGON,
        'return_values_set': {(-1.31, -4.61), (-130.91, 1.52), (23.18, -34.29), (3.41, 77.91), (35.12, 72.234), (3.78, 9.28)},
        'return_nb_coordinates': 8
    },
    6: {
        'geometry': GEOMETRYCOLLECTION,
        'return_values_set': {(8.923, 44.4075), (8.919, 44.4074), (3.45, 77.95), (3.41, 77.91), (-115.81, 37.24), (-120.43, 19.15), (-1.35, -4.65), (-5.21, 23.51), (-130.95, 1.52), (-130.91, 1.52), (-1.31, -4.61), (-156.22, 20.74), (35.12, 72.234), (3.75, 9.25), (3.78, 9.28), (2.38, 57.322), (15.21, -10.81), (23.15, -34.25), (-20.51, 1.51), (23.18, -34.29), (-155.52, 19.61), (-157.97, 21.46), (23.194, -20.28)},
        'return_nb_coordinates': 27
    }
}

coordinates_to_bbox_parameters = {
    0: {
        'geometry': POINT,
        'return_value': (-115.81, 37.24, -115.81, 37.24),
    },
    1: {
        'geometry': MULTIPOINT,
        'return_value': (-157.97, 19.61, -155.52, 21.46)
    },
    2: {
        'geometry': LINESTRING,
        'return_value': (8.919, 44.4074, 8.923, 44.4075),
    },
    3: {
        'geometry': MULTILINESTRING,
        'return_value': (-130.95, -34.25, 23.15, 77.95),
    },
    4: {
        'geometry': POLYGON,
        'return_value': (-120.43, -20.28, 23.194, 57.322)
    },
    5: {
        'geometry': MULTIPOLYGON,
        'return_value': (-130.91, -34.29, 35.12, 77.91)
    },
    6: {
        'geometry': GEOMETRYCOLLECTION,
        'return_value': (-157.97, -34.29, 35.12, 77.95)
    }
}


def test_coordinates_to_point(parameters):

    geometry = parameters['geometry']
    if geometry['type'].upper() == 'GEOMETRYCOLLECTION':
        coordinates = [geometry['coordinates'] for geometry in geometry['geometries']]
    else:
        coordinates = geometry['coordinates']
    return_values_set = parameters['return_values_set']
    return_nb_coordinates = parameters['return_nb_coordinates']

    result_values_set = set([])
    result_nb_coordinates = 0
    for point in geoformat.coordinates_to_point(coordinates):
        result_values_set.update([tuple(point)])
        result_nb_coordinates += 1

    to_return = []
    if result_values_set != return_values_set:
        to_return.append("ERROR: point returned set must be {return_values_set}".format(return_values_set=return_values_set))
    if result_nb_coordinates != return_nb_coordinates:
        to_return.append("ERROR: number of coordinates points must be {return_nb_coordinates}".format(return_nb_coordinates=return_nb_coordinates))
    return to_return


def test_coordinates_to_bbox(parameters):

    geometry = parameters['geometry']
    if geometry['type'].upper() == 'GEOMETRYCOLLECTION':
        coordinates = [geometry['coordinates'] for geometry in geometry['geometries']]
    else:
        coordinates = geometry['coordinates']

    return_value = parameters['return_value']
    result_value = geoformat.coordinates_to_bbox(coordinates)
    to_return = []
    if result_value != return_value:
        to_return.append("ERROR: bbox must be {return_value}".format(return_value=return_value))
    return to_return


# test_coordinates_to_point
coordinates_to_point_parameters_error = False
for id_parameters, parameters in coordinates_to_point_parameters.items():
    in_error = test_coordinates_to_point(parameters=parameters)
    if print_errors(in_error, id_parameters):
        coordinates_to_point_parameters_error = True

if coordinates_to_point_parameters_error is False:
    print('coordinates_to_point OK')
else:
    print('coordinates_to_point KO')

# coordinates_to_bbox
coordinates_to_bbox_parameters_error = False
for id_parameters, parameters in coordinates_to_bbox_parameters.items():
    in_error = test_coordinates_to_bbox(parameters=parameters)
    if print_errors(in_error, id_parameters) is True:
        coordinates_to_bbox_parameters_error = True

if coordinates_to_bbox_parameters_error is False:
    print('coordinates_to_bbox_parameters_error OK')
else:
    print('coordinates_to_bbox_parameters_error KO')
