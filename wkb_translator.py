import struct
from osgeo import ogr

geojson_type_to_wkb_type = {
    'POINT': bytearray(b'\x00\x00\x00\x01'),
    'LINESTRING': bytearray(b'\x00\x00\x00\x02'),
    'POLYGON': bytearray(b'\x00\x00\x00\x03'),
    'MULTIPOINT': bytearray(b'\x00\x00\x00\x04'),
    'MULTILINESTRING': bytearray(b'\x00\x00\x00\x05'),
    'MULTIPOLGYON': bytearray(b'\x00\x00\x00\x06'),
    'GEOMETRYCOLLECTION': bytearray(b'\x00\x00\x00\x07'),
}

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
        pass
        #for coord in coordinates_list:

    elif isinstance(first_coord, (float, int)):
        bytes_coordinates = coordinates_to_bytes(coordinates=coordinates_list, float_endianness=coordinates_endianness)

    return bytes_coordinates


def geosjon_to_wkb(geojson, endianness='BIG'):

    endianness = endianness.upper()
    if endianness == 'BIG':
        b_endianess = b'\x00'
    elif endianness == 'LITTLE':
        b_endianess = b'\x01'
    else:
        raise ValueError('endianness value must be "BIG" or "LITTLE"')

    geojson_type = geojson['type'].upper()
    bytes_geo_type = geojson_type_to_wkb_type[geojson_type]
    if endianness == 'LITTLE':
        bytes_geo_type.reverse()

    coordinates_list = geojson['coordinates']
    wkb_coordinates = coordinates_list_to_bytes(coordinates_list, coordinates_endianness=endianness)
    wkb_bytearray = b_endianess + bytes_geo_type + wkb_coordinates

    return wkb_bytearray



def wkb_to_geojson():
    pass


if __name__ == '__main__':
    point = {"type": "Point", "coordinates": [1.0, 0.0]}
    point_wkb = geosjon_to_wkb(point, endianness='BIG')
    print(point_wkb.hex())
    print(ogr.CreateGeometryFromWkb(point_wkb))