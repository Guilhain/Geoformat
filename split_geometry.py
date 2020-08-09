import json

from geoformat_lib.conversion.coordinates_conversion import (
    format_coordinates,
)
from geoformat_lib.db.db_request import (
    sql_select_to_geolayer
)
from geoformat_lib.geoprocessing.connectors.operations import (
    coordinates_to_segment
)
from geoformat_lib.geoprocessing.connectors.predicates import (
    point_intersects_segment_with_precision
)
from geoformat_lib.geoprocessing.split import (
    linestring_split_by_point
)

# def coordinates_list_to_tuple(coordinates_list):
#     """convert list coordinates to tuple"""
#     tmp_list = [None] * len(coordinates_list)
#     for i_coord, coordinates in enumerate(coordinates_list):
#         if isinstance(coordinates, (int, float)):
#             coord_tuple = coordinates
#         elif isinstance(coordinates, (list, tuple)):
#             coord_tuple = coordinates_list_to_tuple(coordinates)
#         else:
#             raise TypeError('must be list or tuple containing int or float')
#         tmp_list[i_coord] = coord_tuple
#
#     return tuple(tmp_list)


# def sql_select_to_geolayer(pg_adress, select_request, geolayer_name=None, field_name_filter=None, bbox_extent=True, bbox_filter=None,  feature_serialize=False, feature_limit=None, feature_offset=None):
#     """
#     Return a geolayer that is result to SQL request
#
#     :param pg_adress: connexion database parameters
#     :param select_request: sql request that we want to return
#     :return: a geolayer that is result to given SQL request.
#     """
#     # create view request
#     sql_create_view = """CREATE OR REPLACE VIEW geoformat_temporary_view AS (
#     {select_request}
#     );""".format(select_request=select_request)
#     # execute request
#     geoformat.sql(pg_adress, sql_create_view)
#     # recuperate geolayer
#     geolayer = geoformat.ogr_layer_to_geolayer(pg_adress,
#                                                layer_id='geoformat_temporary_view',
#                                                field_name_filter=field_name_filter,
#                                                bbox_extent=bbox_extent,
#                                                bbox_filter=bbox_filter,
#                                                feature_serialize=feature_serialize,
#                                                feature_limit=feature_limit,
#                                                feature_offset=feature_offset
#                                                )
#     if geolayer_name:
#         geolayer['metadata']['name'] = geolayer_name
#     # drop the view
#     sql_drop_view = """DROP VIEW geoformat_temporary_view;"""
#     geoformat.sql(pg_adress, sql_drop_view)
#
#     return geolayer

host = 'db-prod-tc-001.mappy.priv'
database = 'tcdev'
user = 'tc'
pwd = 'tc1234'
port = 5432
schema = 'guilhain'
pg = "PG: host={} dbname={} user={} password={} port={} schemas={}".format(host,
                                                                           database,
                                                                           user,
                                                                           pwd,
                                                                           port,
                                                                           schema)


testing_linestring_1 = {"type": "LineString", "coordinates": [[641630, 6779369], [644087, 6779457], [645285, 6779558], [647006, 6779454], [648096, 6779214], [650977, 6778104], [651810, 6777866], [652669, 6777691], [656031, 6777581], [658330, 6776346], [661523, 6776041], [665111, 6776876], [667756, 6777208], [675574, 6773514]]}
testing_linestring_2 = {"type": "LineString", "coordinates": [[-10, -10], [-10, 10], [10, 10]]}
testing_linestring_3 = {"type": "MultiLineString", "coordinates": [testing_linestring_1['coordinates'], testing_linestring_2['coordinates']]}

# for testing_linestring_1
# point on segment extremity
testing_point_0 = {"type": "Point", "coordinates": [644086, 6779458]}  # NON INTERSECT
testing_point_1 = {"type": "Point", "coordinates": [644087, 6779457]}
testing_point_2 = {"type": "MultiPoint", "coordinates": [[644087, 6779457], [656031, 6777581]]}
testing_point_3 = {"type": "MultiPoint", "coordinates": [[644087, 6779457], [656031, 6777581], [658330, 6776346]]}
testing_point_4 = {"type": "MultiPoint", "coordinates": [[644087, 6779457], [656031, 6777581], [658330, 6776346], [675574, 6773514]]}
testing_point_5 = {"type": "MultiPoint", "coordinates": [[641630, 6779369], [644087, 6779457], [656031, 6777581], [658330, 6776346], [675574, 6773514]]}
# point on segment
testing_point_6 = {"type": "Point",  "coordinates": [645301, 6779557.0331]}  # precision 4
testing_point_7 = {"type": "Point",  "coordinates": [645301, 6779557.03312]}  # precision 5
testing_point_8 = {"type": "Point",  "coordinates": [646235.88654656, 6779500.537943]}  # precision 6

# for testing_linestring_2
# point on segment
testing_point_9 = {"type": "Point", "coordinates": [-10, -5]}
testing_point_10 = {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 2]]}
testing_point_11 = {"type":  "MultiPoint", "coordinates": [[-10, -5], [-10, 2], [8, 10]]}
testing_point_12 = {"type":  "MultiPoint", "coordinates": [[-10, -5], [-10, 2], [-6, 10], [8, 10]]}
# point on segment extremity
testing_point_13 = {"type": "Point", "coordinates": [-10, 10]}
testing_point_14 = {"type": "MultiPoint", "coordinates": [[-10, -10], [-10, 10]]}
testing_point_15 = {"type": "MultiPoint", "coordinates": [[-10, -10], [-10, 10], [10, 10]]}
# point on segment and extrimity
testing_point_16 = {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 10]]}
# mix of linestring 1 and linestring 2
testing_point_17 = {"type": "MultiPoint", "coordinates": [[-10, -5], [-10, 10]]}

testing_linestring = testing_linestring_1
testing_point = testing_point_8

precision = 7
print('testing_linestring', testing_linestring)
print('testing_point', testing_point)

if precision:
    point = testing_point['coordinates']
    for segment in coordinates_to_segment(testing_linestring['coordinates']):
        if point_intersects_segment_with_precision(point, segment, precision):
            print('intersect', segment)

### FUNCTION
output = linestring_split_by_point(linestring=testing_linestring, point=testing_point, precision=precision)
### FUNCTION


### COMPARE RESULTS
sql_select_request = """
WITH
    geom as (
        SELECT 
        ST_GeomFromGeoJSON('{linestring}') linestring,
        ST_GeomFromGeoJSON('{point}') point
)

SELECT 
st_split(linestring, point) AS geom FROM geom""".format(linestring=json.dumps(testing_linestring), point=json.dumps(testing_point))

print(sql_select_request+'\n')
geolayer = sql_select_to_geolayer(pg, sql_select_request, bbox_extent=False)
result_geom = geolayer['features'][0]['geometry']

set_result = set(tuple([format_coordinates(geom['coordinates'], format_to_type=tuple) for geom in result_geom['geometries']]))

print('postgis return', result_geom)
print('geoform return', output)

set_output = set(tuple([format_coordinates(geom['coordinates'], format_to_type=tuple) for geom in output['geometries']]))
print()
print('postgis set', len(set_result), set_result)
print('geoformat set', len(set_output), set_output)

# VERDICT
if set_result == set_output:
    print('OK')
else:
    print('NOK')

