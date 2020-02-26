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
        'bbox_b': (20, 20, 0, 0),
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
        'return_value': False
    },
    3: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': ((-5, -5), (-1, 2)),
        'return_value': 'CW'
    },
    4: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': ((-5, -5), (5, -5)),
        'return_value': 'CCW'
    },
    5: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': ((-5, -5), (10, 10)),
        'return_value': False
    },
}

point_position_segment_parameters = {
    0: {
        'segment_a': ((-5, -5), (5, 5)),
        'segment_b':  (-1, 2),
        'return_value': 'LEFT'
    },
    1: {
        'segment_a': ((-5, -5), (5, 5)),
        'segment_b':  (5, -5),
        'return_value': 'RIGHT'
    },
    2: {
        'segment_a': ((-5, -5), (5, 5)),
        'segment_b': (10, 10),
        'return_value': False
    },
    3: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': (-1, 2),
        'return_value': 'RIGHT'
    },
    4: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': (5, -5),
        'return_value': 'LEFT'
    },
    5: {
        'segment_a': ((5, 5), (-5, -5)),
        'segment_b': (10, 10),
        'return_value': False
    },
}

def test_point_intersects_point(parameters):

    point_a = parameters['point_a']
    point_b = parameters['point_b']
    return_value = parameters['return_value']

    result_value = geoformat.point_intersects_point(point_a=point_a, point_b=point_b)
    
    to_return = []
    if result_value != return_value:
        to_return.append('ERROR: return value must be {return_value}'.format(return_value=return_value))
    return to_return
        
        
def test_point_intersects_segment(parameters):
    
    point = parameters['point']
    segment = parameters['segment']
    return_value = parameters['return value']
    
    result_value = geoformat.point_intersects_segment(point, segment)
    
    to_return = []
    if result_value != return_value:
        to_return.append('ERROR: retunr value must be {return_value}'.format(return_value=return_value))
    
    return to_return


def test_point_intersects_bbox(parameters):

    point = parameters['point']
    bbox = parameters['bbox']
    return_value = parameters['return_value']

    result_value = geoformat.point_intersects_bbox(point=point, bbox=bbox)

    to_return = []
    if result_value != return_value:
        to_return.append('ERROR: return value must be {return_value}'.format(return_value=return_value))

    return to_return


def test_segment_intersects_segment(parameters):

    segment_a = parameters['segment_a']
    segment_b = parameters['segment_b']
    return_value = parameters['return_value']

    result_value = geoformat.segment_intersects_segment(segment_a=segment_a, segment_b=segment_b)

    to_return = []
    if result_value != return_value:
        to_return.append('ERROR: return value must be {return_value}'.format(return_value=return_value))

    return to_return


def test_segment_intersects_bbox(parameters):

    segment = parameters['segment']
    bbox = parameters['bbox']
    return_value = parameters['return_value']

    result_value = geoformat.segment_intersects_bbox(segment=segment, bbox=bbox)

    to_return = []
    if result_value != return_value:
        to_return.append('ERROR: return value must be {return_value}'.format(return_value=return_value))

    return to_return


def test_bbox_intersects_bbox(parameters):

    bbox_a = parameters['bbox_a']
    bbox_b = parameters['bbox_b']
    return_value = parameters['return_value']

    result_value = geoformat.bbox_intersects_bbox(bbox_a=bbox_a, bbox_b=bbox_b)

    to_return = []
    if result_value != return_value:
        to_return.append('ERROR: return value must be {return_value}'.format(return_value=return_value))

    return to_return


def test_ccw_or_cw_segments(parameters):

    segment_a = parameters['segment_a']
    segment_b = parameters['segment_b']
    return_value = parameters['return_value']

    result_value = geoformat.ccw_or_cw_segments(segment_a, segment_b)

    to_return = []
    if result_value != return_value:
        to_return.append('ERROR: return value must be {return_value}'.format(return_value=return_value))

    return to_return


def test_point_position_segment(parameters):

    point = parameters['point']
    segment = parameters['segment']
    return_value = parameters['return_value']

    result_value = geoformat.point_position_segment(point, segment)

    to_return = []
    if result_value != return_value:
        to_return.append('ERROR: return value must be {return_value}'.format(return_value=return_value))

    return to_return





# # point_intersects_point_parameters
# point_intersects_point_parameters_error = False
# for id_parameters, parameters in point_intersects_point_parameters.items():
#     in_error = test_point_intersects_point(parameters=parameters)
#     if print_errors(in_error, id_parameters) is True:
#         coordinates_to_bbox_parameters_error = True
#
# if point_intersects_point_parameters_error is False:
#     print('point_intersects_point_parameters OK')
# else:
#     print('point_intersects_point_parameters KO')



# point_intersects_point_parameters
if test_function(geoformat.point_intersects_point, point_intersects_point_parameters):
    print('point_intersects_point() KO')
else:
    print('point_intersects_point() OK')

# point_intersects_segment_parameters
if test_function(geoformat.point_intersects_segment, point_intersects_segment_parameters):
    print('point_intersects_segment() KO')
else:
    print('point_intersects_segment() OK')

# point_intersects_bbox_parameters
if test_function(geoformat.point_intersects_bbox, point_intersects_bbox_parameters):
    print('point_intersects_bbox() KO')
else:
    print('point_intersects_bbox() OK')

# segment_intersects_segment_parameters
if test_function(geoformat.segment_intersects_segment, segment_intersects_segment_parameters):
    print('segment_intersects_segment() KO')
else:
    print('segment_intersects_segment() OK')

# segment_intersects_bbox
if test_function(geoformat.segment_intersects_bbox, segment_intersects_bbox_parameters):
    print('segment_intersects_bbox() KO')
else:
    print('segment_intersects_bbox() OK')

