import geoformat
import copy
from operator import itemgetter


def split_segment_by_point(segment, point):
    """
    This function return a generator with splited segments if point intersects it. If not the full segment is yield

    :param segment:
    :param point:
    :return:
    """
    if geoformat.point_intersects_segment(point, segment):
        point_begin_segment = segment[0]
        point_end_segment = segment[0]
        if point == point_begin_segment or point == point_end_segment:
            yield segment
        else:
            segment_a = point_begin_segment, point
            segment_b = point, point_end_segment
            yield segment_a
            yield segment_b
    else:
        yield segment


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
    print(fake_multi_linestring)
    return geoformat.line_merge(geometry=fake_multi_linestring, bbox=bbox)


def linestring_split_by_point(linestring, point, bbox=True):

    # transform point and linestring to multipoint and multilinestring
    multilinestring = single_geom_to_multi_geom(linestring)
    multi_point = single_geom_to_multi_geom(point)

    geometries_to_return = []
    for linestring in geoformat.multi_geom_to_single_geom(multilinestring):
        # TODO filter point intersection bbox linestring
        segment_list_splited = [[]]
        for segment in geoformat.coordinates_to_segment(linestring['coordinates']):
            for _point in geoformat.coordinates_to_point(multi_point['coordinates']):
                point_to_cut = []
                if geoformat.point_intersects_segment(_point, segment):
                    point_to_cut.append(_point)
            if point_to_cut:
                # if more than 1 point we have to order points with distance begin point of segment
                if len(point_to_cut) > 1:
                    begin_point = segment[0]
                    non_sorted_point_list = [None] * len(point_to_cut)
                    for i, _point in enumerate(point_to_cut):
                        point_distance_to_begin = geoformat.euclidean_distance(begin_point, _point)
                        non_sorted_point_list[i] = (point_distance_to_begin, _point)
                    # reorder point by distance
                    point_to_cut = [__point for _point_distance_to_begin, __point in sorted(non_sorted_point_list, key=itemgetter(0))]
                # TODO (WIP) a same segment can be cut by different points
                for ___point in point_to_cut:
                    for i_split, splited_segment in enumerate(split_segment_by_point(segment, ___point)):
                        segment_list[-1].append(splited_segment)
                        if i_split == 0:
                            segment_list.append([])
                    segment = splited_segment
            else:
                segment_list[-1].append(segment)
        for segment_list in segment_list_splited:
            linestring = segment_list_to_linestring(segment_list, bbox=bbox)
            geometries_to_return.append(linestring)

    return {'type': 'GeometryCollection', 'coordinates':geometries_to_return}








segment = ((-10, -10), (10, 10))
point = (1, 1)
for segment in split_segment_by_point(segment, point):
    print(segment)


from tests.data.geometries import LINESTRING, POINT, MULTILINESTRING, MULTIPOINT

# path = 'data/FRANCE_IGN/TRONCON_ROUTE_UTF8.shp'
# geolayer = geoformat.ogr_layer_to_geolayer(path, bbox_extent=False)
# for i_i, i_feat in enumerate(geolayer['features']):
#     feature = geolayer['features'][i_feat]
#     len_feature_geometry = geoformat.geometry_length(feature['geometry'])
#     if i_i == 0:
#         max_len = len_feature_geometry
#         max_i_feat = i_feat
#     else:
#         if len_feature_geometry > max_len:
#             max_len = len_feature_geometry
#             max_i_feat = i_feat


testing_linestring = {'type': 'LineString', 'coordinates': [[641630.0, 6779369.0], [644087.0, 6779457.0], [645285.0, 6779558.0], [647006.0, 6779454.0], [648096.0, 6779214.0], [650977.0, 6778104.0], [651810.0, 6777866.0], [652669.0, 6777691.0], [656031.0, 6777581.0], [658330.0, 6776346.0], [661523.0, 6776041.0], [665111.0, 6776876.0], [667756.0, 6777208.0], [675574.0, 6773514.0]], 'bbox': (641630.0, 6773514.0, 675574.0, 6779558.0)}

# print(MULTILINESTRING)

segment_list = []
for segment in geoformat.coordinates_to_segment(testing_linestring['coordinates']):
    segment_list.append(segment)

print(testing_linestring)
# TODO : seems to have a problem with bbox in line_merge
print(segment_list_to_linestring(segment_list))

#linestring_split_by_point(linestring=MULTILINESTRING, point=MULTIPOINT)




