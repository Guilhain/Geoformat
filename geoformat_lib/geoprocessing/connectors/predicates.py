import copy

from geoformat_lib.conversion.precision_tolerance_conversion import (
    deduce_rounding_value_from_float
)
from geoformat_lib.geoprocessing.measure.distance import point_vs_segment_distance
from geoformat_lib.geoprocessing.connectors.operations import segment_to_bbox
from geoformat_lib.geoprocessing.geoparameters.lines import (
    get_intercept_from_point_and_slope,
    line_parameters,
    perpendicular_line_parameters_at_point,
    point_at_distance_with_line_parameters
)

# predicate return :
# - a boolean for geometries confrontation
# - or an information about position between a geometry in relation to another

# Return BOOLEAN
# Point vs
# point_intersects_point
# point_intersects_segment
# point_intersects_bbox
#
# segment vs
# segment_intersects_bbox
# segment_intersects_segment
#
# bbox vs
# bbox_intersects_bbox

# Return POSITION
# point_position_segment
# ccw_or_cw_segments


def point_intersects_point(point_a, point_b):
    """
    Return True if point_a and point_b have sames coordinates
    """
    return point_a[0] == point_b[0] and point_a[1] == point_b[1]


def point_intersects_segment(point, segment):
    """
    Test if point intersects a segment
    """
    if point_position_segment(point, segment) == 'ON':
        return True
    else:
        return False


def point_intersects_segment_with_tolerance(point, segment, tolerance=0, tolerance_type='distance'):
    """
    Same as point_intersect_segment but we add the consideration of tolerance to our calculations.

    How is used tolerance :
        - we transform point that we want to test to two segments that is perpendicular to input segment. These segments
         have a total length of twice the tolerance value.
        - we check if this new perpendiculars segment intersects input segment.

    :param point:
    :param segment:
    :param tolerance:
    :return:
    """

    def create_perpendicular_segment_to_another_at_a_given_point(point, segment_parameters, new_segment_length):
        """

        :param point:
        :param segment_parameters:
        :param new_segment_length:
        :return:
        """

        new_segment_parameter = perpendicular_line_parameters_at_point(
            line_parameters=segment_parameters,
            point=point)
        point_start_segment = point_at_distance_with_line_parameters(start_point=point,
                                                                     line_parameters=new_segment_parameter,
                                                                     distance=new_segment_length/2)
        point_end_segment = point_at_distance_with_line_parameters(start_point=point,
                                                                   line_parameters=new_segment_parameter,
                                                                   distance=-new_segment_length/2)
        new_segment = point_start_segment, point_end_segment

        return new_segment

    # test if point intersects segment basically
    point_intersects = point_intersects_segment(point, segment)

    if point_intersects is True:
        return True
    else:
        if tolerance and tolerance > 0:
            if tolerance_type == 'segment':
                # then we have to transform point to segments
                # get segment -> lines parameters
                segment_parameters = line_parameters(segment)
                # get line parameter for segment
                point_segment_parameters = copy.deepcopy(segment_parameters)
                # update intercept for point
                point_segment_parameters['intercept'] = get_intercept_from_point_and_slope(
                    point,
                    point_segment_parameters['slope']
                )
                # if segment is horizontal
                if point_segment_parameters['slope'] == 0:
                    point_segment_parameters['intercept'] = point[1]

                tolerance_list = [0, tolerance, -tolerance]
                for i_tol, tolerance_value in enumerate(tolerance_list):
                    if i_tol == 0:
                        tolerance_point = point
                    else:
                        # new point a distance to tolerance value
                        tolerance_point = point_at_distance_with_line_parameters(
                            start_point=point,
                            line_parameters=point_segment_parameters,
                            distance=tolerance_value
                        )

                    # create perpendicular segment to input segment from new point
                    tolerance_segment = create_perpendicular_segment_to_another_at_a_given_point(
                        point=tolerance_point,
                        segment_parameters=point_segment_parameters,
                        new_segment_length=tolerance * 2
                    )

                    # test if this segment intersects input segment
                    if segment_intersects_segment(segment, tolerance_segment) is True:
                        return True

            if tolerance_type == 'distance':
                # because floating value we must define distance output rounding that match with tolerance rounding
                distance_point_to_segment = point_vs_segment_distance(point=point, segment=segment)
                # rounding_precision = deduce_rounding_value_from_float(tolerance)
                # # round distance with from rounding_precision
                # distance_rounding = round(distance_point_to_segment, rounding_precision)
                # # distance_rounding = distance_point_to_segment
                # if distance_point_to_segment <= tolerance:
                # print(distance_point_to_segment, tolerance, abs(distance_point_to_segment - tolerance))
                if abs(distance_point_to_segment - tolerance) < tolerance:
                    return True

        return False


def point_intersects_bbox(point, bbox):
    """
    This function send a boolean (true or false) that indicate if a given point intersect a given bbox

        Input:
            point
            bbox

        Output:
            True or False(boolean)
    """

    (point_x, point_y) = point
    (bbox_x_min, bbox_y_min, bbox_x_max, bbox_y_max) = bbox

    return bbox_x_min <= point_x <= bbox_x_max and bbox_y_min <= point_y <= bbox_y_max


def segment_intersects_segment(segment_a, segment_b):
    """"
    function that return True if two given segment intersects or False if not

    :param
    :segment_a: first segment to compare with second segment (segment_b)
    :segment_b: second segment to compare with first segment (segment_a)
    :return: True if intersects / False if not intersects
    """
    (point_a_1, point_a_2) = segment_a
    (point_b_1, point_b_2) = segment_b
    segment_a_1 = (point_a_2, point_b_1)
    segment_a_2 = (point_a_2, point_b_2)
    segment_b_1 = (point_b_2, point_a_1)
    segment_b_2 = (point_b_2, point_a_2)

    (pt_a_x, pt_a_y) = segment_a[0]
    (pt_b_x, pt_b_y) = segment_a[1]
    (pt_c_x, pt_c_y) = segment_a_1[1]

    a = (pt_b_x - pt_a_x) * (pt_c_y - pt_a_y)
    b = (pt_b_y - pt_a_y) * (pt_c_x - pt_a_x)
    if a > b:
        ccw_segment_a_1 = 'CCW'
    elif a < b:
        ccw_segment_a_1 = 'CW'
    else:
        ccw_segment_a_1 = False

    (pt_c_x, pt_c_y) = segment_a_2[1]

    a = (pt_b_x - pt_a_x) * (pt_c_y - pt_a_y)
    b = (pt_b_y - pt_a_y) * (pt_c_x - pt_a_x)
    if a > b:
        ccw_segment_a_2 = 'CCW'
    elif a < b:
        ccw_segment_a_2 = 'CW'
    else:
        ccw_segment_a_2 = False

    (pt_a_x, pt_a_y) = segment_b[0]
    (pt_b_x, pt_b_y) = segment_b[1]
    (pt_c_x, pt_c_y) = segment_b_1[1]

    a = (pt_b_x - pt_a_x) * (pt_c_y - pt_a_y)
    b = (pt_b_y - pt_a_y) * (pt_c_x - pt_a_x)
    if a > b:
        ccw_segment_b_1 = 'CCW'
    elif a < b:
        ccw_segment_b_1 = 'CW'
    else:
        ccw_segment_b_1 = False

    (pt_c_x, pt_c_y) = segment_b_2[1]

    a = (pt_b_x - pt_a_x) * (pt_c_y - pt_a_y)
    b = (pt_b_y - pt_a_y) * (pt_c_x - pt_a_x)
    if a > b:
        ccw_segment_b_2 = 'CCW'
    elif a < b:
        ccw_segment_b_2 = 'CW'
    else:
        ccw_segment_b_2 = False

    # If segments are parallels
    if ccw_segment_a_1 is False and ccw_segment_a_2 is False and ccw_segment_b_1 is False and ccw_segment_b_2 is False:
        segment_a_bbox = segment_to_bbox(segment_a)
        segment_b_bbox = segment_to_bbox(segment_b)
        return bbox_intersects_bbox(segment_a_bbox, segment_b_bbox)
    else:
        if ccw_segment_a_1 != ccw_segment_a_2:
            if ccw_segment_b_1 != ccw_segment_b_2:
                return True
        return False


def segment_intersects_bbox(segment, bbox):
    """
        Output :
            result (boolean) : True or False
    """
    point_start = segment[0]
    point_end = segment[1]
    (x_min, y_min, x_max, y_max) = bbox

    segment_bbox = segment_to_bbox(segment)
    # the bbox of segment and bbox must intersects
    if bbox_intersects_bbox(segment_bbox, bbox):
        # if begin or end point of segment is on bbox
        if point_intersects_bbox(point_start, bbox) or point_intersects_bbox(point_end, bbox):
            return True
        # if segment bbox intersect other bbox so segment intersect bbox :)
        else:
            segment_est = ((x_min, y_min), (x_min, y_max))
            segment_north = ((x_min, y_max), (x_max, y_max))
            segment_west = ((x_max, y_max), (x_max, y_min))
            segment_south = ((x_max, y_min), (x_min, y_min))
            # Each segment is test while result is true
            segments_list = (segment_est, segment_north, segment_west, segment_south)
            for segment_in_list in segments_list:
                if segment_intersects_segment(segment_in_list, segment):
                    return True
            return False
    else:
        return False


def bbox_intersects_bbox(bbox_a, bbox_b):
    """
    This function return a Truth Value Testing (True False) that qualifies the rectangle intersection


    True : bbox intersects
    False : bbox doesn't intersects

    The algorithm is inspired from : http://stackoverflow.com/questions/13390333/two-rectangles-intersection
                                    IA  : https://web.archive.org/web/*/http://stackoverflow.com/questions/13390333/two-rectangles-intersection

        Input :
            bbox_a : first boundary box
            bbox_b : second boundary box

        Output :
            result (boolean) : True or False

    """
    (x_min_a, y_min_a, x_max_a, y_max_a) = bbox_a
    (x_min_b, y_min_b, x_max_b, y_max_b) = bbox_b

    return x_min_a <= x_max_b and x_max_a >= x_min_b and y_min_a <= y_max_b and y_max_a >= y_min_b


def ccw_or_cw_segments(segment_a, segment_b, precision=None):
    """
    Return orientation for two consecutive segments. The second coordinate in segment A must be the same
    that the first segment B coordinate.
    This orientation is given in relation to a north-south-east-west oriented axis.

    This function is inspired from  : https://www.toptal.com/python/computational-geometry-in-python-from-theory-to-implementation

    :param:
    :segment_a: (list/tuple) first segment (last point must be same that second segment (segment_b))
    :segment_b: (list/tuple) second segment (first point must be same that first segment (segment_a))
    :return: - 'CCW': counter clock wise
             - 'CW': clock wise
             - 'NEITHER' : same direction
    """
    if segment_a[1][0] == segment_b[0][0] and segment_a[1][1] == segment_b[0][1]:
        (pt_a_x, pt_a_y) = segment_a[0]
        (pt_b_x, pt_b_y) = segment_a[1]
        (pt_c_x, pt_c_y) = segment_b[1]

        slope_a = (pt_b_x - pt_a_x) * (pt_c_y - pt_a_y)
        slope_b = (pt_b_y - pt_a_y) * (pt_c_x - pt_a_x)

        if slope_a == slope_b:
            return 'NEITHER'  # |
        elif slope_a > slope_b:
            return 'CCW'  # ↺
        else:
            return 'CW'  # ↻


def point_position_segment(point, segment, precision=None):
    """
    Return position of point regarding a segment
    :param:
    :point: point that we position
    :segment: segment that
    :return: - 'LEFT'
             - 'RIGHT'
             - 'ON'
             - 'NEITHER'
    """
    segment_b = (segment[1], point)
    orientation = ccw_or_cw_segments(segment, segment_b)
    if orientation in {"CW", 'CCW'}:
        if orientation == 'CCW':
            return 'LEFT'
        else:
            return 'RIGHT'
    else:
        seg_bbox = segment_to_bbox(segment)
        if point_intersects_bbox(point, seg_bbox):
            return 'ON'
        else:
            return 'NEITHER'


if __name__ == '__main__':

    from tests.geoformat_lib.geoprocessing.connectors.test_predicates import point_intersects_segment_with_tolerance_parameters
    import time


    iteration = 100000
    now = time.time()
    for i in range(iteration):
        for key in point_intersects_segment_with_tolerance_parameters:
            point = point_intersects_segment_with_tolerance_parameters[key]['point']
            segment = point_intersects_segment_with_tolerance_parameters[key]['segment']
            point_vs_segment_distance(point, segment)

    print('distance seule', time.time() - now)

    now = time.time()
    for i in range(iteration):
        for key in point_intersects_segment_with_tolerance_parameters:
            point = point_intersects_segment_with_tolerance_parameters[key]['point']
            segment = point_intersects_segment_with_tolerance_parameters[key]['segment']
            point_intersects_segment(point, segment)

    print("fonction sans tolerance 1", time.time() - now)

    now = time.time()
    for i in range(iteration):
        for key in point_intersects_segment_with_tolerance_parameters:
            point = point_intersects_segment_with_tolerance_parameters[key]['point']
            segment = point_intersects_segment_with_tolerance_parameters[key]['segment']
            tolerance = point_intersects_segment_with_tolerance_parameters[key]['tolerance']
            point_intersects_segment_with_tolerance(point, segment, 0, tolerance_type='segment')

    print("fonction sans tolerance 2", time.time() - now)

    now = time.time()
    for i in range(iteration):
        for key in point_intersects_segment_with_tolerance_parameters:
            point = point_intersects_segment_with_tolerance_parameters[key]['point']
            segment = point_intersects_segment_with_tolerance_parameters[key]['segment']
            tolerance = point_intersects_segment_with_tolerance_parameters[key]['tolerance']
            point_intersects_segment_with_tolerance(point, segment, 0, tolerance_type='distance')

    print("fonction sans tolerance 3", time.time() - now)


    now = time.time()
    for i in range(iteration):
        for key in point_intersects_segment_with_tolerance_parameters:
            point = point_intersects_segment_with_tolerance_parameters[key]['point']
            segment = point_intersects_segment_with_tolerance_parameters[key]['segment']
            tolerance = point_intersects_segment_with_tolerance_parameters[key]['tolerance']
            point_intersects_segment_with_tolerance(point, segment, tolerance, tolerance_type='segment')

    print("tolerance segment", time.time() - now)

    now = time.time()
    for i in range(iteration):
        for key in point_intersects_segment_with_tolerance_parameters:
            point = point_intersects_segment_with_tolerance_parameters[key]['point']
            segment = point_intersects_segment_with_tolerance_parameters[key]['segment']
            tolerance = point_intersects_segment_with_tolerance_parameters[key]['tolerance']
            point_intersects_segment_with_tolerance(point, segment, tolerance, tolerance_type='distance')

    print("tolerance distance", time.time() - now)
