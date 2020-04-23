import struct
import warnings

from osgeo import ogr
from tests.data.geometries import POINT, MULTIPOINT, LINESTRING, MULTILINESTRING, POLYGON, MULTIPOLYGON, GEOMETRYCOLLECTION

from geoformat import multi_geometry_to_single_geometry
from geoformat import GEOFORMAT_GEOMETRY_TYPE

geometry_type_to_wkb_geometry_type = {
    'POINT': bytearray(b'\x00\x00\x00\x01'),
    'LINESTRING': bytearray(b'\x00\x00\x00\x02'),
    'POLYGON': bytearray(b'\x00\x00\x00\x03'),
    'MULTIPOINT': bytearray(b'\x00\x00\x00\x04'),
    'MULTILINESTRING': bytearray(b'\x00\x00\x00\x05'),
    'MULTIPOLYGON': bytearray(b'\x00\x00\x00\x06'),
    'GEOMETRYCOLLECTION': bytearray(b'\x00\x00\x00\x07'),
}

big_endian_wkb_geometry_type_to_geometry_type = {
    b'\x00\x00\x00\x01': 'Point',
    b'\x00\x00\x00\x02': 'LineString',
    b'\x00\x00\x00\x03': 'Polygon',
    b'\x00\x00\x00\x04': 'MultiPoint',
    b'\x00\x00\x00\x05': 'MultiLineString',
    b'\x00\x00\x00\x06': 'MultiPolygon',
    b'\x00\x00\x00\x07': 'GeometryCollection',
}

little_endian_wkb_geometry_type_to_geometry_type = {
    b'\x01\x00\x00\x00': 'Point',
    b'\x02\x00\x00\x00': 'LineString',
    b'\x03\x00\x00\x00': 'Polygon',
    b'\x04\x00\x00\x00': 'MultiPoint',
    b'\x05\x00\x00\x00': 'MultiLineString',
    b'\x06\x00\x00\x00': 'MultiPolygon',
    b'\x07\x00\x00\x00': 'GeometryCollection',
}

geo_type_to_dimension = {
    'Point': 2,
    'LineString': 2,
    'Polygon': 2,
    'MultiPoint': 2,
    'MultiLineString': 2,
    'MultiPolygon': 2,
}

def int_to_4_bytes_integer(integer_value, integer_big_endianness):

    if integer_big_endianness is True:
        struct_format = ">i"
    else:
        struct_format = "<i"

    return bytearray(struct.pack(struct_format, integer_value))


def float_to_double_8_bytes_array(float_value, float_big_endianness):

    if float_big_endianness is True:
        struct_format = ">d"
    else:
        struct_format = "<d"

    return bytearray(struct.pack(struct_format, float_value))


def double_8_bytes_to_float(double_8_bytes, endianness_big, dimension=2):

    if endianness_big is True:
        struct_format = ">{dim}d".format(dim=dimension)
    elif endianness_big is False:
        struct_format = "<{dim}d".format(dim=dimension)
    else:
        raise ValueError('big_endianess must be a bool type')

    return struct.unpack(struct_format, double_8_bytes)


def integer_4_bytes_to_int(integer_4_bytes, endianness_big):
    
    if endianness_big is True:
        struct_format = ">i"
    elif endianness_big is False:
        struct_format = "<i"
    else:
        raise ValueError('big_endianess must be a bool type')

    return struct.unpack(struct_format, integer_4_bytes)[0]


def coordinates_list_to_bytes(coordinates_list, coordinates_big_endianness=True):

    def coordinates_to_bytes(coordinates, float_big_endianness):
        (x, y) = coordinates
        x_bytes, y_bytes = float_to_double_8_bytes_array(float_value=x, float_big_endianness=float_big_endianness), \
                           float_to_double_8_bytes_array(float_value=y, float_big_endianness=float_big_endianness)

        return x_bytes + y_bytes


    first_coord = coordinates_list[0]
    if isinstance(first_coord, (list, tuple)):
        bytes_coordinates = int_to_4_bytes_integer(len(coordinates_list), integer_big_endianness=coordinates_big_endianness)
        for coord in coordinates_list:
            bytes_coordinates += coordinates_list_to_bytes(coordinates_list=coord, coordinates_big_endianness=coordinates_big_endianness)
    elif isinstance(first_coord, (float, int)):
        bytes_coordinates = coordinates_to_bytes(coordinates=coordinates_list, float_big_endianness=coordinates_big_endianness)
    else:
        raise ValueError

    return bytes_coordinates


def geometry_to_wkb(geometry, big_endianness=True):

    if big_endianness is True:
        b_endianness = b'\x00'
    else:
        b_endianness = b'\x01'

    geojson_type = geometry['type'].upper()
    multi = False
    if 'MULTI' in geojson_type:
        multi = True

    collection = False
    if geojson_type == 'GEOMETRYCOLLECTION':
        collection = True

    bytes_geo_type = geometry_type_to_wkb_geometry_type[geojson_type]
    if big_endianness is False:
        bytes_geo_type.reverse()

    if collection:
        wkb_coordinates = int_to_4_bytes_integer(integer_value=len(geometry['geometries']), integer_big_endianness=big_endianness)
        for geometry_from_collection in geometry['geometries']:
            wkb_coordinates += geometry_to_wkb(geometry=geometry_from_collection, big_endianness=big_endianness)
    elif multi:
        wkb_coordinates = int_to_4_bytes_integer(integer_value=len(geometry['coordinates']), integer_big_endianness=big_endianness)
        for single_geom in multi_geometry_to_single_geometry(geometry):
            wkb_coordinates += geometry_to_wkb(geometry=single_geom, big_endianness=big_endianness)
    else:
        wkb_coordinates = coordinates_list_to_bytes(geometry['coordinates'], coordinates_big_endianness=big_endianness)

    wkb_bytearray = b_endianness + bytes_geo_type + wkb_coordinates

    return wkb_bytearray


def under_wkb_geometry_to_coordinates(nb_coord, under_wkb, dimension, endianness_big):
    coordinates_list = [None] * nb_coord
    split_idx_list = range(0, nb_coord*dimension*8, dimension*8)
    for i_coord, start_idx in enumerate(split_idx_list):
        end_idx = start_idx + 8 * dimension
        part_coordinates_b = under_wkb[start_idx:end_idx]
        float_coordinates_list = list(double_8_bytes_to_float(double_8_bytes=part_coordinates_b,
                                                              endianness_big=endianness_big,
                                                              dimension=2))
        coordinates_list[i_coord] = float_coordinates_list

    return coordinates_list


def define_geometry_lenght_in_bytesarray(geometry_b, geometry_start_idx):
    """

    :param geometry_b:
    :param geometry_start_idx:
    :return:
    """
    # determine endian
    endianness_b = geometry_b[geometry_start_idx]
    part_big_endian = True
    if endianness_b == 1:
        part_big_endian = False
    geometry_start_idx += 1
    # determine geo type
    geometry_end_idx = geometry_start_idx + 4
    geo_type_b = geometry_b[geometry_start_idx:geometry_end_idx]
    if part_big_endian is False:
        geo_type_b = bytearray(geo_type_b)
        geo_type_b.reverse()
        geo_type_b = bytes(geo_type_b)
    geo_type = big_endian_wkb_geometry_type_to_geometry_type[geo_type_b]
    # deduce dimension
    dimension = geo_type_to_dimension[geo_type]
    geometry_start_idx = geometry_end_idx
    geometry_end_idx = geometry_end_idx + 4
    if 'Multi' in geo_type:
        geometry_idx_length = 9
        nb_part_b = geometry_b[geometry_start_idx:geometry_end_idx]
        nb_part = integer_4_bytes_to_int(integer_4_bytes=nb_part_b, endianness_big=part_big_endian)
        geometry_start_idx = geometry_end_idx
        for i_part in range(nb_part):
            length_part = define_geometry_lenght_in_bytesarray(geometry_b=geometry_b,
                                                               geometry_start_idx=geometry_start_idx)
            geometry_idx_length += length_part
            geometry_start_idx += length_part
    elif geo_type == 'Point':
        geometry_idx_length = 5 + dimension * 8
    else:
        # determine nb coordinates or rings
        nb_coordinates_or_rings_b = geometry_b[geometry_start_idx:geometry_end_idx]
        nb_coordinates_or_rings = integer_4_bytes_to_int(integer_4_bytes=nb_coordinates_or_rings_b, endianness_big=part_big_endian)
        if 'LineString' in geo_type:
            # deduce length of linestring part
            geometry_idx_length = 9 + dimension * 8 * nb_coordinates_or_rings
        elif 'Polygon' in geo_type:
            geometry_idx_length = 9  # endianess + geo_type + nb_ring
            geometry_start_idx = geometry_end_idx
            # loop on each ring
            for ring in range(nb_coordinates_or_rings):
                # deduce nb coordinates by ring
                geometry_end_idx = geometry_start_idx + 4
                nb_coordinates_b = geometry_b[geometry_start_idx:geometry_end_idx]
                nb_coordinates = integer_4_bytes_to_int(integer_4_bytes=nb_coordinates_b, endianness_big=part_big_endian)
                # deduce ring length
                ring_length = 4 + dimension * 8 * nb_coordinates # nb coordinates + length of coordinates
                geometry_idx_length += ring_length
                geometry_start_idx = geometry_start_idx + ring_length
        else:
            raise('geo type not valid')

    return geometry_idx_length


def wkb_to_geojson(wkb_geometry):

    endianness_b = wkb_geometry[0]
    if endianness_b == 0:
        endianness_big = True
    elif endianness_b == 1:
        endianness_big = False
    else:
        raise ValueError('wkb format must begin by \x00 for BIG or \x01 for LITTLE endianness')

    geo_type_b = wkb_geometry[1:5]
    if endianness_big is True:
        geo_type = big_endian_wkb_geometry_type_to_geometry_type[geo_type_b]
    else:
        # TODO use reverse()
        geo_type = little_endian_wkb_geometry_type_to_geometry_type[geo_type_b]

    # determine dimension # TODO add other geometries with warning because geoformat just use 7 geometries type
    dimension = 2

    return_geometry = {'type': geo_type}
    start_idx = 5
    end_idx = start_idx + 4
    if geo_type == 'GeometryCollection':
        nb_geometries_b = wkb_geometry[start_idx:end_idx]
        nb_geometries = integer_4_bytes_to_int(integer_4_bytes=nb_geometries_b, endianness_big=endianness_big)
        start_idx = end_idx
        geometries_list = [None] * nb_geometries
        for idx_geometry in range(nb_geometries):
            # get length of geometry in collection (in bytes)
            geometry_in_collection_length = define_geometry_lenght_in_bytesarray(geometry_b=wkb_geometry,
                                                                                 geometry_start_idx=start_idx)
            end_idx = start_idx + geometry_in_collection_length
            # create geometry in collection
            geometry_in_collection_b = wkb_geometry[start_idx:end_idx]
            geometry_in_collection = wkb_to_geojson(geometry_in_collection_b)
            # add geometry in geometries_list
            geometries_list[idx_geometry] = geometry_in_collection
            # reset start idx
            start_idx = end_idx
        # add geometries
        return_geometry['geometries'] = geometries_list
    else:
        if 'Multi' in geo_type:
            # idx for nb geometries (4 bytes)
            end_idx = start_idx + 4
            nb_geometries_b = wkb_geometry[start_idx:end_idx]
            nb_geometries = integer_4_bytes_to_int(integer_4_bytes=nb_geometries_b, endianness_big=endianness_big)
            coordinates_list = [None] * nb_geometries
            # idx for geometroes
            start_idx = end_idx
            for i in range(nb_geometries):
                # get length of geometry
                geometry_idx_length = define_geometry_lenght_in_bytesarray(geometry_b=wkb_geometry,
                                                                           geometry_start_idx=start_idx)
                end_idx = start_idx + geometry_idx_length
                slice_geom_b = wkb_geometry[start_idx:end_idx]
                slice_geom = wkb_to_geojson(slice_geom_b)
                coordinates_list[i] = slice_geom['coordinates']
                # reset start_idx for next geometry
                start_idx = end_idx
        elif geo_type == 'Point':
            x_y_b = wkb_geometry[start_idx:]
            coordinates = double_8_bytes_to_float(double_8_bytes=x_y_b, endianness_big=endianness_big, dimension=dimension)
            coordinates_list = list(coordinates)
        else:
            count_b = wkb_geometry[start_idx:end_idx]
            count = integer_4_bytes_to_int(count_b, endianness_big=endianness_big)
            if geo_type == 'LineString':
                len_bytes = count * 8 * dimension
                start_idx = end_idx
                end_idx = start_idx + len_bytes
                under_wkb_geometry = wkb_geometry[start_idx:end_idx]
                coordinates_list = under_wkb_geometry_to_coordinates(nb_coord=count, under_wkb=under_wkb_geometry,
                                                                     dimension=dimension, endianness_big=endianness_big)
            if geo_type == 'Polygon':
                ring_list = [None] * count
                for i in range(count):
                    start_idx = end_idx
                    end_idx = start_idx + 4
                    nb_coordinates_b = wkb_geometry[start_idx:end_idx]
                    nb_coordinates_or_rings = integer_4_bytes_to_int(nb_coordinates_b, endianness_big=endianness_big)
                    len_bytes = nb_coordinates_or_rings * 8 * dimension
                    start_idx = end_idx
                    end_idx = start_idx + len_bytes
                    under_wkb_geometry = wkb_geometry[start_idx:end_idx]
                    coordinates_list = under_wkb_geometry_to_coordinates(nb_coord=nb_coordinates_or_rings, under_wkb=under_wkb_geometry,
                                                                         dimension=dimension,
                                                                         endianness_big=endianness_big)
                    ring_list[i] = coordinates_list

                coordinates_list = ring_list

        # add coordines to geom
        return_geometry['coordinates'] = coordinates_list

    return return_geometry

def testing_geom(input_geometry):
    
    print(input_geometry)
    no_error = True
    geometry_wkb_big_endian = geometry_to_wkb(geometry=input_geometry, big_endianness=True)
    if not geometry_wkb_big_endian:
        no_error = False
        warnings.warn('geometry_to_wkb -> big endian NOK')
    geometry_wkb_little_endian = geometry_to_wkb(geometry=input_geometry, big_endianness=False)
    if not geometry_wkb_little_endian:
        no_error = False
        warnings.warn('geometry_to_wkb -> little endian NOK')
    # convert in OGR geom
    ogr_geom_big_endian = ogr.CreateGeometryFromWkb(geometry_wkb_big_endian)
    if not ogr_geom_big_endian:
        no_error = False
        warnings.warn('CreateGeometryFromWkb -> big endian NOK ')
    ogr_geom_little_endian = ogr.CreateGeometryFromWkb(geometry_wkb_little_endian)
    if not ogr_geom_little_endian:
        no_error = False
        warnings.warn('CreateGeometryFromWkb -> little endian NOK ')

    # convert in geoformat geom
    geometry_from_big = wkb_to_geojson(geometry_wkb_big_endian)
    if not geometry_from_big:
        no_error = False
        warnings.warn('wkb_to_geojson > big endian NOK')
    geometry_from_little = wkb_to_geojson(geometry_wkb_little_endian)
    if not geometry_from_little:
        no_error = False
        warnings.warn('wkb_to_geojson > big little NOK')

    # convert in OGR geom
    ogr_geom_big_endian = ogr.CreateGeometryFromJson(str(geometry_from_big))
    if not ogr_geom_big_endian:
        no_error = False
        warnings.warn('CreateGeometryFromJson -> big endian NOK')
    ogr_geom_little_endian = ogr.CreateGeometryFromJson(str(geometry_from_little))
    if not ogr_geom_little_endian:
        no_error = False
        warnings.warn('CreateGeometryFromJson -> little endian NOK')

    if no_error:
        return '{geometry_type} OK'.format(geometry_type=input_geometry['type'])
    else:
        return warnings.warn('{geometry_type} NOK'.format(geometry_type=input_geometry['type']))

if __name__ == '__main__':
    # print(POINT)
    # point_wkb = geometry_to_wkb(POINT)
    # point_ogr = ogr.CreateGeometryFromWkb(point_wkb)
    # if point_ogr:
    #     if eval(point_ogr.ExportToJson()) == POINT:
    #         print('convert to wkb OK')
    #         point_ogr_wkb = point_ogr.ExportToWkb()
    #         if wkb_to_geojson(point_ogr_wkb) == POINT:
    #             print('convert to geometry OK')


    # print(LINESTRING)
    # linestring_wkb = geometry_to_wkb(LINESTRING)
    # linestring_ogr = ogr.CreateGeometryFromWkb(linestring_wkb)
    # if linestring_ogr:
    #     if eval(linestring_ogr.ExportToJson()) == LINESTRING:
    #         print('convert to wkb OK')
    #         linestring_ogr_wkb = linestring_ogr.ExportToWkb()
    #         if wkb_to_geojson(linestring_wkb) == LINESTRING:
    #             print('convert to geometry OK')
    # 
    # print(POLYGON)
    # polygon_wkb = geometry_to_wkb(POLYGON)
    # polygon_ogr = ogr.CreateGeometryFromWkb(polygon_wkb)
    # if polygon_ogr:
    #     if eval(polygon_ogr.ExportToJson()) == POLYGON:
    #         print('convert to wkb  OK')
    #         polygon_ogr_wkb = polygon_ogr.ExportToWkb()
    #         if wkb_to_geojson(polygon_wkb) == POLYGON:
    #             print('convert to geometry OK')
    # 
    # print(MULTIPOINT)
    # multipoint_wkb = geometry_to_wkb(MULTIPOINT)
    # multipoint_ogr = ogr.CreateGeometryFromWkb(multipoint_wkb)
    # if multipoint_ogr:
    #     if eval(multipoint_ogr.ExportToJson()) == MULTIPOINT:
    #         print('convert to wkb OK')
    #         multipoint_ogr_wkb = multipoint_ogr.ExportToWkb()
    #         if wkb_to_geojson(multipoint_ogr_wkb) == MULTIPOINT:
    #             print('convert to geometry OK')
    # 
    # 
    # print(MULTILINESTRING)
    # multilinestring_wkb = geometry_to_wkb(MULTILINESTRING)
    # multilinestring_ogr = ogr.CreateGeometryFromWkb(multilinestring_wkb)
    # if multilinestring_ogr:
    #     if eval(multilinestring_ogr.ExportToJson()) == MULTILINESTRING:
    #         print('convert to wkb OK')
    #         multilinestring_ogr_wkb = multilinestring_ogr.ExportToWkb()
    #         if wkb_to_geojson(multilinestring_ogr_wkb) == MULTILINESTRING:
    #             print('convert to geometry OK')
    # 
    # print(MULTIPOLYGON)
    # multipolygon_wkb = geometry_to_wkb(MULTIPOLYGON)
    # multipolygon_ogr = ogr.CreateGeometryFromWkb(multipolygon_wkb)
    # if multipolygon_ogr:
    #     if eval(multipolygon_ogr.ExportToJson()) == MULTIPOLYGON:
    #         print('convert to wkb OK')
    #         multipolygon_ogr_wkb = multipolygon_ogr.ExportToWkb()
    #         if wkb_to_geojson(multipolygon_ogr_wkb) == MULTIPOLYGON:
    #             print('convert to geometry OK')
    # 
    # print(GEOMETRYCOLLECTION)
    # geometrycollection_wkb = geometry_to_wkb(GEOMETRYCOLLECTION)
    # geometrycollection_ogr = ogr.CreateGeometryFromWkb(geometrycollection_wkb)
    # if geometrycollection_ogr:
    #     if eval(geometrycollection_ogr.ExportToJson()) == GEOMETRYCOLLECTION:
    #         print('convert to wkb OK')
    #         geometrycollection_ogr_wkb = geometrycollection_ogr.ExportToWkb()
    #         if wkb_to_geojson(geometrycollection_ogr_wkb) == GEOMETRYCOLLECTION:
    #             print('convert to geometry OK')

    print(testing_geom(POINT))
    print(testing_geom(LINESTRING))
    print(testing_geom(POLYGON))
    print(testing_geom(MULTIPOINT))
    print(testing_geom(MULTILINESTRING))
    print(testing_geom(MULTIPOLYGON))
    print(testing_geom(GEOMETRYCOLLECTION))

    #
    # import time
    # #import shapely
    # from shapely.geometry import shape
    # from shapely.wkb import dumps
    #
    #
    #
    #
    #
    # it = 100000
    # now = time.time()
    # for i in range(it):
    #     point_ogr.ExportToJson()
    #     linestring_ogr.ExportToJson()
    #     polygon_ogr.ExportToJson()
    #     multipoint_ogr.ExportToJson()
    #     multilinestring_ogr.ExportToJson()
    #     multipolygon_ogr.ExportToJson()
    #     geometrycollection_ogr.ExportToJson()
    #
    # print('ogr', time.time()-now)
    #
    # now = time.time()
    # for i in range(it):
    #     point_shapely = shape(POINT)
    #     linestring_shapely = shape(LINESTRING)
    #     polygon_shapely = shape(POLYGON)
    #     multipoint_shapely = shape(MULTIPOINT)
    #     multilinestring_shapely = shape(MULTILINESTRING)
    #     multipolygon_shapely = shape(MULTIPOLYGON)
    #     geometrycollecion_shapely = shape(GEOMETRYCOLLECTION)
    # print('shapely geom', time.time()-now)
    #
    # now = time.time()
    # for i in range(it):
    #     dumps(point_shapely)
    #     dumps(linestring_shapely)
    #     dumps(polygon_shapely)
    #     dumps(multipoint_shapely)
    #     dumps(multilinestring_shapely)
    #     dumps(multipolygon_shapely)
    #     dumps(geometrycollecion_shapely)
    # print('shapely', time.time()-now)
    #
    # now = time.time()
    # for i in range(it):
    #     geometry_to_wkb(POINT)
    #     geometry_to_wkb(LINESTRING)
    #     geometry_to_wkb(POLYGON)
    #     geometry_to_wkb(MULTIPOINT)
    #     geometry_to_wkb(MULTILINESTRING)
    #     geometry_to_wkb(MULTIPOLYGON)
    #     geometry_to_wkb(GEOMETRYCOLLECTION)
    # print('geoformat', time.time()-now)
