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
