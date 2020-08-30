from geoformat_lib.geoprocessing.connectors.operations import coordinates_to_bbox
from geoformat_lib.geoprocessing.line_merge import line_merge


def segment_list_to_linestring(segment_list, bbox=True):
    """
    Create a linestring from a list of segment.

    :param segment_list: list that contains segment(s) in it
    :param bbox: True if we want bbox
    :return: linestring or multi linestring
    """
    # transform segment to fake linestring
    fake_multi_linestring = {'type': 'MultiLinestring', 'coordinates': segment_list}

    return line_merge(geometry=fake_multi_linestring, bbox=bbox)


def segment_list_to_linestring_v2(segment_list, bbox=True, segment_as_part=False):
    """
    Create a linestring from a list of segment.

    :param segment_list: list that contains segment(s) in it
    :param bbox: True if we want bbox
    :param segment_as_part:
                        True : each segment are treated as a part.
                        False : all segments are considered to be part of the same line (duplicate coordinates are
                        removed).
    :return: linestring or multi linestring
    """

    if segment_as_part and len(segment_list) > 1:
        linestring = {'type': 'MultiLineString', 'coordinates': segment_list}
    else:
        linestring = {'type': 'LineString', 'coordinates': []}

        linestring_coordinates = [None] * len(segment_list) * 2
        duplicate_coordinates_list = []
        for i_seg, segment in enumerate(segment_list):
            idx = i_seg * 2
            linestring_coordinates[idx] = segment[0]
            linestring_coordinates[idx+1] = segment[1]
            # verify if there is duplicate coordinates
            if linestring_coordinates[idx-1] == linestring_coordinates[idx]:
                duplicate_coordinates_list.append(idx)

        if duplicate_coordinates_list:
            # format coordinates to delete duplicate coordinates
            for idx in reversed(duplicate_coordinates_list):
                del linestring_coordinates[idx]

        # add coordinates to linestring
        linestring['coordinates'] = linestring_coordinates

    if bbox is True:
        linestring['bbox'] = coordinates_to_bbox(linestring['coordinates'])

    return linestring


if __name__ == '__main__':
    import json, time
    from tests.data.segments import (
        segment_list)



    iteration = 100000
    now = time.time()
    for it in range(iteration):
        segment_list_to_linestring(segment_list)
    print('first_functio', time.time() - now)

    now = time.time()
    for it in range(iteration):
        segment_list_to_linestring_v2(segment_list, bbox=False, segment_as_part=False)
    print('second function part False', time.time() - now)

    now = time.time()
    for it in range(iteration):
        segment_list_to_linestring_v2(segment_list, bbox=False, segment_as_part=True)
    print('second function part True', time.time() - now)


    with open('data/first_function.geojson', 'w') as first_function:
        json.dump(segment_list_to_linestring(segment_list), first_function)

    with open('data/second_function.geojson', 'w') as second_function:
        json.dump(segment_list_to_linestring_v2(segment_list, bbox=False), second_function)

    with open('data/third_function.geojson', 'w') as second_function:
        json.dump(segment_list_to_linestring_v2(segment_list, bbox=False), second_function)