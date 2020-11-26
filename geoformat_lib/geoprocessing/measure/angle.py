import math

from geoformat_lib.geoprocessing.geoparameters.lines import get_slope_between_two_points

def angle_segment(segment_a, segment_b):

    (x1, y1) = segment_a
    (x2, y2) = segment_b
    print(x2)
    print(y2)
    print(x1 * x2 + y1 * y2)
    angle =  (x1 * x2 + y1 * y2) / (math.sqrt(x1 * x1 + y1 * y1) * math.sqrt(x2 * x2 + y2 * y2))
    return angle

# def angle_point()

def radians_to_degrees(radian):

    return radian * (180/math.pi)

def azimuth(vertex_a, vertex_b, unit='radian'):

    # delta_x = vertex_b[0] - vertex_a[0]
    # delta_y = vertex_b[1] - vertex_a[1]
    #
    #
    # theta_radians = math.atan2(delta_y, delta_x)
    #
    # if unit == 'radians':
    #     output_azimuth = theta_radians
    # elif unit == 'degrees':
    #     output_azimuth = theta_radians * (180/math.pi)
    #
    # return output_azimuth

    slope = abs(get_slope_between_two_points(vertex_a, vertex_b))
    print(slope)
    slope_radian = math.atan(slope)
    if unit == 'radians':
        output_azimuth = slope_radian
    elif unit == 'degrees':
        output_azimuth = radians_to_degrees(slope_radian)

    return output_azimuth





if __name__ == '__main__':

    # test 1
    # point_a = (3, 3)
    # point_b = (2, 2)
    # return_value = 45.

    # test 2
    point_a = (25, 45)
    point_b = (75, 100)

    # test 3
    point_a = (75, 100)
    point_b = (25, 45)

    # point_a = (0, 0)
    # point_b = (2, 0)
    # segment_a = (0, 0), (0, 2)
    # segment_b = (0, 2), (2, 2)
    # print(angle_segment(segment_a, segment_b))
    print(azimuth(point_a, point_b, unit="degrees"))