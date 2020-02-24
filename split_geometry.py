import geoformat
import copy
import json
from operator import itemgetter


def segment_split_by_point(segment, point):
    """
    This function return a generator with splited segments if point intersects it. If not the full segment is yield

    :param segment:
    :param point:
    :return:
    """
    # if point intersects segment
    if geoformat.point_intersects_segment(point, segment):
        point_begin_segment = segment[0]
        point_end_segment = segment[1]
        # if point is not in segment extremities
        if point != point_begin_segment and point != point_end_segment:
            segment_a = point_begin_segment, point
            segment_b = point, point_end_segment
            yield segment_a
            yield segment_b


def single_geom_to_multi_geom(geometry):
    original_type = geometry['type']
    if original_type.upper() != 'GEOMETRY_COLLECTION':
        output_geometry_list = [copy.deepcopy(geometry)]
    else:
        output_geometry_list = copy.deepcopy(geometry['geometries'])

    for input_geometry in output_geometry_list:
        if not 'MULTI' in input_geometry['type'].upper():
            input_geometry['type'] = 'Multi' + input_geometry['type']
            input_geometry['coordinates'] = [input_geometry['coordinates']]

    if original_type.upper() != 'GEOMETRY_COLLECTION':
        return output_geometry_list[0]
    else:
        return {'type': 'GeometryCollection', 'geometries': output_geometry_list}


def segment_list_to_linestring(segment_list, bbox=True):

    # transform segment to fake linestring
    fake_multi_linestring = {'type': 'MultiLinestring', 'coordinates': segment_list}
    return geoformat.line_merge(geometry=fake_multi_linestring, bbox=bbox)


def linestring_split_by_point(linestring, point, bbox=True):

    # transform point and linestring to multipoint and multilinestring
    multilinestring = single_geom_to_multi_geom(linestring)
    multi_point = single_geom_to_multi_geom(point)  # TODO delete duplicate points (if exists)

    for _point in geoformat.coordinates_to_point(multi_point['coordinates']):
        segment_list_splited = [[]]
        for _linestring in geoformat.multi_geom_to_single_geom(multilinestring):
            # TODO filter point intersection bbox _linestring
            for segment in geoformat.coordinates_to_segment(_linestring['coordinates']):
                point_to_cut = []  # unecessary
                if geoformat.point_intersects_segment(_point, segment):
                    point_to_cut.append(_point)

                if point_to_cut:
                    # unecessary
                    # if more than 1 point we have to order points with distance begin point of segment
                    if len(point_to_cut) > 1:
                        begin_point = segment[0]
                        non_sorted_point_list = [None] * len(point_to_cut)
                        for i, _point in enumerate(point_to_cut):
                            point_distance_to_begin = geoformat.euclidean_distance(begin_point, _point)
                            non_sorted_point_list[i] = (point_distance_to_begin, _point)
                        # reorder point by distance
                        point_to_cut = [__point for _point_distance_to_begin, __point in sorted(non_sorted_point_list, key=itemgetter(0))]

                    for ___point in point_to_cut:
                        # point to cut can be :
                        #   1. on segment (we split the segment and create a cutting separation in segment_list_splited )
                        #   2. at extremity point of segment (segment is preserve but a cutting sepration must be done with
                        #   next segment)
                        point_at_extremity = True
                        for i_split, splited_segment in enumerate(segment_split_by_point(segment, ___point)):
                            # if retrun splited segment we validate condition 1.
                            point_at_extremity = False
                            segment_list_splited[-1].append(splited_segment)
                            if i_split == 0:
                                segment_list_splited.append([])
                        # if point_at_extremity we validate condition 2.
                        if point_at_extremity is True:
                            # test if there is data in segment_list_splited
                            if segment_list_splited[-1]:
                                # if first point to segment is equal to last point to last segment in segment_list_splited
                                # we create a new split
                                if segment[0] == segment_list_splited[-1][-1][1]:
                                    segment_list_splited.append([])
                            segment_list_splited[-1].append(segment)
                else:
                    segment_list_splited[-1].append(segment)

        multilinestring = {'type': 'MultiLinestring', 'coordinates': []}
        for segment_list in segment_list_splited:
            __linestring = segment_list_to_linestring(segment_list, bbox=False)
            multilinestring['coordinates'].append(__linestring['coordinates'])

    if linestring['type'].upper() == 'LINESTRING':
        geometries_to_return = []
        for ___linestring in geoformat.multi_geom_to_single_geom(multilinestring):
            geometries_to_return.append(___linestring)
    else:
        geometries_to_return = [multilinestring]

    return {'type': 'GeometryCollection', 'geometries': geometries_to_return}


def coordinates_list_to_tuple(coordinates_list):
    """convert list coordinates to tuple"""
    tmp_list = [None] * len(coordinates_list)
    for i_coord, coordinates in enumerate(coordinates_list):
        if isinstance(coordinates, (int, float)):
            coord_tuple = coordinates
        elif isinstance(coordinates, (list, tuple)):
            coord_tuple = coordinates_list_to_tuple(coordinates)
        else:
            raise TypeError('must be list or tuple containing int or float')
        tmp_list[i_coord] = coord_tuple

    return tuple(tmp_list)


def sql_select_to_geolayer(pg_adress, select_request, geolayer_name=None, field_name_filter=None, bbox_extent=True, bbox_filter=None,  feature_serialize=False, feature_limit=None, feature_offset=None):
    """
    Return a geolayer that is result to SQL request

    :param pg_adress: connexion database parameters
    :param select_request: sql request that we want to return
    :return: a geolayer that is result to given SQL request.
    """
    # create view request
    sql_create_view = """CREATE OR REPLACE VIEW geoformat_temporary_view AS (
    {select_request}
    );""".format(select_request=select_request)
    # execute request
    geoformat.sql(pg_adress, sql_create_view)
    # recuperate geolayer
    # TODO add geolayers parameters
    geolayer = geoformat.ogr_layer_to_geolayer(pg_adress,
                                               layer_id='geoformat_temporary_view',
                                               field_name_filter=field_name_filter,
                                               bbox_extent=bbox_extent,
                                               bbox_filter=bbox_filter,
                                               feature_serialize=feature_serialize,
                                               feature_limit=feature_limit,
                                               feature_offset=feature_offset
                                               )
    if geolayer_name:
        geolayer['metadata']['name'] = geolayer_name
    # drop the view
    sql_drop_view = """DROP VIEW geoformat_temporary_view;"""
    geoformat.sql(pg_adress, sql_drop_view)

    return geolayer




testing_linestring = {"type": "LineString", "coordinates": ((641630, 6779369), (644087, 6779457), (645285, 6779558), (647006, 6779454), (648096, 6779214), (650977, 6778104), (651810, 6777866), (652669, 6777691), (656031, 6777581), (658330, 6776346), (661523, 6776041), (665111, 6776876), (667756, 6777208), (675574, 6773514))}
testing_point = {"type": "Point", "coordinates": (644087, 6779457)}
#testing_point = {"type": "MultiPoint", "coordinates": ((644087, 6779457), (656031, 6777581))}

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

sql_select_request = """
WITH
    geom as (
        SELECT 
        ST_GeomFromGeoJSON('{linestring}') linestring,
        ST_GeomFromGeoJSON('{point}') point
)

SELECT 
st_split(linestring, point) AS geom FROM geom""".format(linestring=json.dumps(testing_linestring), point=json.dumps(testing_point))


sql_create_table_request = """
DROP TABLE IF EXISTS test_split;
CREATE TABLE test_split AS
{sql_select_request}
""".format(sql_select_request=sql_select_request)

print(sql_select_request)

# geoformat.sql(pg, sql_create_table_request)
# geolayer = geoformat.ogr_layer_to_geolayer(pg, "test_split")

geolayer = sql_select_to_geolayer(pg, sql_select_request, bbox_extent=False)

result_geom = geolayer['features'][0]['geometry']
print('postgis return', result_geom)
# TODO delete forcing coordinates to tuple (she must be in list)
set_result = set(tuple([coordinates_list_to_tuple(geom['coordinates']) for geom in result_geom['geometries']]))

output = linestring_split_by_point(linestring=testing_linestring, point=testing_point)
print('geoform return', output)
set_output = set(tuple([coordinates_list_to_tuple(geom['coordinates']) for geom in output['geometries']]))

print('postgis set', len(set_result), set_result)
print('geoformat set', len(set_output), set_output)
if set_result == set_output:
    print('OK')
else:
    print('NOK')
# print(hash(str(output)))
# print('output', output)


