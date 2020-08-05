from geoformat_lib.geoprocessing.line_merge import line_merge


def segment_list_to_linestring(segment_list, bbox=True):
    """
    Create a linestring from a list of segment

    :param segment_list: list that contains segment(s) in it
    :param bbox: True if we want bbox
    :return: linestring or multi linestring
    """
    # transform segment to fake linestring
    fake_multi_linestring = {'type': 'MultiLinestring', 'coordinates': segment_list}

    return line_merge(geometry=fake_multi_linestring, bbox=bbox)