import random
import struct
import warnings

from osgeo import ogr
from tests.data.geometries import POINT, MULTIPOINT, LINESTRING, MULTILINESTRING, POLYGON, MULTIPOLYGON, GEOMETRYCOLLECTION, POINT_WKB_BIG_ENDIAN, LINESTRING_WKB_BIG_ENDIAN, POLYGON_WKB_BIG_ENDIAN, MULTIPOINT_WKB_BIG_ENDIAN, MULTILINESTRING_WKB_BIG_ENDIAN, MULTIPOLYGON_WKB_BIG_ENDIAN, GEOMETRYCOLLECTION_WKB_BIG_ENDIAN, MULTIPOINT_WKB_VARYING_ENDIAN, MULTILINESTRING_WKB_VARYING_ENDIAN, MULTIPOLYGON_WKB_VARYING_ENDIAN

from geoformat import multi_geometry_to_single_geometry

import time
from shapely.geometry import shape
from shapely.wkb import dumps as wkb_dumps, loads as wkb_loads


def geometry_to_wkb(geometry, endian_big=True):
    """
    Transform geoformat geometry (or geojson like geometry) to wkb geometry.
    Optionally you can choose the output endian.

    :param geometry: geoformat geometry (or geojson like geometry)
    :param endian_big: True if output big endian / False if output little endian.
    :return: output bytes geometry in wkb format
    """

    def int_to_4_bytes_integer(integer_value, integer_endian_big=True):
        """
        make translation between int type value to 4 bytes value.
        Optionally you can choose output bytes endian

        :param integer_value: integer value
        :param integer_endian_big: True if output big endian / False if output little endian
        :return: input value in 4 bytes
        """
        if integer_endian_big is True:
            struct_format = ">i"
        else:
            struct_format = "<i"

        return bytearray(struct.pack(struct_format, integer_value))

    def float_to_double_8_bytes_array(float_value, float_big_endian=True):
        """
        Make translation between float type value to 8 bytes value.
        Optionally you can choose output bytes endian

        :param float_value: float value
        :param float_big_endian: True if output big endian / False if output little endian
        :return: input value in 8 bytes
        """
        if float_big_endian is True:
            struct_format = ">d"
        else:
            struct_format = "<d"

        return bytearray(struct.pack(struct_format, float_value))

    def coordinates_list_to_bytes(coordinates_list, coordinates_big_endian=True):
        """
        Transform a list of coordinates to bytes value.
        Optionally you can choose the output endian.

        :param coordinates_list: list of coordinates.
        :param coordinates_big_endian: True if output big endian / False if output little endian.
        :return: coordinates in bytes value.
        """

        def coordinates_to_bytes(coordinates, float_big_endian=True):
            """
            Transform coordinates to bytes.
            Optionally you can choose the output endian.

            :param coordinates:
            :param float_big_endian:
            :return: coordinates in bytes value.
            """
            (x, y) = coordinates
            x_bytes = float_to_double_8_bytes_array(float_value=x, float_big_endian=float_big_endian)
            y_bytes = float_to_double_8_bytes_array(float_value=y, float_big_endian=float_big_endian)

            return x_bytes + y_bytes

        first_coord = coordinates_list[0]
        if isinstance(first_coord, (list, tuple)):
            bytes_coordinates = int_to_4_bytes_integer(len(coordinates_list), integer_endian_big=coordinates_big_endian)
            for coord in coordinates_list:
                bytes_coordinates += coordinates_list_to_bytes(coordinates_list=coord,
                                                               coordinates_big_endian=coordinates_big_endian)
        elif isinstance(first_coord, (float, int)):
            bytes_coordinates = coordinates_to_bytes(coordinates=coordinates_list,
                                                     float_big_endian=coordinates_big_endian)
        else:
            raise ValueError

        return bytes_coordinates

    # START geometry_to_wkb
    geometry_type_to_wkb_geometry_type = {
        'POINT': b'\x00\x00\x00\x01',
        'LINESTRING': b'\x00\x00\x00\x02',
        'POLYGON': b'\x00\x00\x00\x03',
        'MULTIPOINT': b'\x00\x00\x00\x04',
        'MULTILINESTRING': b'\x00\x00\x00\x05',
        'MULTIPOLYGON': b'\x00\x00\x00\x06',
        'GEOMETRYCOLLECTION': b'\x00\x00\x00\x07',
    }

    if endian_big is True:
        b_endian = b'\x00'
    else:
        b_endian = b'\x01'

    geojson_type = geometry['type'].upper()
    multi = False
    if 'MULTI' in geojson_type:
        multi = True

    collection = False
    if geojson_type == 'GEOMETRYCOLLECTION':
        collection = True

    bytes_geo_type = bytearray(geometry_type_to_wkb_geometry_type[geojson_type])
    if endian_big is False:
        bytes_geo_type.reverse()

    if collection:
        wkb_coordinates = int_to_4_bytes_integer(integer_value=len(geometry['geometries']),
                                                 integer_endian_big=endian_big)
        for geometry_from_collection in geometry['geometries']:
            wkb_coordinates += geometry_to_wkb(geometry=geometry_from_collection, endian_big=endian_big)
    elif multi:
        wkb_coordinates = int_to_4_bytes_integer(integer_value=len(geometry['coordinates']),
                                                 integer_endian_big=endian_big)
        for single_geom in multi_geometry_to_single_geometry(geometry):
            wkb_coordinates += geometry_to_wkb(geometry=single_geom, endian_big=endian_big)
    else:
        wkb_coordinates = coordinates_list_to_bytes(geometry['coordinates'], coordinates_big_endian=endian_big)

    wkb_bytearray = b_endian + bytes_geo_type + wkb_coordinates

    return wkb_bytearray


def wkb_to_geometry(wkb_geometry):
    """
    Transform wkb bytes geometry to geoformat (geojson like) geometry

    :param wkb_geometry: input wkb bytes
    :return: geoformat geometry (geojson like)
    """

    def double_8_bytes_to_float(double_8_bytes, double_big_endian, double_dimension=2):
        """
        Make translation between dimension * 8 bytes value to float type value.
        You have to give the endian of data and dimension of coordinates.

        :param double_8_bytes: coordinates value in 8 bytes
        :param double_big_endian: the endian order of your bytes
        :param double_dimension: number of dimension (default 2) for your coordinates
        :return: float tuple of coordinates
        """
        if double_big_endian is True:
            struct_format = ">{dim}d".format(dim=double_dimension)
        elif double_big_endian is False:
            struct_format = "<{dim}d".format(dim=double_dimension)
        else:
            raise ValueError('endian_big must be a bool type')

        return struct.unpack(struct_format, double_8_bytes)

    def integer_4_bytes_to_int(integer_4_bytes, integer_endian_big):
        """
        Make translation between integer 4 bytes value to integer type value.
        You have to give the endian of data and double_dimension of coordinates.

        :param integer_4_bytes: coordinates value in 8 bytes
        :param integer_endian_big: the endian of your bytes
        :return: float tuple of coordinates
        """
        if integer_endian_big is True:
            struct_format = ">i"
        elif integer_endian_big is False:
            struct_format = "<i"
        else:
            raise ValueError('endian_big must be a bool type')

        return struct.unpack(struct_format, integer_4_bytes)[0]

    def define_geometry_lenght_in_bytesarray(geometry_b, geometry_start_idx):
        """
        Return the geometry length (in number of bytes).

        :param geometry_b: geometry in wkb.
        :param geometry_start_idx: start index of geometrie in geometry_b.
        :return: length in integer.
        """
        # determine endian
        endian_b = geometry_b[geometry_start_idx]
        part_big_endian = True
        if endian_b == 1:
            part_big_endian = False
        geometry_start_idx += 1
        # determine geo type
        geometry_end_idx = geometry_start_idx + 4
        _geo_type_b = geometry_b[geometry_start_idx:geometry_end_idx]
        if part_big_endian is False:
            _geo_type_b = bytearray(_geo_type_b)
            _geo_type_b.reverse()
            _geo_type_b = bytes(_geo_type_b)
        _geo_type = big_endian_wkb_geometry_type_to_geometry_type[_geo_type_b]
        # deduce double_dimension
        _dimension = geo_type_to_dimension[_geo_type]
        geometry_start_idx = geometry_end_idx
        geometry_end_idx = geometry_end_idx + 4
        if 'Multi' in _geo_type:
            _geometry_idx_length = 9
            nb_part_b = geometry_b[geometry_start_idx:geometry_end_idx]
            nb_part = integer_4_bytes_to_int(integer_4_bytes=nb_part_b, integer_endian_big=part_big_endian)
            geometry_start_idx = geometry_end_idx
            for i_part in range(nb_part):
                length_part = define_geometry_lenght_in_bytesarray(geometry_b=geometry_b,
                                                                   geometry_start_idx=geometry_start_idx)
                _geometry_idx_length += length_part
                geometry_start_idx += length_part
        elif _geo_type == 'Point':
            _geometry_idx_length = 5 + _dimension * 8
        else:
            # determine nb coordinates or rings
            _nb_coordinates_or_rings_b = geometry_b[geometry_start_idx:geometry_end_idx]
            _nb_coordinates_or_rings = integer_4_bytes_to_int(integer_4_bytes=_nb_coordinates_or_rings_b,
                                                              integer_endian_big=part_big_endian)
            if 'LineString' in _geo_type:
                # deduce length of linestring part
                _geometry_idx_length = 9 + _dimension * 8 * _nb_coordinates_or_rings
            elif 'Polygon' in _geo_type:
                _geometry_idx_length = 9  # endian + _geo_type + nb_ring
                geometry_start_idx = geometry_end_idx
                # loop on each ring
                for ring in range(_nb_coordinates_or_rings):
                    # deduce nb coordinates by ring
                    geometry_end_idx = geometry_start_idx + 4
                    _nb_coordinates_b = geometry_b[geometry_start_idx:geometry_end_idx]
                    _nb_coordinates = integer_4_bytes_to_int(integer_4_bytes=_nb_coordinates_b,
                                                             integer_endian_big=part_big_endian)
                    # deduce ring length
                    ring_length = 4 + _dimension * 8 * _nb_coordinates  # nb coordinates + length of coordinates
                    _geometry_idx_length += ring_length
                    geometry_start_idx = geometry_start_idx + ring_length
            else:
                raise Exception('geo type not valid')

        return _geometry_idx_length

    def get_coordinates_list_from_wkb_geometry(wkb_coordinates, nb_coord, wkb_dimension, wkb_endian_big=True):
        """
        Determine coordinates list from wkb coordinates. To do that we need the wkb coordinates, the number of
        coordinates and their number of dimensions.
        Optionally you can choose the output endian.

        :param wkb_coordinates: coordinates in wkb
        :param nb_coord: number of coordinates
        :param wkb_dimension: number of dimensions in wkb coordinates
        :param wkb_endian_big: True if output big endian / False if output little endian.
        :return: coordinates list
        """
        _coordinates_list = [None] * nb_coord
        split_idx_list = range(0, nb_coord * wkb_dimension * 8, wkb_dimension * 8)
        for i_coord, _start_idx in enumerate(split_idx_list):
            _end_idx = _start_idx + 8 * wkb_dimension
            part_coordinates_b = wkb_coordinates[_start_idx:_end_idx]
            float_coordinates_list = list(double_8_bytes_to_float(double_8_bytes=part_coordinates_b,
                                                                  double_big_endian=wkb_endian_big,
                                                                  double_dimension=2))
            _coordinates_list[i_coord] = float_coordinates_list

        return _coordinates_list

    # START wkb_to_geometry
    big_endian_wkb_geometry_type_to_geometry_type = {
        b'\x00\x00\x00\x01': 'Point',
        b'\x00\x00\x00\x02': 'LineString',
        b'\x00\x00\x00\x03': 'Polygon',
        b'\x00\x00\x00\x04': 'MultiPoint',
        b'\x00\x00\x00\x05': 'MultiLineString',
        b'\x00\x00\x00\x06': 'MultiPolygon',
        b'\x00\x00\x00\x07': 'GeometryCollection',
    }
    geo_type_to_dimension = {
        'Point': 2,
        'LineString': 2,
        'Polygon': 2,
        'MultiPoint': 2,
        'MultiLineString': 2,
        'MultiPolygon': 2,
    }

    geometry_endian_b = wkb_geometry[0]
    if geometry_endian_b == 0:
        endian_big = True
    elif geometry_endian_b == 1:
        endian_big = False
    else:
        raise ValueError('wkb format must begin by \x00 for BIG or \x01 for LITTLE endian')

    geo_type_b = wkb_geometry[1:5]
    if endian_big is False:
        geo_type_b = bytearray(geo_type_b)
        geo_type_b.reverse()
        geo_type_b = bytes(geo_type_b)
    geo_type = big_endian_wkb_geometry_type_to_geometry_type[geo_type_b]

    return_geometry = {'type': geo_type}
    start_idx = 5
    end_idx = start_idx + 4
    if geo_type == 'GeometryCollection':
        nb_geometries_b = wkb_geometry[start_idx:end_idx]
        nb_geometries = integer_4_bytes_to_int(integer_4_bytes=nb_geometries_b, integer_endian_big=endian_big)
        start_idx = end_idx
        geometries_list = [None] * nb_geometries
        for idx_geometry in range(nb_geometries):
            # get length of geometry in collection (in bytes)
            geometry_in_collection_length = define_geometry_lenght_in_bytesarray(geometry_b=wkb_geometry,
                                                                                 geometry_start_idx=start_idx)
            end_idx = start_idx + geometry_in_collection_length
            # create geometry in collection
            geometry_in_collection_b = wkb_geometry[start_idx:end_idx]
            geometry_in_collection = wkb_to_geometry(geometry_in_collection_b)
            # add geometry in geometries_list
            geometries_list[idx_geometry] = geometry_in_collection
            # reset start idx
            start_idx = end_idx
        # add geometries
        return_geometry['geometries'] = geometries_list
    else:
        dimension = geo_type_to_dimension[geo_type]
        if 'Multi' in geo_type:
            # idx for nb geometries (4 bytes)
            end_idx = start_idx + 4
            nb_geometries_b = wkb_geometry[start_idx:end_idx]
            nb_geometries = integer_4_bytes_to_int(integer_4_bytes=nb_geometries_b, integer_endian_big=endian_big)
            start_idx = end_idx
            coordinates_list = [None] * nb_geometries
            for i_geometry in range(nb_geometries):
                # get length of geometry
                geometry_idx_length = define_geometry_lenght_in_bytesarray(geometry_b=wkb_geometry,
                                                                           geometry_start_idx=start_idx)
                end_idx = start_idx + geometry_idx_length
                slice_geom_b = wkb_geometry[start_idx:end_idx]
                slice_geom = wkb_to_geometry(slice_geom_b)
                coordinates_list[i_geometry] = slice_geom['coordinates']
                # reset start_idx for next geometry
                start_idx = end_idx
        elif geo_type == 'Point':
            x_y_b = wkb_geometry[start_idx:]
            coordinates = double_8_bytes_to_float(double_8_bytes=x_y_b,
                                                  double_big_endian=endian_big,
                                                  double_dimension=dimension)
            coordinates_list = list(coordinates)
        else:
            nb_coordinates_or_rings_b = wkb_geometry[start_idx:end_idx]
            nb_coordinates_or_rings = integer_4_bytes_to_int(integer_4_bytes=nb_coordinates_or_rings_b, 
                                                             integer_endian_big=endian_big)
            if geo_type == 'LineString':
                len_bytes = nb_coordinates_or_rings * 8 * dimension
                start_idx = end_idx
                end_idx = start_idx + len_bytes
                coordinates_in_wkb = wkb_geometry[start_idx:end_idx]
                coordinates_list = get_coordinates_list_from_wkb_geometry(nb_coord=nb_coordinates_or_rings,
                                                                          wkb_coordinates=coordinates_in_wkb,
                                                                          wkb_dimension=dimension,
                                                                          wkb_endian_big=endian_big)
            elif geo_type == 'Polygon':
                ring_list = [None] * nb_coordinates_or_rings
                for i_ring in range(nb_coordinates_or_rings):
                    start_idx = end_idx
                    end_idx = start_idx + 4
                    nb_coordinates_b = wkb_geometry[start_idx:end_idx]
                    nb_coordinates = integer_4_bytes_to_int(integer_4_bytes=nb_coordinates_b, 
                                                            integer_endian_big=endian_big)
                    len_bytes = nb_coordinates * 8 * dimension
                    start_idx = end_idx
                    end_idx = start_idx + len_bytes
                    coordinates_in_wkb = wkb_geometry[start_idx:end_idx]
                    coordinates_list = get_coordinates_list_from_wkb_geometry(nb_coord=nb_coordinates,
                                                                              wkb_coordinates=coordinates_in_wkb,
                                                                              wkb_dimension=dimension,
                                                                              wkb_endian_big=endian_big)
                    ring_list[i_ring] = coordinates_list

                coordinates_list = ring_list
            else:
                raise Exception('error on geometry type')

        # add coordines to geom
        return_geometry['coordinates'] = coordinates_list

    return return_geometry


def testing_geom(input_geometry):
    
    no_error = True
    geometry_wkb_big_endian = geometry_to_wkb(geometry=input_geometry, endian_big=True)
    if not geometry_wkb_big_endian:
        no_error = False
        warnings.warn('geometry_to_wkb -> big endian NOK')
    geometry_wkb_little_endian = geometry_to_wkb(geometry=input_geometry, endian_big=False)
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
    geometry_from_big = wkb_to_geometry(geometry_wkb_big_endian)
    if not geometry_from_big:
        no_error = False
        warnings.warn('wkb_to_geometry > big endian NOK')
    geometry_from_little = wkb_to_geometry(geometry_wkb_little_endian)
    if not geometry_from_little:
        no_error = False
        warnings.warn('wkb_to_geometry > big little NOK')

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


def testing_varying_endian(varying_wkb, geometry):
    
    if wkb_to_geometry(varying_wkb) != geometry:
        return_value = warnings.warn('wkb_to_geometry -> not working for {geometry}')
    else:
        return_value = '{geometry} varying endian OK'

    return return_value.format(geometry=geometry['type'])


if __name__ == '__main__':
    print('TEST')
    print(testing_geom(POINT))
    print(testing_geom(LINESTRING))
    print(testing_geom(POLYGON))
    print(testing_geom(MULTIPOINT))
    print(testing_geom(MULTILINESTRING))
    print(testing_geom(MULTIPOLYGON))
    print(testing_geom(GEOMETRYCOLLECTION))
    print(testing_varying_endian(MULTIPOINT_WKB_VARYING_ENDIAN, MULTIPOINT))
    print(testing_varying_endian(MULTILINESTRING_WKB_VARYING_ENDIAN, MULTILINESTRING))
    print(testing_varying_endian(MULTIPOLYGON_WKB_VARYING_ENDIAN, MULTIPOLYGON))
    print('\n')
    print('PERF TEST')

    it = 10
    geometry_list = [POINT, LINESTRING, POLYGON, MULTIPOINT, MULTILINESTRING, MULTIPOLYGON, GEOMETRYCOLLECTION]
    geometry_wkb_list = [POINT_WKB_BIG_ENDIAN, LINESTRING_WKB_BIG_ENDIAN, POLYGON_WKB_BIG_ENDIAN,
                         MULTIPOINT_WKB_BIG_ENDIAN, MULTILINESTRING_WKB_BIG_ENDIAN, MULTIPOLYGON_WKB_BIG_ENDIAN,
                         GEOMETRYCOLLECTION_WKB_BIG_ENDIAN]
    geometry_ogr_list = [ogr.CreateGeometryFromJson(str(geometry)) for geometry in geometry_list]
    geometry_shapely_list = [shape(geometry) for geometry in geometry_list]

    now = time.time()
    for i in range(it):
        for geometry in geometry_list:
            geometry_to_wkb(geometry)
    print('time to geometry_to_wkb', time.time()-now)

    now = time.time()
    for i in range(it):
        for geometry_wkb in geometry_wkb_list:
            wkb_to_geometry(geometry_wkb)
    print('time to wkb_to_geometry', time.time() - now)

    now = time.time()
    for i in range(it):
        for geometry_ogr in geometry_ogr_list:
            ogr.CreateGeometryFromJson(geometry_ogr.ExportToJson())
    print('ogr', time.time()-now)

    now = time.time()
    for i in range(it):
        for geometry_shapely in geometry_shapely_list:
            wkb_loads(wkb_dumps(geometry_shapely))

    print('shapely wkb geom', time.time()-now)

    now = time.time()
    for i in range(it):
        for geometry in geometry_list:
            wkb_to_geometry(geometry_to_wkb(geometry))
    print('geoformat', time.time()-now)

    # # create wired endian geometries
    # native_geometry = geometry_to_wkb(GEOMETRYCOLLECTION)
    # wired_geometry = native_geometry[:9]
    # for geometry_in_collection in GEOMETRYCOLLECTION['geometries']:
    #     geoformat_geom = geometry_in_collection
    #     if 'Multi' in geoformat_geom['type']:
    #         native_geometry = geometry_to_wkb(geoformat_geom)
    #         wired_geometry += native_geometry[:9]
    #         for geometry in multi_geometry_to_single_geometry(geoformat_geom):
    #             endian_big = True
    #             if random.random() > 0.5:
    #                 endian_big = False
    #             geometry_wkb = geometry_to_wkb(geometry, endian_big=endian_big)
    #             basic_geometry_wkb = geometry_to_wkb(geometry)
    #             if geometry_wkb != basic_geometry_wkb:
    #                 print('multi diffrent !')
    #             wired_geometry += geometry_wkb
    #     else:
    #         endian_big = True
    #         if random.random() > 0.5:
    #             endian_big = False
    #         geometry_wkb = geometry_to_wkb(geoformat_geom, endian_big=endian_big)
    #         basic_geometry_wkb = geometry_to_wkb(geometry)
    #         if geometry_wkb != basic_geometry_wkb:
    #             print('simple diffrent !')
    #
    #         wired_geometry += geometry_wkb
    #
    # print(native_geometry)
    # print(wired_geometry)
    # if eval((ogr.CreateGeometryFromWkb(wired_geometry)).ExportToJson()) != GEOMETRYCOLLECTION:
    #     print('error', (ogr.CreateGeometryFromWkb(wired_geometry)).ExportToJson())
    # else:
    #     print('OK', eval((ogr.CreateGeometryFromWkb(wired_geometry)).ExportToJson()))
