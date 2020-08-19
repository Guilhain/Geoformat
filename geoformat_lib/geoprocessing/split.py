from geoformat_lib.geoprocessing.connectors.operations import (
    coordinates_to_point,
    coordinates_to_segment
)
from geoformat_lib.geoprocessing.connectors.predicates import (
    point_intersects_segment,
    point_intersects_segment_with_precision
)

from geoformat_lib.conversion.geometry_conversion import (
    single_geometry_to_multi_geometry,
    multi_geometry_to_single_geometry
)
from geoformat_lib.conversion.segment_conversion import segment_list_to_linestring


def segment_split_by_point(segment, point):
    """
    This function return a generator with split segments if point intersects it. If not the full segment is yield

    :param segment:
    :param point:
    :return:
    """
    # if point intersects segment
    if point_intersects_segment(point, segment):
        point_begin_segment = segment[0]
        point_end_segment = segment[1]
        # if point is not in segment extremities
        if point != point_begin_segment and point != point_end_segment:
            segment_a = point_begin_segment, point
            segment_b = point, point_end_segment
            yield segment_a
            yield segment_b


def linestring_split_by_point(linestring, point, precision=None, bbox=True):
    # TODO 1/ add precision consideration [DONE]
    # TODO 2/ delete duplicate points (if exists)
    # TODO 3/ optimize filter point intersection bbox _linestring
    # TODO 4/ optimize with segment that intersects points

    # transform point and linestring to multipoint and multilinestring
    multilinestring = single_geometry_to_multi_geometry(linestring)
    multi_point = single_geometry_to_multi_geometry(point)

    for _point in coordinates_to_point(multi_point['coordinates']):
        segment_list_splited = []
        for _linestring in multi_geometry_to_single_geometry(multilinestring):
            # create a separation for new linestring
            segment_list_splited.append([])

            for segment in coordinates_to_segment(_linestring['coordinates']):
                intersects_parameters = {
                    'point': _point,
                    'segment': segment
                }
                if precision:
                    intersects_parameters['precision'] = precision
                    intersects_function = point_intersects_segment_with_precision
                else:
                    intersects_function = point_intersects_segment

                if intersects_function(**intersects_parameters):
                    # point to cut can be :
                    #   1. on segment (we split the segment and create a cutting separation in segment_list_splited )
                    #   2. at extremity point of segment (segment is preserve but a cutting sepration must be done with
                    #   next segment)
                    point_at_extremity = True
                    for i_split, splited_segment in enumerate(segment_split_by_point(segment, _point)):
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
                            if _point == segment[0] and segment[0] == segment_list_splited[-1][-1][1]:
                                segment_list_splited.append([])
                        segment_list_splited[-1].append(segment)
                else:
                    segment_list_splited[-1].append(segment)

        # rebuild new multilinestring with cutted linestring
        multilinestring = {'type': 'MultiLinestring', 'coordinates': []}
        for segment_list in segment_list_splited:
            __linestring = segment_list_to_linestring(segment_list, bbox=False)
            multilinestring['coordinates'].append(__linestring['coordinates'])

    # prepare return
    geometries_to_return = []
    for ___linestring in multi_geometry_to_single_geometry(multilinestring):
        geometries_to_return.append(___linestring)

    return {'type': 'GeometryCollection', 'geometries': geometries_to_return}