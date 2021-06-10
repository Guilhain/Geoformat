
def shoelace_formula(ring_coordinates, absolute_value=True):
    """
    This function give the area of a boundary in the unit of coordinates.
    It is useful to use shoelace_formula to determine encoding sens of boundary coordinates
    (see ccw_or_cw_boundary)

    :param ring_coordinates: list of coordinates
    :param absolute_value: True / False
    :return: ring area (in coordinates unit)
    """
    nb_vertex = len(ring_coordinates)
    nb_edge = nb_vertex - 1

    l = [(ring_coordinates[i + 1][0] - ring_coordinates[i][0]) * (
            ring_coordinates[i + 1][1] + ring_coordinates[i][1]) for i in range(nb_edge)]

    if absolute_value:
        return abs(sum(l) / 2)
    else:
        return sum(l) / 2


def triangle_area(point_a, point_b, point_c):
    """
    return triangle area with 3 points (a,b,c)

    :param point_a:
    :param point_b:
    :param point_c:
    :return: return triangle area with 3 points (a,b,c)
    """
    (x_a, y_a) = point_a
    (x_b, y_b) = point_b
    (x_c, y_c) = point_c

    # create segments
    segment_a_b = ((x_b - x_a) ** 2 + (y_b - y_a) ** 2) ** 0.5
    segment_b_c = ((x_c - x_b) ** 2 + (y_c - y_b) ** 2) ** 0.5
    segment_c_a = ((x_a - x_c) ** 2 + (y_a - y_c) ** 2) ** 0.5

    # calculate the semi-perimeter
    s = (segment_a_b + segment_b_c + segment_c_a) / 2

    # calculate the area
    area = (s * (s - segment_a_b) * (s - segment_b_c) * (s - segment_c_a) ** 0.5)

    return area
