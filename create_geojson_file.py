import geojson

from geojson import Point
my_point = Point((-115.81, 37.24))

from geojson import MultiPoint
my_multipoint = MultiPoint([(-155.52, 19.61), (-156.22, 20.74), (-157.97, 21.46)])

from geojson import LineString
my_linestring = LineString([(8.919, 44.4074), (8.923, 44.4075)])

from geojson import MultiLineString
my_multilinestring = MultiLineString([[(3.75, 9.25), (-130.95, 1.52)], [(23.15, -34.25), (-1.35, -4.65), (3.45, 77.95)]])

from geojson import Polygon
my_polygon = Polygon([[(2.38, 57.322), (23.194, -20.28), (-120.43, 19.15), (2.38, 57.322)], [(-5.21, 23.51), (15.21, -10.81), (-20.51, 1.51), (-5.21, 23.51)]])

from geojson import MultiPolygon
my_multipolygon = MultiPolygon([([(3.78, 9.28), (-130.91, 1.52), (35.12, 72.234), (3.78, 9.28)],), ([(23.18, -34.29), (-1.31, -4.61), (3.41, 77.91), (23.18, -34.29)],)])

from geojson import GeometryCollection
geojson_geometry_list = [my_point, my_linestring, my_polygon, my_multipoint, my_multilinestring, my_multipolygon]
my_geometrycollection = GeometryCollection(geojson_geometry_list)

from geojson import Feature
my_point_feature = Feature(geometry=my_point)
my_multipoint_feature = Feature(geometry=my_multipoint)
my_linestring_feature = Feature(geometry=my_linestring)
my_multilinestring_feature = Feature(geometry=my_multilinestring)
my_polygon_feature = Feature(geometry=my_polygon)
my_multipolygon_feature = Feature(geometry=my_multipolygon)
my_geometrycollection_feature = Feature(geometry=my_geometrycollection)
geojson_feature_list = [my_point_feature, my_multipoint_feature, my_linestring_feature, my_multilinestring_feature, my_polygon_feature, my_multipolygon_feature, my_geometrycollection_feature]

from geojson import FeatureCollection
my_feature_collection = FeatureCollection(geojson_feature_list)


folder_path = '/home/gaverlant/PycharmProjects/GAV/Geoformat/data/geojson'
path_list = []

# write geometry
for geojson_geometry in geojson_geometry_list:
    file_name = geojson_geometry['type']
    path = '{folder_path}/{name}.geojson'.format(folder_path=folder_path, name=file_name)
    path_list.append(path)
    with open(path, 'w') as file_to_write:
        geojson.dump(geojson_geometry, file_to_write)

# write feature
for geojson_feature in geojson_feature_list:
    file_name = geojson_feature['type'] + '_' +geojson_feature['geometry']['type']
    path = '{folder_path}/{name}.geojson'.format(folder_path=folder_path, name=file_name)
    path_list.append(path)
    with open(path, 'w') as file_to_write:
        geojson.dump(geojson_feature, file_to_write)

# write feature collection
file_name = my_feature_collection['type']
path = '{folder_path}/{name}.geojson'.format(folder_path=folder_path, name=file_name)
path_list.append(path)
with open(path, 'w') as file_to_write:
    geojson.dump(my_feature_collection, file_to_write)

from osgeo import ogr

