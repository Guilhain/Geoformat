from tests.data.geometries import POINT, LINESTRING, POLYGON, MULTIPOINT, MULTILINESTRING, MULTIPOLYGON, GEOMETRYCOLLECTION

from osgeo import ogr
import time


def geometry_to_wkt(geometry):
    def loop_over_coordinates(coordinates_list_or_tuple):
        
        if isinstance(coordinates_list_or_tuple[0], (float, int)):
            _coordinates_txt = str(coordinates_list_or_tuple)[1:-1]
            _coordinates_txt = _coordinates_txt.replace(',', '')
        else:  # isinstance(coordinates_list_or_tuple[0], (list, tuple)):
            _coordinates_txt = ''
            for _coordinates in coordinates_list_or_tuple:
                _coordinates_txt += loop_over_coordinates(_coordinates) + ','
            _coordinates_txt = '(' + _coordinates_txt[:-1] + ')'
        # else:
        #     raise Exception('coordinates_list_or_tuple must be a list or a tuple of coordinates')
        #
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
    geo_type = upper_case_geom[geometry['type']]
    if geo_type == 'GEOMETRYCOLLECTION':
        coordinates_txt = ''
        for _geometry in geometry['geometries']:
            coordinates_txt += geometry_to_wkt(geometry=_geometry) + ','
        coordinates_txt = '(' + coordinates_txt[:-1] + ')'
    else:
        coordinates_txt = loop_over_coordinates(coordinates_list_or_tuple=geometry['coordinates'])
        if geo_type == 'POINT':
            coordinates_txt = '(' + coordinates_txt + ')'
    return geo_type + ' ' + coordinates_txt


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