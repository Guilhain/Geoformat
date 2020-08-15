from geoformat_lib.geoprocessing.measure.distance import (
    euclidean_distance,
    manhattan_distance
)
from geoformat_lib.conversion.geometry_conversion import (
    geometry_to_geometry_collection
)
from geoformat_lib.geoprocessing.connectors.operations import (
    geometry_to_coordinates_list,
    coordinates_to_segment
)


def segment_length(segment, distance_type='EUCLIDEAN'):
    """
    Calculate length of a given segment
    """
    (point_a, point_b) = segment
    if distance_type.upper() == 'EUCLIDEAN':
        return euclidean_distance(point_a, point_b)
    elif distance_type.upper() == 'MANHATTAN':
        return manhattan_distance(point_a, point_b)
    else:
        print('type of distance : {distance_type} does not exists'.format(distance_type=distance_type))


def geometry_length(geometry, distance_type='EUCLIDEAN'):

    geometry = geometry_to_geometry_collection(geometry)
    if geometry:
        length = 0
        for coordinates_list in geometry_to_coordinates_list(geometry):
            for segment in coordinates_to_segment(coordinates_list):
                length += segment_length(segment, distance_type=distance_type)

        return length