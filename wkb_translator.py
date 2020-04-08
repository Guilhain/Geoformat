import struct
from osgeo import ogr
from tests.data.geometries import POINT, MULTIPOINT, LINESTRING, MULTILINESTRING, POLYGON, MULTIPOLYGON

from geoformat import GEOFORMAT_GEOMETRY_TYPE

geometry_type_to_wkb_type = {
    'POINT': bytearray(b'\x00\x00\x00\x01'),
    'LINESTRING': bytearray(b'\x00\x00\x00\x02'),
    'POLYGON': bytearray(b'\x00\x00\x00\x03'),
    'MULTIPOINT': bytearray(b'\x00\x00\x00\x04'),
    'MULTILINESTRING': bytearray(b'\x00\x00\x00\x05'),
    'MULTIPOLGYON': bytearray(b'\x00\x00\x00\x06'),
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
        print(coordinates_list)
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
        b_endianess = b'\x00'
    elif endianness == 'LITTLE':
        b_endianess = b'\x01'
    else:
        raise ValueError('endianness value must be "BIG" or "LITTLE"')

    geojson_type = geometry['type'].upper()
    bytes_geo_type = geometry_type_to_wkb_type[geojson_type]
    if endianness == 'LITTLE':
        bytes_geo_type.reverse()

    coordinates_list = geometry['coordinates']
    wkb_coordinates = coordinates_list_to_bytes(coordinates_list, coordinates_endianness=endianness)
    wkb_bytearray = b_endianess + bytes_geo_type + wkb_coordinates

    return wkb_bytearray



def wkb_to_geojson():
    pass


if __name__ == '__main__':
    # point = {"type": "Point", "coordinates": [1.0, 0.0]}
    # point_wkb = geometry_to_wkb(point, endianness='BIG')
    # print(point_wkb.hex())
    # ogr_geom = ogr.CreateGeometryFromWkb(point_wkb)
    # if ogr.CreateGeometryFromWkb(point_wkb): print(ogr_geom)

    print(POINT)
    point_wkb = geometry_to_wkb(POINT)
    point_ogr = ogr.CreateGeometryFromWkb(point_wkb)
    if point_ogr:
        print('OK', point_ogr)

    print(LINESTRING)
    linestring_wkb = geometry_to_wkb(LINESTRING)
    linestring_ogr = ogr.CreateGeometryFromWkb(linestring_wkb)
    if linestring_ogr:
        print('OK', linestring_ogr)