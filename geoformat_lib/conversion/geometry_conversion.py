import copy
import struct

from osgeo import ogr

from geoformat_lib.conf.geometry_variable import GEOMETRY_CODE_TO_GEOMETRY_TYPE
import geoformat_lib.conf.geometry_variable
from geoformat_lib.geoprocessing.connectors.operations import coordinates_to_bbox
from geoformat_lib.geoprocessing.geoparameters.bbox import bbox_union


def bbox_extent_to_2d_bbox_extent(bbox_extent):
    mid_idx = int(len(bbox_extent) / 2)
    bbox = (bbox_extent[0], bbox_extent[1], bbox_extent[mid_idx], bbox_extent[mid_idx + 1])

    return bbox


def geometry_type_to_2d_geometry_type(geometry_type):
    if 'POINT' in geometry_type.upper():
        new_geometry_type = 'Point'
    elif 'LINESTRING' in geometry_type.upper():
        new_geometry_type = 'Linestring'
    elif 'POLYGON' in geometry_type.upper():
        new_geometry_type = 'Polygon'
    elif 'GEOMETRY' in geometry_type.upper():
        new_geometry_type = 'Geometry'
    else:
        print("Geometry type unknown")

    if 'MULTI' in geometry_type.upper():
        new_geometry_type = 'Multi' + new_geometry_type

    return new_geometry_type


def coordinates_to_2d_coordinates(coordinates):
    def convert_to_2d(coordinates):

        if isinstance(coordinates[0][0], (int, float)):
            return tuple((coordinate[0], coordinate[1]) for coordinate in coordinates)
        elif isinstance(coordinates[0][0], (tuple, list)):
            new_coordinates = [None] * len(coordinates)
            for i_coord, under_coordinates in enumerate(coordinates):
                new_coordinates[i_coord] = convert_to_2d(under_coordinates)
            return new_coordinates
        else:
            print('error your geometry in input is not correct')

    return convert_to_2d(coordinates)


def geometry_to_2d_geometry(geometry, bbox=True):
    geometry_collection = geometry_to_geometry_collection(geometry, bbox=bbox,
                                                                    geometry_type_filter=geometry['type'])
    for i_geom, geom in enumerate(geometry_collection['geometries']):
        new_geometry_type = geometry_type_to_2d_geometry_type(geom['type'])
        new_geometry = {'type': new_geometry_type}
        new_geometry['coordinates'] = coordinates_to_2d_coordinates(geom['coordinates'])
        if bbox:
            if 'bbox' in geom:
                bbox = bbox_extent_to_2d_bbox_extent(geom['bbox'])
            else:
                bbox = coordinates_to_bbox(new_geometry['coordinates'])

            new_geometry['bbox'] = bbox

        geometry_collection['geometries'][i_geom] = new_geometry

    if geometry['type'].upper() == 'GEOMETRYCOLLECTION':
        return geometry_collection
    else:
        return geometry_collection['geometries'][0]


def envelope_to_bbox(envelope):
    """
    Convert envelope to bbox
        format (x_min, y_min, x_max, y_max)
    :param envelope:
    :return: (x_min, y_min, x_max, y_max)
    """

    return envelope[0], envelope[2], envelope[1], envelope[3]


def bbox_to_envelope(bbox):
    """
    Convert bbox to envelope
        format (x_min, x_max, y_min, y_max)
    :param bbox:
    :return: (x_min, x_max, y_min, y_max)
    """

    return bbox[0], bbox[2], bbox[1], bbox[3]


def geometry_to_geometry_collection(geometry, geometry_type_filter=None, bbox=True):
    """
    Transform a geometry to GeometryCollection
    """
    if geometry_type_filter:
        if isinstance(geometry_type_filter, str):
            geometry_type_filter = {geometry_type_filter.upper()}
        elif isinstance(geometry_type_filter, (list, tuple, set)):
            set_geom_type = set([])
            for geometry_type in geometry_type_filter:
                set_geom_type.update(set([geometry_type.upper()]))
            geometry_type_filter = set_geom_type
        else:
            print('geometry_type_filter must be a geometry type or a list of geometry type')
    else:
        geometry_type_filter = geoformat_lib.conf.geometry_variable.GEOFORMAT_GEOMETRY_TYPE

    geometry_type = geometry['type']
    if geometry_type.upper() != 'GEOMETRYCOLLECTION':
        if geometry_type.upper() in geometry_type_filter:
            geometry_collection = {'type': 'GeometryCollection', 'geometries': [geometry]}
            if bbox:
                if 'bbox' in geometry:
                    bbox = geometry['bbox']
                else:
                    bbox = coordinates_to_bbox(geometry['coordinates'])
                geometry_collection['bbox'] = bbox

            return geometry_collection
        else:
            print('geometry type non compatible with geometry in geoformat_lib :', geometry_type_filter )

    if geometry_type.upper() == 'GEOMETRYCOLLECTION':
        geometry_list = []
        if bbox:
            bbox_geometry_collection = None
        for geometry in geometry['geometries']:
            if geometry['type'].upper() in geometry_type_filter:
                if bbox:
                    if not 'bbox' in geometry:
                        bbox = coordinates_to_bbox(geometry['coordinates'])
                        if not bbox_geometry_collection:
                            bbox_geometry_collection = bbox
                        else:
                            bbox_geometry_collection = bbox_union(bbox_geometry_collection, bbox)
                        geometry['bbox'] = bbox

                geometry_list.append(geometry)
        geometry_collection = {'type': 'GeometryCollection', 'geometries': geometry_list}
        if bbox:
            geometry_collection['bbox'] = bbox_geometry_collection

        return geometry_collection


def format_coordinates(coordinates_list_tuple, format_to_type=list, precision=None, delete_duplicated_coordinates=False):
    """
    This function allow to :
        - change type of coordinate's storage
        - round coordinates
        - delete duplicate following coordinates in 

    
    :param coordinates_list_tuple: tuple or list containing coordinates
    :param format_to_type: coordinate storage data type (list (by default) or tuple)
    :param precision: desired number of decimal for coordinates
    :param delete_duplicated_coordinates: option to delete similar coordinates that follow each other
    :return: formatted coordinates
    """
    
    output_coordinates_list_tuple = [None] * len(coordinates_list_tuple)
    for i_coord, coordinates in enumerate(coordinates_list_tuple):
        if isinstance(coordinates, (int, float)):
            if precision is not None:
                coordinates = round(coordinates, precision)
            coord_tuple = coordinates
        elif isinstance(coordinates, (list, tuple)):
            coord_tuple = format_coordinates(coordinates_list_tuple=coordinates,
                                             format_to_type=format_to_type,
                                             precision=precision)

            if delete_duplicated_coordinates is True:
                if not isinstance(coord_tuple[0], (int, float)):
                    # scan list of coordinates or list of list of coordinates (don't scan coordinate list)
                    # if coordinates
                    retype_to_tuple = False
                    if isinstance(coord_tuple, tuple):
                        retype_to_tuple = True
                        coord_tuple = list(coord_tuple)

                    for i_inside_coord, inside_coordinates in enumerate(coord_tuple):
                        if i_inside_coord == 0:
                            duplicate_coordinates_idx_list = []
                        else:
                            if previous_coordinates == inside_coordinates:
                                duplicate_coordinates_idx_list.append(i_inside_coord)
                        previous_coordinates = inside_coordinates

                    # delete duplicate
                    if len(duplicate_coordinates_idx_list) > 0:
                        for idx in reversed(duplicate_coordinates_idx_list):
                            del coord_tuple[idx]
                            
                    # retype to tuple if coord_tuple is originaly a tuple
                    if retype_to_tuple is True:
                        coord_tuple = tuple(coord_tuple)

        else:
            raise TypeError('must be list or tuple containing int or float')

        # save result
        output_coordinates_list_tuple[i_coord] = coord_tuple
    
    # reformat coordinates storage type (list or tuple)
    if format_to_type:
        output_coordinates_list_tuple = format_to_type(output_coordinates_list_tuple)

    return output_coordinates_list_tuple


def multi_geometry_to_single_geometry(geometry, bbox=True):
    """
    Iterator in given geometry and send single geometry (Point, LineString, Polygon) if geometry is a multigeometry.
    Works with GeometryCollection
    """

    if geometry['type'].upper() == 'GEOMETRYCOLLECTION':
        for inside_geometry in geometry['geometries']:
            for single_geom in multi_geometry_to_single_geometry(inside_geometry, bbox=bbox):
                if bbox is True:
                    single_geom['bbox'] = coordinates_to_bbox(single_geom['coordinates'])
                yield single_geom

    elif geometry['type'].upper() in {'MULTIPOINT', 'MULTILINESTRING', 'MULTIPOLYGON'}:
        if geometry['type'].upper() == 'MULTIPOINT':
            single_geometry_type = 'Point'
        elif geometry['type'].upper() == 'MULTILINESTRING':
            single_geometry_type = 'LineString'
        else:
            single_geometry_type = 'Polygon'

        multi_coordinates = geometry['coordinates']
        for coordinates in multi_coordinates:
            output_geometry = {'type': single_geometry_type, 'coordinates': coordinates}
            if bbox is True:
                output_geometry['bbox'] = coordinates_to_bbox(coordinates)
            yield output_geometry

    else:
        output_geometry = copy.deepcopy(geometry)
        if bbox is True:
            if 'bbox' not in geometry:
                output_geometry['bbox'] = coordinates_to_bbox(output_geometry['coordinates'])
        yield output_geometry


def ogr_geometry_to_geometry(ogr_geometry, bbox=True):
    """
    Convert GDAL/OGR geometry to geoformat geometry

    :param ogr_geometry:
    :param bbox:
    :return:
    """

    def coordinates_loop(geom, bbox_launch):

        bbox = ()

        # if geometry collection
        if geom.GetGeometryType() == 7:
            geom_collection_list = []
            for i, under_geom in enumerate(geom):
                geom_geojson = ogr_geometry_to_geometry(under_geom, bbox_launch)
                geom_collection_list.append(geom_geojson)

                if bbox_launch:
                    if i == 0:
                        bbox = geom_geojson['bbox']
                    else:
                        bbox = bbox_union(bbox, geom_geojson['bbox'])

            return geom_collection_list, tuple(bbox)

        # if point
        elif geom.GetGeometryType() == 1:
            return [geom.GetX(), geom.GetY()], (geom.GetX(), geom.GetY(), geom.GetX(), geom.GetY())

        # for linestring, polygon, multipoint, multilinestring, multipolygon
        else:
            # iterate over geometries
            if geom.GetGeometryCount() > 0:
                coordinates_list = [0] * geom.GetGeometryCount()
                for j, under_geom in enumerate(geom):
                    # linearring compose polygon if j > 0 then j is a hole.
                    # Hole is inside polygon so we do not need to loop on this coordinate
                    if under_geom.GetGeometryName() == 'LINEARRING' and j > 0:
                        bbox_launch = False
                    else:
                        bbox_launch = True

                    coordinates_list[j], under_bbox = coordinates_loop(under_geom, bbox_launch)
                    if bbox_launch:
                        # bbox
                        if j == 0:
                            bbox = under_bbox
                        else:
                            bbox = bbox_union(bbox, under_bbox)

                return coordinates_list, tuple(bbox)

            # iterate over points
            if geom.GetPointCount() > 0:
                coordinates_list = [0] * geom.GetPointCount()
                for i in range(geom.GetPointCount()):
                    # coordinates
                    point = geom.GetPoint(i)
                    coordinates_list[i] = [point[0], point[1]]
                    # bbox
                    if bbox_launch:
                        if i == 0:
                            bbox = [point[0], point[1], point[0], point[1]]
                        else:
                            if point[0] < bbox[0]:
                                bbox[0] = point[0]
                            if point[0] > bbox[2]:
                                bbox[2] = point[0]
                            if point[1] < bbox[1]:
                                bbox[1] = point[1]
                            if point[1] > bbox[3]:
                                bbox[3] = point[1]

                return coordinates_list, tuple(bbox)

    dico = {}
    ogr_geom_type = ogr_geometry.GetGeometryType()
    dico['type'] = GEOMETRY_CODE_TO_GEOMETRY_TYPE[ogr_geom_type]

    # adding bbox
    if bbox == True:
        coordinates, bbox = coordinates_loop(ogr_geometry, True)
        dico['bbox'] = bbox
    else:
        coordinates, bbox = coordinates_loop(ogr_geometry, False)

    # adding coordinates for geometries
    # if GeometryCollection
    if ogr_geom_type != 7:
        dico['coordinates'] = coordinates
    # for others geometries
    else:
        dico['geometries'] = coordinates

    return dico


def geometry_to_ogr_geometry(geometry):
    """
    Convert geometry to GDAL/OGR geometry

    :param geometry:
    :return:
    """

    def coordinates_loop(coordinates, ogr_geom):
        """
        2D ONLY -- if 3D change AddPoint_2D by AddPoint and add 3D type in GetGeometryType test.
        """

        # if geometry collection
        if ogr_geom.GetGeometryType() == 7:
            for geojson_geom in coordinates:
                new_ogr_geom = geometry_to_ogr_geometry(geojson_geom)
                ogr_geom.AddGeometry(new_ogr_geom)

            return ogr_geom

        # if point
        elif ogr_geom.GetGeometryType() == 1:
            ogr_geom.AddPoint_2D(coordinates[0], coordinates[1])
            return ogr_geom

        # for linestring, polygon, multipoint, multilinestring, multipolygon
        else:
            if ogr_geom.GetGeometryType() == 4:
                under_ogr_geom = ogr.Geometry(ogr.wkbPoint)
            elif ogr_geom.GetGeometryType() == 6:
                under_ogr_geom = ogr.Geometry(ogr.wkbPolygon)
            elif ogr_geom.GetGeometryType() == 3:
                under_ogr_geom = ogr.Geometry(ogr.wkbLinearRing)
            elif ogr_geom.GetGeometryType() == 5:
                under_ogr_geom = ogr.Geometry(ogr.wkbLineString)

            for i, coordinates_list in enumerate(coordinates):
                if ogr_geom.GetGeometryType() == 2:
                    if i == 0:
                        if ogr_geom.GetGeometryName() == 'LINESTRING':
                            ogr_geom = ogr.Geometry(ogr.wkbLineString)
                        else:
                            ogr_geom = ogr.Geometry(ogr.wkbLinearRing)
                    ogr_geom.AddPoint_2D(coordinates_list[0], coordinates_list[1])

                else:
                    if i == 0 and ogr_geom.GetGeometryType() == 3:
                        ogr_geom = ogr.Geometry(ogr.wkbPolygon)
                    new_geom = coordinates_loop(coordinates_list, under_ogr_geom)
                    ogr_geom.AddGeometry(new_geom)

            return ogr_geom

    geo_type = geometry['type']
    if geo_type.upper() == 'POINT':
        ogr_geom = ogr.Geometry(ogr.wkbPoint)
    elif geo_type.upper() == 'LINESTRING':
        ogr_geom = ogr.Geometry(ogr.wkbLineString)
    elif geo_type.upper() == 'POLYGON':
        ogr_geom = ogr.Geometry(ogr.wkbPolygon)
    elif geo_type.upper() == 'MULTIPOINT':
        ogr_geom = ogr.Geometry(ogr.wkbMultiPoint)
    elif geo_type.upper() == 'MULTILINESTRING':
        ogr_geom = ogr.Geometry(ogr.wkbMultiLineString)
    elif geo_type.upper() == 'MULTIPOLYGON':
        ogr_geom = ogr.Geometry(ogr.wkbMultiPolygon)
    elif geo_type.upper() == 'GEOMETRYCOLLECTION':
        ogr_geom = ogr.Geometry(ogr.wkbGeometryCollection)
    elif geo_type.upper() == 'NO GEOMETRY':
        ogr_geom = ogr.Geometry(ogr.wkbNone)
    elif geo_type.upper() == 'GEOMETRY':
        ogr_geom = ogr.Geometry(ogr.wkbUnknown)

    if geo_type.upper() != 'NO GEOMETRY':
        if geo_type.upper() != 'GEOMETRYCOLLECTION':
            ogr_geom = coordinates_loop(geometry['coordinates'], ogr_geom)
        else:
            ogr_geom = coordinates_loop(geometry['geometries'], ogr_geom)

    return ogr_geom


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
