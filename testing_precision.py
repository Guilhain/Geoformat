import geoformat

def format_coordinates(coordinates_list, format_type=None, precision=None):
    """convert list coordinates to tuple"""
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

testing_point_6_a = {"type": "Point",  "coordinates": [645301, 6779557]}  # precision 4
testing_point_6 = {"type": "Point",  "coordinates": [645301, 6779557.0331]}  # precision 4
testing_point_7 = {"type": "Point",  "coordinates": [645301, 6779557.03312]}  # precision 5
testing_point_8 = {"type": "Point",  "coordinates": [646235.88654656, 6779500.537943]}

segment_a = ([645285, 6779558], [647006, 6779454])
line_param = geoformat.line_parameters(segment_a)

point_a = testing_point_6['coordinates']
point_a_a = testing_point_6_a['coordinates']
point_b = testing_point_7['coordinates']
point_c = testing_point_8['coordinates']

point = (format_coordinates(point_a_a, format_type=tuple, precision=0))
segment = (format_coordinates(segment_a, format_type=tuple, precision=0))
print(point, segment)
print(geoformat.ccw_or_cw_segments(segment, (segment[1], point_a)))

