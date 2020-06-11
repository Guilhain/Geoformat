import time
import warnings
import ast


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
geometry_type_to_upper_case = {
    'Point': 'POINT',
    'LineString': 'LINESTRING',
    'Polygon': 'POLYGON',
    'MultiPoint': 'MULTIPOINT',
    'MultiLineString': 'MULTILINESTRING',
    'MultiPolygon': 'MULTIPOLYGON',
    'GeometryCollection': 'GEOMETRYCOLLECTION'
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

    geo_type_upper = geometry_type_to_upper_case[geometry['type']]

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


def WKT2Guilabs(wkt):
    """
    Cette fonction permet de transformer une chaine de caractere au format WKT vers Guilabs et d'en dduire son geoType
    """
    x, y = [], []
    txtGeoType, txtCoord = wkt.split('(')[0].strip().upper(), wkt.split(wkt.split('(')[0].lstrip())[1]
    if txtGeoType == 'POINT':
        geoType = 1
    elif txtGeoType == 'LINESTRING':
        geoType = 2
    elif txtGeoType == 'POLYGON':
        geoType = 3
    elif txtGeoType == 'MULTIPOINT':
        geoType = 4
    elif txtGeoType == 'MULTILINESTRING':
        geoType = 5
    elif txtGeoType == 'MULTIPOLYGON':
        geoType = 6

    if geoType == 1 or geoType == 2 or geoType == 3 or geoType == 4 or geoType == 5:
        txtCoord = '(' + txtCoord + ')'
        if geoType == 1 or geoType == 2:
            txtCoord = '(' + txtCoord + ')'

    geom = txtCoord.split('(((')[1].split(')))')[0]
    xList, yList = [], []
    for i in range(len(geom.split('(('))):
        part = geom.split('((')[i].split('))')[0]
        xList.append([]), yList.append([])
        for j in range(len(part.split('('))):
            underPart = part.split('(')[j].split(')')[0].replace(', ', ',')
            xList[i].append([]), yList[i].append([])
            for k in range(len(underPart.split(','))):
                coord = underPart.split(',')[k].split(',')[0]
                xList[i][j].append(float(coord.split(' ')[0])), yList[i][j].append(float(coord.split(' ')[1]))

    if geoType == 1 or geoType == 2 or geoType == 3 or geoType == 4 or geoType == 5:
        xList, yList = xList[0], yList[0]
        if geoType == 1 or geoType == 2:
            xList, yList = xList[0], yList[0]

    return geoType, xList, yList


def wkt_to_geometry(wkt):
    """
    Cette fonction permet de transformer une chaine de caractere au format WKT vers Guilabs et d'en dduire son geo_type_txt
    """

    def float_or_int_coordinate_str(coordinate_str):

        if '.' in coordinate_str:
            coordinate = float(coordinate_str)
        else:
            coordinate = int(coordinate_str)

        return coordinate

    geo_type_txt = wkt.split('(')[0].strip().upper()
    coordinates_wkt = wkt.split(wkt.split('(')[0].lstrip())[1]

    first_deep = {'POINT', 'LINESTRING', 'POLYGON', 'MULTIPOINT', 'MULTILINESTRING'}
    second_deep = {'POINT', 'LINESTRING', 'MULTIPOINT'}
    if geo_type_txt in first_deep:
        coordinates_wkt = '(' + coordinates_wkt + ')'
        if geo_type_txt in second_deep:
            coordinates_wkt = '(' + coordinates_wkt + ')'
    # for multi point without extra parenthesis
    multipoint_with_extra_parenthesis = False
    if geo_type_txt == 'MULTIPOINT' and set(coordinates_wkt[-4:]) == set(')'):
        coordinates_wkt = coordinates_wkt[1:-1]
        multipoint_with_extra_parenthesis = True

    coordinates_wkt = coordinates_wkt.split('(((')[1].split(')))')[0]
    coordinates_part = coordinates_wkt.split('((')
    geometry_coordinates_list = [None] * len(coordinates_part)
    for i_part, part in enumerate(coordinates_part):
        # geometry_coordinates_list.append([])
        format_part = part.split('))')[0]
        coordinates_ring = format_part.split('(')
        geometry_coordinates_list[i_part] = [None] * len(coordinates_ring)
        for i_ring, ring in enumerate(coordinates_ring):
            # geometry_coordinates_list[i_part].append([])
            ring_format = ring.split(')')[0].replace(', ', ',')
            coordinates_list = ring_format.split(',')
            geometry_coordinates_list[i_part][i_ring] = [None] * len(coordinates_list)
            for i_coord, coordinates in enumerate(coordinates_list):
                coordinates_x_y = coordinates.split(',')[0]
                coordinates_x_y = coordinates_x_y.split(' ')
                x = float_or_int_coordinate_str(coordinates_x_y[0])
                y = float_or_int_coordinate_str(coordinates_x_y[1])
                coordinates_result = [x, y]
                if multipoint_with_extra_parenthesis:
                    geometry_coordinates_list[i_part][i_ring] = coordinates_result
                else:
                    geometry_coordinates_list[i_part][i_ring][i_coord] = coordinates_result

    if geo_type_txt in first_deep:
        geometry_coordinates_list = geometry_coordinates_list[0]
        if geo_type_txt in second_deep and multipoint_with_extra_parenthesis is False:
            geometry_coordinates_list = geometry_coordinates_list[0]
            if geo_type_txt == 'POINT':
                geometry_coordinates_list = geometry_coordinates_list[0]

    return {'type': upper_case_to_geometry_type[geo_type_txt], 'coordinates': geometry_coordinates_list}


def wkt_to_geometry_2(wkt):
    """
    Cette fonction permet de transformer une chaine de caractere au format WKT vers Guilabs et d'en dduire son geo_type_txt
    """

    geo_type_txt = wkt.split('(')[0].strip().upper()
    geo_type = upper_case_to_geometry_type[geo_type_txt]
    coordinates_wkt = wkt.split(wkt.split('(')[0].lstrip())[1]
    coordinates_wkt = coordinates_wkt.replace(' ', ',').replace('(', '[').replace(')', ']')
    # coordinates_list = eval(coordinates_wkt)
    coordinates_list = ast.literal_eval(coordinates_wkt)
    # print(coordinates_list)
    geometry = {'type': geo_type, 'coordinates': coordinates_list}

    return geometry

def test_wkt_to_geometry(wkt_geometry):
    print(wkt_geometry)
    ogr_gometry_to_json = eval((ogr.CreateGeometryFromWkt(wkt_geometry)).ExportToJson())
    geoformat_geometry = wkt_to_geometry(wkt_geometry)
    if ogr_gometry_to_json != geoformat_geometry:
        message = warnings.warn('{geometry_type} : NOK'.format(geometry_type=ogr_gometry_to_json['type']))
    else:
        message = '{geometry_type} : OK'.format(geometry_type=geoformat_geometry['type'])

    return message

if __name__ == '__main__':
    print(test_wkt_to_geometry(POINT_WKT))
    print(test_wkt_to_geometry(LINESTRING_WKT))
    print(test_wkt_to_geometry(POLYGON_WKT))
    print(test_wkt_to_geometry(MULTIPOINT_WKT))
    print(test_wkt_to_geometry(MULTIPOINT_2_WKT))
    print(test_wkt_to_geometry(MULTILINESTRING_WKT))
    print(test_wkt_to_geometry(MULTIPOLYGON_WKT))
    print(test_wkt_to_geometry(GEOMETRYCOLLECTION_WKT))

    # geometry_wkt_list = [POINT_WKT, LINESTRING_WKT, POLYGON_WKT, MULTIPOINT_2_WKT, MULTILINESTRING_WKT, MULTIPOLYGON_WKT]
    #
    #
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
    # geometry_ogr_list = [
    #     ogr.CreateGeometryFromJson(str(geometry)) for geometry in geometry_list
    # ]
    # it = 100000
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
    #
    # now = time.time()
    # for i in range(it):
    #     for geometry_wkt in geometry_wkt_list:
    #         WKT2Guilabs(geometry_wkt)
    # print('wkt to guilabs geometry', time.time()-now)
    #
    # now = time.time()
    # for i in range(it):
    #     for geometry_wkt in geometry_wkt_list:
    #         wkt_to_geometry(geometry_wkt)
    # print('wkt to geometry 1', time.time()-now)
    #
    # now = time.time()
    # for i in range(it):
    #     for geometry_wkt in geometry_wkt_list:
    #         wkt_to_geometry_2(geometry_wkt)
    # print('wkt to geometry 2', time.time()-now)
    #
    # now = time.time()
    # for i in range(it):
    #     for geometry_wkt in geometry_wkt_list:
    #         ogr.CreateGeometryFromWkt(geometry_wkt).ExportToJson()
    # print('ogr wkt to geometry', time.time()-now)
