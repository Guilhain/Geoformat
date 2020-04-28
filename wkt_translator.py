import time

from tests.data.geometries import POINT, LINESTRING, POLYGON, MULTIPOINT, MULTILINESTRING, MULTIPOLYGON, GEOMETRYCOLLECTION, POINT_WKT, LINESTRING_WKT, POLYGON_WKT, MULTIPOINT_WKT, MULTIPOINT_2_WKT, MULTILINESTRING_WKT, MULTIPOLYGON_WKT, GEOMETRYCOLLECTION_WKT

from osgeo import ogr

geometry_type_to_dimension = {
    'Point': 2,
    'LineString': 2,
    'Polygon': 2,
    'MultiPoint': 2,
    'MultiLineString': 2,
    'MultiPolygon': 2,
}
upper_case_to_geometry_type = {
    'POINT': 'Point',
    'LINESTRING': 'LineString',
    'POLYGON': 'Polygon',
    'MULTIPOINT': 'MultiPoint',
    'MULTILINESTRING': 'MultiLineString',
    'MULTIPOLYGON': 'MultiPolygon',
    'GEOMETRYCOLLECTION': 'GeometryCollection'
}

def geometry_to_wkt(geometry):
    def loop_over_coordinates(coordinates_list_or_tuple, dimension=2, _coordinates_pattern=None):

        if _coordinates_pattern is None:
            _coordinates_pattern = ' '.join(['{}'] * dimension)

        if isinstance(coordinates_list_or_tuple[0], (float, int)):
            _coordinates_txt = _coordinates_pattern.format(*coordinates_list_or_tuple)
        else:  # then it's iterable data
            _coordinates_txt = ''
            for _coordinates in coordinates_list_or_tuple:
                _coordinates_txt += loop_over_coordinates(coordinates_list_or_tuple=_coordinates,
                                                          dimension=dimension,
                                                          _coordinates_pattern=coordinates_pattern) + ','
            _coordinates_txt = '(' + _coordinates_txt[:-1] + ')'

        return _coordinates_txt

    geo_type_upper = upper_case_to_geometry_type[geometry['type']]

    if geo_type_upper == 'GEOMETRYCOLLECTION':
        coordinates_txt = ''
        for _geometry in geometry['geometries']:
            coordinates_txt += geometry_to_wkt(geometry=_geometry) + ','
        coordinates_txt = '(' + coordinates_txt[:-1] + ')'
    else:
        # deduce dimension
        dimension = geometry_type_to_dimension[geometry['type']]
        # determine coordinates_pattern that is the number of dimensions of coordinates
        coordinates_pattern = ' '.join(['{}'] * dimension)
        coordinates_txt = loop_over_coordinates(coordinates_list_or_tuple=geometry['coordinates'],
                                                dimension=dimension,
                                                _coordinates_pattern=coordinates_pattern)
        if geo_type_upper == 'POINT':
            coordinates_txt = '(' + coordinates_txt + ')'
    return geo_type_upper + ' ' + coordinates_txt


def wkt_to_geometry(wkt):
    """
    Cette fonction permet de transformer une chaine de caractere au format WKT vers Guilabs et d'en dduire son txtGeoType
    """

    def float_or_int_coordinate_str(coordinate_str):

        if '.' in coordinate_str:
            coordinate = float(coordinate_str)
        else:
            coordinate = int(coordinate_str)

        return coordinate


    txtGeoType = wkt.split('(')[0].strip().upper()
    coordinates_wkt = wkt.split(wkt.split('(')[0].lstrip())[1]
    # if txtGeoType == 'POINT':
    #     txtGeoType = 1
    # elif txtGeoType == 'LINESTRING':
    #     txtGeoType = 2
    # elif txtGeoType == 'POLYGON':
    #     txtGeoType = 3
    # elif txtGeoType == 'MULTIPOINT':
    #     txtGeoType = 4
    # elif txtGeoType == 'MULTILINESTRING':
    #     txtGeoType = 5
    # elif txtGeoType == 'MULTIPOLYGON':
    #     txtGeoType = 6
    # else:
    #     raise Exception('UNKNOW GEOMETRY')
    first_deep = {'POINT', 'LINESTRING', 'POLYGON', 'MULTIPOINT', 'MULTILINESTRING'}
    second_deep = {'POINT', 'LINESTRING'}
    if txtGeoType in first_deep:
        coordinates_wkt = '(' + coordinates_wkt + ')'
        if txtGeoType in second_deep:
            coordinates_wkt = '(' + coordinates_wkt + ')'
    # for multi point without extra parenthesis
    multipoint_with_extra_parenthesis = False
    if txtGeoType == 'MULTIPOINT' and len(set(wkt[-3:])) > 1:
        coordinates_wkt = '(' + coordinates_wkt + ')'
        multipoint_with_extra_parenthesis = True

    print(wkt)
    print(coordinates_wkt)
    coordinates_wkt = coordinates_wkt.split('(((')[1].split(')))')[0]
    coordinates_list = []
    for i in range(len(coordinates_wkt.split('(('))):
        part = coordinates_wkt.split('((')[i].split('))')[0]
        coordinates_list.append([])
        for j in range(len(part.split('('))):
            underPart = part.split('(')[j].split(')')[0].replace(', ', ',')
            coordinates_list[i].append([])
            for k in range(len(underPart.split(','))):
                coord = underPart.split(',')[k].split(',')[0]
                coord = coord.split(' ')
                x = float_or_int_coordinate_str(coord[0])
                y = float_or_int_coordinate_str(coord[1])
                coordinates = [x, y]
                coordinates_list[i][j].append(coordinates)

    if txtGeoType in first_deep:
        coordinates_list = coordinates_list[0]
        if txtGeoType in second_deep:
            coordinates_list = coordinates_list[0]
    if multipoint_with_extra_parenthesis:
        coordinates_list = coordinates_list[0]

    return {'type': upper_case_to_geometry_type[txtGeoType], 'coordinates': coordinates_list}


if __name__ == '__main__':
    wkt_geometry = MULTIPOLYGON_WKT
    ogr_gometry_to_json = eval((ogr.CreateGeometryFromWkt(wkt_geometry)).ExportToJson())
    geoformat_geometry = wkt_to_geometry(wkt_geometry)
    if ogr_gometry_to_json != geoformat_geometry:
        print('NOK')
        print(ogr_gometry_to_json)
        print(geoformat_geometry)
    else:
        print('OK', geoformat_geometry)
    #
    # print('PERF TEST')
    # geometry_list = [
    #     POINT,
    #     LINESTRING,
    #     POLYGON,
    #     MULTIPOINT,
    #     MULTILINESTRING,
    #     MULTIPOLYGON,
    #     GEOMETRYCOLLECTION,
    # ]
    # for geometry in geometry_list:
    #     print('{geometry_type}_WKT = "{wkt_geometry}"'.format(geometry_type=geometry['type'].upper(),
    #                                                         wkt_geometry=geometry_to_wkt(geometry)))
    # geometry_ogr_list = [
    #     ogr.CreateGeometryFromJson(str(geometry)) for geometry in geometry_list
    # ]
    # it = 10000
    # now = time.time()
    # for i in range(it):
    #     for geometry in geometry_list:
    #         geometry_to_wkt(geometry)
    # print('geoformat geometry to wkt', time.time() - now)
    #
    # now = time.time()
    # for i in range(it):
    #     for geometry_ogr in geometry_ogr_list:
    #         geometry_ogr.ExportToWkt()
    # print('ogr geometry to wkt', time.time() - now)