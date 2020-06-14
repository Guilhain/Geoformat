import time
import warnings
import ast

from geoformat_lib.geoprocessing.connectors.operations import coordinates_to_bbox
from geoformat_lib.geoprocessing.geoparameters.bbox import bbox_union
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
    """
    Convert geoformat geometry to WKT geometry.

    :param geometry:
    :return:
    """

    def loop_over_coordinates(coordinates_list_or_tuple, dimension=2, _coordinates_pattern=None):
        """

        :param coordinates_list_or_tuple:
        :param dimension:
        :param _coordinates_pattern:
        :return:
        """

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


def guilabs2WKT(geoType, xList, yList):
    """
    Cette fonction permet de transformer les listes de coordonnees Guilabs au format WKT
    geoType = est l'integer OGR correspondant a la geometry de l'objet etudie (integer)
    xList = est la liste contenant les coordonnees en X de l'objet (list)
    yList = est la liste contenant les coordonnes de Y de l'objet (list)

    return :
    une chane de caractere correspondant a la geometrie souhaitee
    """
    # Initialise
    multiPoly, multiCoord, outline, coord = '', '', '', ''
    if geoType != 6:
        xList, yList = [xList], [yList]
        if geoType == 1 or geoType == 2:
            xList, yList = [xList], [yList]
    for a in range(len(xList)):
        for b in range(len(xList[a])):
            coord = ''
            for c in range(len(xList[a][b])):
                coord = coord + str(xList[a][b][c]) + ' ' + str(yList[a][b][c]) + ','
                if c == len(xList[a][b]) - 1:
                    coord = '(' + coord[0:len(coord) - 1] + '),'
                    outline = outline + coord
                if b == len(xList[a]) - 1 and c == len(xList[a][b]) - 1:
                    multiCoord = multiCoord + '(' + outline[0:len(outline) - 1] + '),'
                    outline = ''
                if a == len(xList) - 1 and b == len(xList[a]) - 1 and c == len(xList[a][b]) - 1:
                    multiPoly = multiPoly + '(' + multiCoord[0:len(multiCoord) - 1] + ')'
    if geoType == 1:
        result = 'POINT ' + coord[0:len(coord) - 1]
    elif geoType == 2:
        result = 'LINESTRING ' + coord[0:len(coord) - 1]
    elif geoType == 3:
        result = 'Polygon ' + multiCoord[0:len(multiCoord) - 1]
    elif geoType == 4:
        result = 'MULTIPOINT ' + multiCoord[0:len(multiCoord) - 1]
    elif geoType == 5:
        result = 'MULTILINESRING ' + multiCoord[0:len(multiCoord) - 1]
    elif geoType == 6:
        result = 'MULTIPOLYGON ' + multiPoly

    return result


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


def wkt_to_geometry(wkt_geometry, bbox=True):
    """
    Make translation between wkt geometry and geoformat geometry.

    :param wkt_geometry: WKT geometry that we want to convert to geoformat geometry
    :param bbox: if we want to add bbox or not to geometry
    :return: geoformat geometry
    """

    def get_wkt_geometries_in_collection(wkt_geometries):
        """

        :param wkt_geometries:
        :return:
        """
        # make a list of allowed geometry : ordered count here (when we will use find())
        geometry_type_allowed_in_collection_ordered = ["POINT", "LINESTRING", "POLYGON", "MULTIPOINT", "MULTILINESTRING", "MULTIPOLYGON"]
        # create reversed geometry type
        reversed_geotype_list = [geotype[::-1] for geotype in geometry_type_allowed_in_collection_ordered]

        # delete starting and finishing parenthesis
        geometry_in_collection = wkt_geometries[1:-1]
        # reverse coordinates string
        coordinates_wkt_reversed = geometry_in_collection[::-1]

        geometry_in_collection_list = []
        # loop over coordinates_wkt_reversed as long their are data
        while len(coordinates_wkt_reversed) > 0:
            min_find_idx = len(coordinates_wkt_reversed)
            # loop on each reversed geotype in reversed coordinates_wkt_reversed
            for i_geotype, reversed_geotype in enumerate(reversed_geotype_list):
                # determine geotype position in coordinates_wkt_reversed
                find_idx = coordinates_wkt_reversed.find(reversed_geotype)
                # if index is superior than -1 (no match) and inferior to min_find_idx
                if -1 < find_idx <= min_find_idx:
                    min_find_idx = find_idx
                    min_geotype_reversed = reversed_geotype

            # resize index for entire geometry
            geom_idx = min_find_idx + len(min_geotype_reversed)
            # extract geometry
            reversed_geom = coordinates_wkt_reversed[:geom_idx]
            # reverse geom
            geom = reversed_geom[::-1]
            # store geom in geometry_in_collection_list
            geometry_in_collection_list.append(geom)

            # resize coordinates_wkt_reversed
            coordinates_wkt_reversed = coordinates_wkt_reversed[geom_idx+1:]

        # reverse list to have original geometries order
        geometry_in_collection_list.reverse()

        return geometry_in_collection_list

    def float_or_int_coordinate_str(coordinate_str):
        """
        Make translation between string coordinates to integer to float coordinates.
        EMPTY geometry doesn't exist in geoformat => this function return None value.

        :param coordinate_str:
        :return:
        """
        if '.' in coordinate_str:
            coordinate = float(coordinate_str)
        else:
            coordinate = int(coordinate_str)

        return coordinate

    geo_type_txt = wkt_geometry.split('(')[0].strip().upper()
    output_geometry = {'type': upper_case_to_geometry_type[geo_type_txt]}

    coordinates_wkt = wkt_geometry.split(wkt_geometry.split('(')[0].lstrip())[1]

    if geo_type_txt == 'GEOMETRYCOLLECTION':
        # retrieve in a list geometries stored in coordinates_wkt
        wkt_geometries_list = get_wkt_geometries_in_collection(coordinates_wkt)
        # convert wkt_geometry to geoformat geometries
        output_geometry["geometries"] = [None] * len(wkt_geometries_list)
        for i_geometry, wkt_geometry in enumerate(wkt_geometries_list):
            geoformat_geometry = wkt_to_geometry(wkt_geometry, bbox=bbox)
            # add bbox parameters for geometry and geometry_collection
            if bbox is True:
                geometry_bbox = coordinates_to_bbox(geoformat_geometry['coordinates'])
                geoformat_geometry['bbox'] = geometry_bbox
                if i_geometry == 0:
                    geometry_collection_bbox = geometry_bbox
                else:
                    geometry_collection_bbox = bbox_union(geometry_bbox, geometry_collection_bbox)
            # add geometry in output_geometry
            output_geometry['geometries'][i_geometry] = geoformat_geometry
        if bbox is True:
            output_geometry['bbox'] = geometry_collection_bbox
    else:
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
            format_part = part.split('))')[0]
            coordinates_ring = format_part.split('(')
            geometry_coordinates_list[i_part] = [None] * len(coordinates_ring)
            for i_ring, ring in enumerate(coordinates_ring):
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

        output_geometry['coordinates'] = geometry_coordinates_list

    return output_geometry


def test_wkt_to_geometry(wkt_geometry):
    ogr_gometry_to_json = eval((ogr.CreateGeometryFromWkt(wkt_geometry)).ExportToJson())
    geoformat_geometry = wkt_to_geometry(wkt_geometry, bbox=False)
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

    guilabs_geometry_list = [
        (1, [-115.81], [37.24]),
        (2, [8.919, 8.923], [44.4074, 44.4075]),
        (3, [[2.38, 23.194, -120.43, 2.38], [-5.21, 15.21, -20.51, -5.21]], [[57.322, -20.28, 19.15, 57.322], [23.51, -10.81, 1.51, 23.51]]),
        (4, [[-155.52], [-156.22], [-157.97]], [[19.61], [20.74], [21.46]]),
        (5, [[3.75, -130.95], [23.15, -1.35, 3.45]], [[9.25, 1.52], [-34.25, -4.65, 77.95]]),
        (6, [[[3.78, -130.91, 35.12, 3.78]], [[23.18, -1.31, 3.41, 23.18]]], [[[9.28, 1.52, 72.234, 9.28]], [[-34.29, -4.61, 77.91, -34.29]]])
    ]
    # geometry_wkt_list = [POINT_WKT, LINESTRING_WKT, POLYGON_WKT, MULTIPOINT_2_WKT, MULTILINESTRING_WKT,
    #                     MULTIPOLYGON_WKT]
    geometry_wkt_list = [POINT_WKT, LINESTRING_WKT, POLYGON_WKT, MULTIPOINT_2_WKT, MULTILINESTRING_WKT,
                         MULTIPOLYGON_WKT, GEOMETRYCOLLECTION_WKT]


    print()
    print('PERF TEST')
    geometry_list = [
        POINT,
        LINESTRING,
        POLYGON,
        MULTIPOINT,
        MULTILINESTRING,
        MULTIPOLYGON,
        GEOMETRYCOLLECTION,
    ]
    geometry_ogr_list = [
        ogr.CreateGeometryFromJson(str(geometry)) for geometry in geometry_list
    ]
    it = 100000
    now = time.time()
    print('\tGEO -> WKT')
    for i in range(it):
        for geometry in geometry_list:
            geometry_to_wkt(geometry)
    print('\t\tgeometry to wkt_geometry', time.time() - now)

    now = time.time()
    for i in range(it):
        for geometry_ogr in geometry_ogr_list:
            geometry_ogr.ExportToWkt()
    print('\t\togr to wkt_geometry', time.time() - now)

    now = time.time()
    for i in range(it):
        for guilabs_geometry in guilabs_geometry_list:
            guilabs2WKT(guilabs_geometry[0], guilabs_geometry[1], guilabs_geometry[2])
    print('\t\tguilabs to wkt_geometry', time.time() - now)

    print()
    print('\tWKT -> GEO')
    now = time.time()
    for i in range(it):
        for geometry_wkt in geometry_wkt_list:
            if geometry_wkt != GEOMETRYCOLLECTION_WKT:
                WKT2Guilabs(geometry_wkt)
    print('\t\twkt_geometry to guilabs geometry', time.time()-now)

    now = time.time()
    for i in range(it):
        for geometry_wkt in geometry_wkt_list:
            wkt_to_geometry(geometry_wkt)
    print('\t\twkt_geometry to geometry 1', time.time()-now)


    now = time.time()
    for i in range(it):
        for geometry_wkt in geometry_wkt_list:
            ogr.CreateGeometryFromWkt(geometry_wkt).ExportToJson()
    print('\t\togr wkt_geometry to geometry', time.time()-now)
