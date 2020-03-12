import geoformat

segment_a = ([645285, 6779558], [647006, 6779454])
point_a_a = [645285, 6779558]  # True
point_a_b = [645584.4537282761, 6779539.904016419]  # False


segment_b = ((10, 10), (100, 20))
point_b_a = [54.72476806031286, 14.969418673368095]  # False
point_b_b = [59.69418673368096, 15.521576303742329]  # True

segment = segment_b
point = point_b_b

# print('without precision verdict', geoformat.point_intersects_segment(point, segment))
# print('segment', segment)
# segment_parameters = geoformat.line_parameters(segment)
# perpendicular_parameters_at_point = geoformat.perpendicular_line_parameters_at_point(segment_parameters, point)
# print(segment_parameters)
# print(perpendicular_parameters_at_point)
# print(geoformat.crossing_point_from_lines_parameters(segment_parameters, perpendicular_parameters_at_point))
# precision = 0.00001
print()
for i in reversed(range(10)):
    precision = (1 / 10 ** i)
    print('precision', precision)
    return_value = geoformat.point_intersects_segment_with_precision(point=point, segment=segment, precision=precision)
    if return_value is False:
        print("error")
    print()

