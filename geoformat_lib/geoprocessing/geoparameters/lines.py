import geoformat


def line_parameters(segment):
    """
    Deduces from a segment lines (slope and  y-intercept) parameters passing through this segment

    :param segment: input segment
    :return: a dict with two linears parameters : slope AND y_intercept
    """

    ((x_a, y_a), (x_b, y_b)) = segment
    if x_b != x_a:
        a = (y_b - y_a) / (x_b - x_a)
        b = y_a - (x_a * a)
    else:
        a = 'VERTICAL'
        b = y_b

    return {'slope': a, 'y-intercept': b}


def perpendicular_line_parameters(line_parameters, point):
    """
    Gives perpendicular lines parameters of a line passing through a point from an original line parameters

    :param line_parameters: original line parameter
    :param point: point of origin which serves as a pivot for calculating the parameters of perpendicular lines
    :return:
    """

    a = line_parameters['slope']
    b = line_parameters['y-intercept']

    x_a, y_a = point
    if a == 0:
        a_bis = 'VERTICAL'
        b_bis = b
    elif a == 'VERTICAL':
        a_bis = 0
        b_bis = b
    else:
        a_bis = -1 / a
        b_bis = y_a - (x_a * a_bis)

    return {"slope": a_bis, 'y-intercept': b_bis}


def point_at_distance_with_line_parameters(point, line_parameters, distance, offset_distance=None):
    """
    Returns an point at distance to a input_point with a direction define by line parameters
    optional: add an offset distance (perpendicular to line_parameters value)

    :param point: input point
    :param line_parameters: line parameter that define direction to the new point
    :param distance: distance between input point to output point
    :param offset_distance: in option you can add a perpendicular offset input point
    :return: output point
    """

    a = line_parameters['slope']
    b = line_parameters['y-intercept']

    x_a, y_a = point
    if a == 'VERTICAL':
        x_b = x_a
        y_b = y_a + distance
    else:
        x_b = x_a + (distance / ((1 + a ** 2) ** 0.5))
        y_b = a * x_b + b

    ouput_point = x_b, y_b

    if offset_distance:
        perpendicular_parameter = perpendicular_line_parameters(line_parameters, ouput_point)
        offset_x, offset_y = point_at_distance_with_line_parameters(ouput_point, perpendicular_parameter,
                                                                    distance=offset_distance, offset_distance=None)
        ouput_point = offset_x, offset_y

    return ouput_point


def othogonal_line_parameter_to_point(line_parameter, point):
    """
    Return orthogonal line parameters passing through a point
    :param line_parameter: line parameter passing to point
    :param point: point
    :return: orthogonal line parameters
    """
    orhtogonal_slope = (-1/line_parameter['slope'])
    intercept = point[1] + -1 * (orhtogonal_slope * point[0])

    return {'slope': orhtogonal_slope, 'intercept': intercept}


def lines_parameters_crossing_point(line_parameter_a, line_parameter_b):
    # https://calculis.net/intersection
    pass

