import json
import geoformat


def precision_to_rounding_value(precision_value):


    rounding_value = str(precision_value)[::-1].find('.')

    return rounding_value




segment_a = ([645285, 6779558], [647006, 6779454])
point_a_a = [645285, 6779558]  # True
point_a_b = [645584.45373, 6779539.90407]  # False then True with precision_value >5
point_a_c = [645584.4537282761, 6779539.904016419]  # False

segment_b = ((10, 10), (100, 20))
point_b_a = [54.72476806031286, 14.969418673368095]  # False
point_b_b = [59.69418673368096, 15.521576303742329]  # True

segment_c = (1, 1), (3, 3)
point_c_a = (2, 2)
point_c_b = (1.99999, 2.00001)  # False True with precision_value >5

segment = segment_c
point = point_c_b

with open('data/line.geojson', 'w') as line_file:
    linestring_geometry = geoformat.segment_list_to_linestring([segment], bbox=False)
    line_file.write(json.dumps(linestring_geometry))

with open('data/point.geojson', 'w') as point_file:
    point_geometry = {"type": "Point", "coordinates": point}
    point_file.write(json.dumps(point_geometry))


# print('without precision_value verdict', geoformat.point_intersects_segment(point, segment))
# print('segment', segment)
# segment_parameters = geoformat.line_parameters(segment)
# perpendicular_parameters_at_point = geoformat.perpendicular_line_parameters_at_point(segment_parameters, point)
# print(segment_parameters)
# print(perpendicular_parameters_at_point)
# print(geoformat.crossing_point_from_lines_parameters(segment_parameters, perpendicular_parameters_at_point))
# precision_value = 0.00001
print()
print(segment)
print(point)
print(geoformat.point_vs_segment_distance(point, segment))
# for i in reversed(range(10)):
#     precision_value = (1 / 10 ** i)
#     print(i, round(precision_value, i), type(precision_value))
#     print(abs(precision_value))
#     rounding_value = precision_to_rounding_value(precision_value)
#     print('precision_value', precision_value)
#     print('rounding', rounding_value)
#     return_value = geoformat.point_intersects_segment_with_precision(point=point, segment=segment, precision=precision_value)
#     print(return_value)
#     if return_value is False:
#         print("error")
#     print()

import json
import geoformat

with open('data/point.geojson', 'w') as point_file:
    point_geometry = {"type": "Point", "coordinates": point}
    point_file.write(json.dumps(point_geometry))
with open('data/point_before.geojson', 'w') as point_file:
    point_geometry = {"type": "Point", "coordinates": point_before}
    point_file.write(json.dumps(point_geometry))
with open('data/point_after.geojson', 'w') as point_file:
    point_geometry = {"type": "Point", "coordinates": point_after}
    point_file.write(json.dumps(point_geometry))
with open('data/segment.geojson', 'w') as line_file:
    linestring_geometry = geoformat.segment_list_to_linestring([segment], bbox=False)
    line_file.write(json.dumps(linestring_geometry))
with open('data/line_before.geojson', 'w') as line_file:
    linestring_geometry = geoformat.segment_list_to_linestring([segment_before], bbox=False)
    line_file.write(json.dumps(linestring_geometry))
with open('data/line_after.geojson', 'w') as line_file:
    linestring_geometry = geoformat.segment_list_to_linestring([segment_after], bbox=False)
    line_file.write(json.dumps(linestring_geometry))


from tests.data.geometries import POINT

from osgeo import ogr

ogr_point = ogr.CreateGeometryFromJson(str(POINT))
print(vars(ogr_point))
print(repr(ogr_point))
print(repr(POINT))

class Geometry:
    def __init__(self, type, coordinates):

        self.type = type
        self.coordinates = coordinates


pt = Geometry(type=POINT['type'], coordinates=POINT['coordinates'])

print(pt.type)
print(pt.coordinates)
print(pt.__dict__)
print(pt.__dict__['coordinates'])
