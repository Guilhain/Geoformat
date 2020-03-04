import geoformat


def format_coordinates(coordinates_list, format_type=None, precision=None):
    """convert list coordinates to tuple and change precision of coordinates"""
    tmp_list = [None] * len(coordinates_list)
    for i_coord, coordinates in enumerate(coordinates_list):
        if isinstance(coordinates, (int, float)):
            if isinstance(precision, int):
                # TODO if same coordinates that precedent then don't write coordinates
                coordinates = round(coordinates, precision)
            coord_tuple = coordinates
        elif isinstance(coordinates, (list, tuple)):
            coord_tuple = format_coordinates(coordinates)
            if format_type:
                coord_tuple = format_type(coord_tuple)
        else:
            raise TypeError('must be list or tuple containing int or float')
        tmp_list[i_coord] = coord_tuple

    if format_type:
        tmp_list = format_type(tmp_list)

    return tmp_list


segment_a = ([645285, 6779558], [647006, 6779454])
point_a_a = [645285, 6779558]  # True
point_a_b = [645584.4537282761, 6779539.904016419]  # False


segment_b = ((10, 10), (100, 20))
point_b_a = [54.72476806031286, 14.969418673368095]  # False
point_b_b = [59.69418673368096, 15.521576303742329]  # True

segment = segment_b
point = point_b_a
print('without precision verdict', geoformat.point_intersects_segment(point, segment))

segment_parameters = geoformat.line_parameters(segment)
perpendicular_parameters_at_point = geoformat.perpendicular_line_parameters_at_point(segment_parameters, point)
print(segment_parameters)
print(perpendicular_parameters_at_point)
print()
for i in reversed(range(10)):
    distance = (1 / 10 ** i)
    print(distance)
    perpendicular_point = geoformat.point_at_distance_with_line_parameters(point, perpendicular_parameters_at_point,
                                                                           distance=distance)
    geoformat.point_intersects_segment(perpendicular_point, segment)

segment = ((0, 1), (3, 4))
line_parameter_a = {'slope': 1/3, 'intercept': 1}
point = (2, 5)
line_parameter_b = geoformat.perpendicular_line_parameters_at_point(line_parameter_a, point)
print(line_parameter_b)


print(geoformat.crossing_point_from_lines_parameters(line_parameter_a, line_parameter_b))

print('oui', geoformat.point_at_distance_with_line_parameters((0, 0), {'slope': 1, 'intercept': 0.}, -5, -2))
# point = (format_coordinates(point_a_a, format_type=tuple, precision=0))
# segment = (format_coordinates(segment_a, format_type=tuple, precision=0))
# print(point, segment)
# print(geoformat.ccw_or_cw_segments(segment, (segment[1], point_a)))

