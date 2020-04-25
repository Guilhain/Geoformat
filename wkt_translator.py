from tests.data.geometries import POINT, LINESTRING, POLYGON, MULTIPOINT, MULTILINESTRING, MULTIPOLYGON, GEOMETRYCOLLECTION

from osgeo import ogr
import time


def geometry_to_wkt(geometry):
    def loop_over_coordinates(coordinates_list_or_tuple, dimension=2, _coordinates_pattern=None):

        if _coordinates_pattern is None:
            _coordinates_pattern = ' '.join(['{}'] * dimension)

        if isinstance(coordinates_list_or_tuple[0], (float, int)):
            _coordinates_txt = _coordinates_pattern.format(*coordinates_list_or_tuple)
        else:
            _coordinates_txt = ''
            for _coordinates in coordinates_list_or_tuple:
                _coordinates_txt += loop_over_coordinates(coordinates_list_or_tuple=_coordinates,
                                                          dimension=dimension,
                                                          _coordinates_pattern=coordinates_pattern) + ','
            _coordinates_txt = '(' + _coordinates_txt[:-1] + ')'

        return _coordinates_txt

    upper_case_geom = {
        'Point': 'POINT',
        'LineString': 'LINESTRING',
        'Polygon': 'POLYGON',
        'MultiPoint': 'MULTIPOINT',
        'MultiLineString': 'MULTILINESTRING',
        'MultiPolygon': 'MULTIPOLYGON',
        'GeometryCollection': 'GEOMETRYCOLLECTION'
    }
    geo_type_to_dimension = {
        'Point': 2,
        'LineString': 2,
        'Polygon': 2,
        'MultiPoint': 2,
        'MultiLineString': 2,
        'MultiPolygon': 2,
    }
    geo_type_upper = upper_case_geom[geometry['type']]

    if geo_type_upper == 'GEOMETRYCOLLECTION':
        coordinates_txt = ''
        for _geometry in geometry['geometries']:
            coordinates_txt += geometry_to_wkt(geometry=_geometry) + ','
        coordinates_txt = '(' + coordinates_txt[:-1] + ')'
    else:
        # deduce dimension
        dimension = geo_type_to_dimension[geometry['type']]
        # determine coordinates_pattern that is the number of dimensions of coordinates
        coordinates_pattern = ' '.join(['{}'] * dimension)
        coordinates_txt = loop_over_coordinates(coordinates_list_or_tuple=geometry['coordinates'],
                                                dimension=dimension,
                                                _coordinates_pattern=coordinates_pattern)
        if geo_type_upper == 'POINT':
            coordinates_txt = '(' + coordinates_txt + ')'
    return geo_type_upper + ' ' + coordinates_txt


if __name__ == '__main__':
    geometry = GEOMETRYCOLLECTION
    print(ogr.CreateGeometryFromJson(str(geometry)))
    print(geometry_to_wkt(geometry))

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
    it = 10000
    now = time.time()
    for i in range(it):
        for geometry in geometry_list:
            geometry_to_wkt(geometry)
    print('geoformat geometry to wkt', time.time() - now)

    # now = time.time()
    # for i in range(it):
    #     for geometry_ogr in geometry_ogr_list:
    #         geometry_ogr.ExportToWkt()
    # print('ogr geometry to wkt', time.time() - now)