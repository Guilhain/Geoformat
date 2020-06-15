

def shoelace_formula(boundary_coordinates, absolute_value=True):
    """
    This function give the area of a boundary in the unit of coordinates.
    It is useful to use shoelace_formula to determine encoding sens of boundary coordinates (see ccw_or_cw_boundary)

    :param boundary_coordinates: list of coordinates
    :param absolute_value:
    :return:
    """
    nb_vertex = len(boundary_coordinates)
    nb_edge = nb_vertex - 1

    l = [(boundary_coordinates[i + 1][0] - boundary_coordinates[i][0]) * (
                boundary_coordinates[i + 1][1] + boundary_coordinates[i][1]) for i in range(nb_edge)]

    if absolute_value:
        return abs(sum(l) / 2)
    else:
        return sum(l) / 2

if __name__ == '__main__':
    print(shoelace_formula([[-1, 1], [1, 1], [1, -1], [-1, -1]], False))