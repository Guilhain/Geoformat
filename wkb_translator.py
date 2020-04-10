import struct
from osgeo import ogr
from tests.data.geometries import POINT, MULTIPOINT, LINESTRING, MULTILINESTRING, POLYGON, MULTIPOLYGON, GEOMETRYCOLLECTION

from geoformat import multi_geometry_to_single_geometry
from geoformat import GEOFORMAT_GEOMETRY_TYPE

geometry_type_to_wkb_type = {
    'POINT': bytearray(b'\x00\x00\x00\x01'),
    'LINESTRING': bytearray(b'\x00\x00\x00\x02'),
    'POLYGON': bytearray(b'\x00\x00\x00\x03'),
    'MULTIPOINT': bytearray(b'\x00\x00\x00\x04'),
    'MULTILINESTRING': bytearray(b'\x00\x00\x00\x05'),
    'MULTIPOLYGON': bytearray(b'\x00\x00\x00\x06'),
    'GEOMETRYCOLLECTION': bytearray(b'\x00\x00\x00\x07'),
}

def integer_to_integer_4_bytes_array(integer_value, integer_endianness):

    if integer_endianness == 'BIG':
        struct_format = ">i"
    elif integer_endianness == 'LITTLE':
        struct_format = "<i"
    else:
        raise ValueError('Endianness value must be BIG or LITTLE')

    return bytearray(struct.pack(struct_format, integer_value))



def float_to_double_8_bytes_array(float_value, float_endianness):

    if float_endianness == 'BIG':
        struct_format = ">d"
    elif float_endianness == 'LITTLE':
        struct_format = "<d"
    else:
        raise ValueError('Endianness value must be BIG or LITTLE')

    return bytearray(struct.pack(struct_format, float_value))

def coordinates_list_to_bytes(coordinates_list, coordinates_endianness='BIG'):

    def coordinates_to_bytes(coordinates, float_endianness):
        (x, y) = coordinates
        x_bytes, y_bytes = float_to_double_8_bytes_array(float_value=x, float_endianness=float_endianness), \
                           float_to_double_8_bytes_array(float_value=y, float_endianness=float_endianness)

        return x_bytes + y_bytes


    first_coord = coordinates_list[0]
    if isinstance(first_coord, (list, tuple)):
        bytes_coordinates = integer_to_integer_4_bytes_array(len(coordinates_list), integer_endianness=coordinates_endianness)
        for coord in coordinates_list:
            bytes_coordinates += coordinates_list_to_bytes(coordinates_list=coord, coordinates_endianness=coordinates_endianness)
    elif isinstance(first_coord, (float, int)):
        bytes_coordinates = coordinates_to_bytes(coordinates=coordinates_list, float_endianness=coordinates_endianness)
    else:
        raise ValueError

    return bytes_coordinates


def geometry_to_wkb(geometry, endianness='BIG'):

    endianness = endianness.upper()
    if endianness == 'BIG':
        b_endianness = b'\x00'
    elif endianness == 'LITTLE':
        b_endianness = b'\x01'
    else:
        raise ValueError('endianness value must be "BIG" or "LITTLE"')

    geojson_type = geometry['type'].upper()
    multi = False
    if 'MULTI' in geojson_type:
        multi = True

    collection = False
    if geojson_type == 'GEOMETRYCOLLECTION':
        collection = True

    bytes_geo_type = geometry_type_to_wkb_type[geojson_type]
    if endianness == 'LITTLE':
        bytes_geo_type.reverse()

    if collection:
        wkb_coordinates = integer_to_integer_4_bytes_array(integer_value=len(geometry['geometries']), integer_endianness=endianness)
        for geometry_from_collection in geometry['geometries']:
            wkb_coordinates += geometry_to_wkb(geometry=geometry_from_collection, endianness=endianness)
    elif multi:
        wkb_coordinates = integer_to_integer_4_bytes_array(integer_value=len(geometry['coordinates']), integer_endianness=endianness)
        for single_geom in multi_geometry_to_single_geometry(geometry):
            wkb_coordinates += geometry_to_wkb(geometry=single_geom, endianness=endianness)
    else:
        wkb_coordinates = coordinates_list_to_bytes(geometry['coordinates'], coordinates_endianness=endianness)

    wkb_bytearray = b_endianness + bytes_geo_type + wkb_coordinates

    return wkb_bytearray



def wkb_to_geojson():
    pass


if __name__ == '__main__':
    print(POINT)
    point_wkb = geometry_to_wkb(POINT)
    point_ogr = ogr.CreateGeometryFromWkb(point_wkb)
    if point_ogr:
        if eval(point_ogr.ExportToJson()) == POINT:
            print('OK', point_ogr)

    print(LINESTRING)
    linestring_wkb = geometry_to_wkb(LINESTRING)
    linestring_ogr = ogr.CreateGeometryFromWkb(linestring_wkb)
    if linestring_ogr:
        if eval(linestring_ogr.ExportToJson()) == LINESTRING:
            print('OK', linestring_ogr)

    print(POLYGON)
    polygon_wkb = geometry_to_wkb(POLYGON)
    polygon_ogr = ogr.CreateGeometryFromWkb(polygon_wkb)
    if polygon_ogr:
        if eval(polygon_ogr.ExportToJson()) == POLYGON:
            print('OK', polygon_ogr)

    print(MULTIPOINT)
    multipoint_wkb = geometry_to_wkb(MULTIPOINT)
    multipoint_ogr = ogr.CreateGeometryFromWkb(multipoint_wkb)
    if multipoint_ogr:
        if eval(multipoint_ogr.ExportToJson()) == MULTIPOINT:
            print('OK', multipoint_ogr)

    print(MULTILINESTRING)
    multilinestring_wkb = geometry_to_wkb(MULTILINESTRING)
    multilinestring_ogr = ogr.CreateGeometryFromWkb(multilinestring_wkb)
    if multipoint_ogr:
        if eval(multilinestring_ogr.ExportToJson()) == MULTILINESTRING:
            print('OK', multilinestring_ogr)

    print(MULTIPOLYGON)
    multipolygon_wkb = geometry_to_wkb(MULTIPOLYGON)
    multipolygon_ogr = ogr.CreateGeometryFromWkb(multipolygon_wkb)
    if multipolygon_ogr:
        if eval(multipolygon_ogr.ExportToJson()) == MULTIPOLYGON:
            print('OK', multipolygon_ogr)
    print(GEOMETRYCOLLECTION)
    geometrycollection_wkb = geometry_to_wkb(GEOMETRYCOLLECTION)
    geometrycollection_ogr = ogr.CreateGeometryFromWkb(geometrycollection_wkb)
    if geometrycollection_ogr:
        if eval(geometrycollection_ogr.ExportToJson()) == GEOMETRYCOLLECTION:
            print('OK', geometrycollection_ogr)



    import time
    #import shapely
    from shapely.geometry import shape
    from shapely.wkb import dumps

    point_shapely = shape(POINT)
    linestring_shapely = shape(LINESTRING)
    polygon_shapely = shape(POLYGON)
    multipoint_shapely = shape(MULTIPOINT)
    multilinestring_shapely = shape(MULTILINESTRING)
    multipolygon_shapely = shape(MULTIPOLYGON)
    geometrycollecion_shapely = shape(GEOMETRYCOLLECTION)

    it = 100000
    now = time.time()
    for i in range(it):
        point_ogr.ExportToJson()
        linestring_ogr.ExportToJson()
        polygon_ogr.ExportToJson()
        multipoint_ogr.ExportToJson()
        multilinestring_ogr.ExportToJson()
        multipolygon_ogr.ExportToJson()
        geometrycollection_ogr.ExportToJson()

    print('ogr', time.time()-now)

    now = time.time()
    for i in range(it):
        dumps(point_shapely)
        dumps(linestring_shapely)
        dumps(polygon_shapely)
        dumps(multipoint_shapely)
        dumps(multilinestring_shapely)
        dumps(multipolygon_shapely)
        dumps(geometrycollecion_shapely)
    print('shapely', time.time()-now)

    now = time.time()
    for i in range(it):
        geometry_to_wkb(POINT)
        geometry_to_wkb(LINESTRING)
        geometry_to_wkb(POLYGON)
        geometry_to_wkb(MULTIPOINT)
        geometry_to_wkb(MULTILINESTRING)
        geometry_to_wkb(MULTIPOLYGON)
        geometry_to_wkb(GEOMETRYCOLLECTION)
    print('geoformat', time.time()-now)
