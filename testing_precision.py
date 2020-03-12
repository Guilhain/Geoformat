import geoformat


segment_a = ([645285, 6779558], [647006, 6779454])
point_a_a = [645285, 6779558]  # True
point_a_b = [645584.4537282761, 6779539.904016419]  # False


segment_b = ((10, 10), (100, 20))
point_b_a = [54.72476806031286, 14.969418673368095]  # False
point_b_b = [59.69418673368096, 15.521576303742329]  # True

segment = segment_b
point = point_b_b
print('without precision verdict', geoformat.point_intersects_segment(point, segment))
print('segment', segment)
segment_parameters = geoformat.line_parameters(segment)
perpendicular_parameters_at_point = geoformat.perpendicular_line_parameters_at_point(segment_parameters, point)
print(segment_parameters)
print(perpendicular_parameters_at_point)
print(geoformat.crossing_point_from_lines_parameters(segment_parameters, perpendicular_parameters_at_point))
# precision = 0.00001
print()
for i in reversed(range(10)):
    offset = (1 / 10 ** i)
    round_value = i
    print('round_value', round_value)
    print('offset', offset)

    # new segment
    point_start_segment = geoformat.point_at_distance_with_line_parameters(point, perpendicular_parameters_at_point, offset)
    point_end_segment = geoformat.point_at_distance_with_line_parameters(point, perpendicular_parameters_at_point, -offset)
    print(point_start_segment)
    print(point_end_segment)
    point_start_segment_round = geoformat.format_coordinates(point_start_segment)  #, precision=round_value)
    point_end_segment_round = geoformat.format_coordinates(point_start_segment)  #, precision=round_value)
    segment_with_offset = point_start_segment_round, point_end_segment_round
    print("segment_a = {segment}".format(segment=segment))
    print("segment_b = {segment}".format(segment=segment_with_offset))
    print('segment_with_offset', segment_with_offset, geoformat.segment_intersects_segment(segment, segment_with_offset))
    segment_with_offset_parameter = geoformat.line_parameters(segment_with_offset)
    print('segment parmaeter', segment_with_offset_parameter)
    print('crossing point', geoformat.crossing_point_from_lines_parameters(segment_parameters, segment_with_offset_parameter))
    print()
    # # create perpendicular point with a offsetgit b
    # perpendicular_point = geoformat.point_at_distance_with_line_parameters(point, perpendicular_parameters_at_point,
    #                                                                        distance=offset)
    # print('perp_point', perpendicular_point, geoformat.point_intersects_segment(perpendicular_point, segment))
    # # new segment with perpendicular point
    # point_start_segment_perp_point = geoformat.point_at_distance_with_line_parameters(perpendicular_point, perpendicular_parameters_at_point, offset)
    # point_end_segment_perp_point = geoformat.point_at_distance_with_line_parameters(perpendicular_point, perpendicular_parameters_at_point, -offset)
    # segment_with_offset_perp_point = point_start_segment_perp_point, point_end_segment_perp_point
    # print('segment perp point', segment_with_offset_perp_point, geoformat.segment_intersects_segment(segment, segment_with_offset_perp_point))
    #
    #
    #

# OK
