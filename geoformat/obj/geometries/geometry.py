import copy
from abc import ABC, abstractmethod
from typing import List, Tuple, Dict, Union

def geometry_area(geometry):
    # initialize return
    area = 0

    # transform function to geometry collection
    geometry = geometry_to_geometry_collection(geometry)
    # if geometry is not empty
    if geometry:
        for geometry in geometry['geometries']:
            # if geometry is not a point or multilinestring (they are no dimension then no length)
            if 'POLYGON' in geometry['type'].upper():
                # loop over part
                for geometry_part in multi_geometry_to_single_geometry(geometry):
                    coordinates_list = geometry_part['coordinates']
                    # if there is coordinates
                    if coordinates_list:
                        for i_ring, coordinates_ring in enumerate(coordinates_list):
                            ring_area = shoelace_formula(coordinates_ring)
                            if i_ring == 0:
                                area += ring_area
                            else:
                                area -= ring_area
        return area


def shoelace_formula(ring_coordinates, absolute_value=True):
    """
    This function give the area of a boundary in the unit of coordinates.
    It is useful to use shoelace_formula to determine encoding sens of boundary coordinates
    (see ccw_or_cw_boundary)

    :param ring_coordinates: list of coordinates
    :param absolute_value: True / False
    :return: ring area (in coordinates unit)
    """
    nb_vertex = len(ring_coordinates)
    nb_edge = nb_vertex - 1

    coordinates_operation_list = [(ring_coordinates[i + 1][0] - ring_coordinates[i][0]) * (
            ring_coordinates[i + 1][1] + ring_coordinates[i][1]) for i in range(nb_edge)]

    if absolute_value:
        return abs(sum(coordinates_operation_list) / 2)
    else:
        return sum(coordinates_operation_list) / 2


def multi_geometry_to_single_geometry(geometry):
    """
    Iterator in given geometry and send single geometry (Point, LineString, Polygon) if geometry is a multigeometry.
    Works with GeometryCollection
    """

    if geometry._type == 'GeometryCollection':
        for inside_geometry in geometry._geometries:
            for single_geom in multi_geometry_to_single_geometry(inside_geometry):
                yield single_geom

    elif geometry._type in {'MultiPoint', 'MultiLineString', 'MultiPolygon'}:
        if geometry._type == 'MultiPoint':
            single_geometry = Point()
        elif geometry._type == 'MultiLineString':
            single_geometry = LineString()
        else:
            single_geometry = Polygon()

        multi_coordinates = geometry._coordinates
        for coordinates_ in multi_coordinates:
            single_geometry.update_coordinates(coordinates_)
            output_geometry = copy.deepcopy(single_geometry)
            yield output_geometry

    else:
        output_geometry = copy.deepcopy(geometry)

        yield output_geometry


def geometry_to_geometry_collection(geometry, geometry_type_filter=None):
    """
    Transform a geometry to GeometryCollection
    """
    if geometry_type_filter:
        if isinstance(geometry_type_filter, str):
            geometry_type_filter = {geometry_type_filter.upper()}
        elif isinstance(geometry_type_filter, (list, tuple, set)):
            geometry_type_filter = set(geometry_type_filter)
        else:
            raise Exception('geometry_type_filter must be a geometry type or a list of geometry type')

    # if input geometry is not an geometry collection
    if geometry._type != 'GeometryCollection':
        geometry_in_collection = copy.deepcopy(geometry)
        if geometry_type_filter and geometry._type not in geometry_type_filter:
            geometry_collection = GeometryCollection
        else:
            geometry_collection = GeometryCollection([geometry_in_collection])

    # if input geometry is a geometry collection
    else:
        # if geometry is not empty
        if geometry._geometries:
            geometry_list = [None] * geometry.geometries_count()
            del_idx = []
            for i_geom, geometry_in_collection in enumerate(geometry._geometries):
                geometry_in_collection = copy.deepcopy(geometry_in_collection)
                write_geometry = True
                if geometry_type_filter:
                    if geometry._type not in geometry_type_filter:
                        write_geometry = False

                # write geometry in list
                if write_geometry:
                    geometry_list[i_geom] = geometry_in_collection
                else:
                    del_idx.append(i_geom)

            # delete filter geometries
            if del_idx:
                for idx in reversed(del_idx):
                    del geometry_list[idx]

            geometry_collection = GeometryCollection(geometries_list)
        else:
            geometry_collection = {'type': 'GeometryCollection', 'geometries': []}

    return geometry_collection


def euclidean_distance(vertex_a, vertex_b):
    """
    retunn Euclidean distance between two points

    :param vertex_a:
    :param vertex_b:
    :return: Euclidean distance between two points
    """
    x_a, y_a = vertex_a.x, vertex_a.y
    x_b, y_b = vertex_b.x, vertex_b.y
    return ((x_b - x_a) ** 2 + (y_b - y_a) ** 2) ** 0.5


def manhattan_distance(vertex_a, vertex_b):
    """
    return Manhattan distance between to points

    :param vertex_a:
    :param vertex_b:
    :return: Manhattan distance between to points
    """
    x1, y1 = vertex_a.x, vertex_a.y
    x2, y2 = vertex_b.x, vertex_b.y
    return float(abs(x1 - x2) + abs(y1 - y2))


def coordinates_to_vertex(coordinates):
    """
    With geometry coordinates this function return each point individually in iterator

    :param coordinates: coordinates list
    :return: point coordinate
    """

    if isinstance(coordinates[0], (int, float)):
        yield Vertex(x=coordinates[0], y=coordinates[1])
    else:
        for inner_coordinates in coordinates:
            for vertex in coordinates_to_vertex(inner_coordinates):
                yield vertex


def coordinates_to_segment(coordinates):
    """
    This function yield
    :param coordinates:
    :return:
    """
    if isinstance(coordinates[0][0], (Vertex, float, int)):
        for i, vertex in enumerate(coordinates_to_vertex(coordinates)):
            if i == 0:
                save_vertex = vertex
            else:
                yield Segment(save_vertex, vertex)
                save_vertex = vertex
    else:
        for part_coordinates in coordinates:
            for segment in coordinates_to_segment(part_coordinates):
                yield segment


def segment_length(segment, distance_type='EUCLIDEAN'):
    """
    Calculate length of a given segment
    """
    vertex_a, vertex_b = segment.start, segment.end
    if distance_type.upper() == 'EUCLIDEAN':
        return euclidean_distance(vertex_a, vertex_b)
    elif distance_type.upper() == 'MANHATTAN':
        return manhattan_distance(vertex_a, vertex_b)
    else:
        print('type of distance : {distance_type} does not exists'.format(distance_type=distance_type))


def bbox_union(bbox_a, bbox_b):
    """
    Realize union between two given bbox

    :param bbox_a: first bbox
    :param bbox_b: second bbox
    :return: union bbox
    """
    if bbox_a._coordinates and bbox_b._coordinates:
        bbox = min(bbox_a.x_min, bbox_b.x_min), min(bbox_a.y_min, bbox_b.y_min), max(bbox_a.x_max, bbox_b.x_max), max(
            bbox_a.y_max, bbox_b.y_max)
    elif bbox_a._coordinates and not bbox_b._coordinates:
        bbox = bbox_a._coordinates
    elif bbox_b._coordinates and not bbox_a._coordinates:
        bbox = bbox_b._coordinates
    else:
        bbox = ()

    return Bbox(bbox)


def coordinates_to_bbox(coordinates):
    """
    This function return boundaries box (bbox) from geometry coordinates.

    :param coordinates: geometry coordinates
    :return: Bbox class corresponding to coordinates values
    """
    # if list is not empty
    if coordinates:
        # loop on each coordinates
        bbox = None
        for i_pt, vertex in enumerate(coordinates_to_vertex(coordinates)):
            if bbox is None:
                bbox = [vertex.x, vertex.y, vertex.x, vertex.y]
            else:
                if vertex.x < bbox[0]:
                    bbox[0] = vertex.x
                if vertex.x > bbox[2]:
                    bbox[2] = vertex.x
                if vertex.y < bbox[1]:
                    bbox[1] = vertex.y
                if vertex.y > bbox[3]:
                    bbox[3] = vertex.y
        return Bbox(bbox)

class MultiGeometry():

    def nb_part(self):
        pass

class AreaGeometry():

    def area(self):

        # initialize return
        area = 0

        # transform function to geometry collection
        geometry = geometry_to_geometry_collection(self)
        # if geometry is not empty
        if geometry:
            for geometry_in_collection in geometry._geometries:
                # if geometry_in_collection is not a point or multilinestring (they are no dimension then no length)
                if "Polygon" in geometry_in_collection._type:
                    # loop over part
                    for geometry_part in multi_geometry_to_single_geometry(geometry_in_collection):
                        coordinates_list = geometry_part._coordinates
                        # if there is coordinates
                        if coordinates_list:
                            for i_ring, coordinates_ring in enumerate(coordinates_list):
                                ring_area = shoelace_formula(coordinates_ring)
                                if i_ring == 0:
                                    area += ring_area
                                else:
                                    area -= ring_area

            self.geometry_area = area

            return area

class LengthGeometry():


    def length(self, distance_type='EUCLIDEAN'):
        """

        """
        if self.geometry_length:
            length = self.geometry_length
        else:
            if 'LineString' in self.type or 'Polygon' in self.type:
                # initialize return
                length = 0
                # transform function to geometry collection
                geometry = geometry_to_geometry_collection(self)
                # if geometry is not empty
                if geometry._geometries:
                    for geometry_in_collection in geometry._geometries:
                        # if geometry is not a point or MultiPoint (they are no dimension then no length)
                        if 'Point' not in geometry._type:
                            # loop over part
                            for geometry_part in multi_geometry_to_single_geometry(geometry_in_collection):
                                coordinates_list = geometry_part._coordinates
                                # if there is coordinates
                                if coordinates_list:
                                    # transform coordinates_list to segment and calculate segment lenght
                                    for segment in coordinates_to_segment(coordinates_list):
                                        # add distance to
                                        length += segment_length(segment, distance_type=distance_type)
            else:
                length = None

        self.geometry_length = length

        return length

class AbstractGeometry(ABC):

    @abstractmethod
    def type(self):
        pass



class Geometry(AbstractGeometry):
    """
    Super class of geometry
    """
    def __init__(self, type, coordinates=None, geometries=None):
        self._type = type

        if self._type != 'GeometryCollection':
            self._coordinates = coordinates or []
        else:
            self._geometries = geometries or []

        self.reset_variable_list = []
        self._geometry_bbox = None
        self.reset_variable_list.append('geometry_bbox')
        self.geometry_length = None
        self.reset_variable_list.append('geometry_length')
        self.geometry_area = None
        self.reset_variable_list.append('geometry_area')

    def bbox(self):
        if self._geometry_bbox:
            bbox = self._geometry_bbox
        else:
            if self._type == "GeometryCollection":
                bbox = None
                for geometry in self._geometries:
                    geometry_bbox = geometry.bbox()
                    if bbox:
                        bbox = bbox_union(geometry_bbox, bbox)
                    else:
                        bbox = geometry_bbox
            else:
                bbox = coordinates_to_bbox(self._coordinates)
            self._geometry_bbox = bbox

        return bbox

    @property
    def type(self):
        return self._type


    def update_coordinates(self, coordinates):
        # add coordinates
        self._coordinates = coordinates
        # reset variable
        self.reset_variable(self.reset_variable_list)

    def reset_variable(self, reset_variable_list):
        """
        When a geometries is created or updated we reset variable that depend of coordinates

        :param reset_variable_list: list of object variable name that we want to reset
        """

        for variable in reset_variable_list:
            self.__dict__[variable] = None

    def __repr__(self):
        return str(self.__dict__)

class GeometrySet(Geometry):

    def __init__(self, geometries):
        self._geometries = geometries

    @property
    def geometries(self):
        return self._geometries


class GeometryCollection(GeometrySet):
    """
    Geometries collection.
    """
    def __init__(self, geometries=None):
        Geometry.__init__(self, self.__class__.__name__, geometries=geometries)
        self.geometries_count_in_collection = None
        self.reset_variable_list.append('geometries_count_in_collection')

    def add_geometry(self, geometry):
        """
        Add new Geometry to collection.
            Geometry variables (bbox, length, area ...) are reset.
        """
        # add geometry
        self._geometries.append(geometry)
        # reset variable
        self.reset_variable()

    def geometries_count(self):
        """
        Count geometries in collection
        """
        if self.geometries_count_in_collection:
            geometries_count_in_collection = self.geometries_count_in_collection
        else:
            geometries_count_in_collection = len(self._geometries)
            self.geometries_count_in_collection = geometries_count_in_collection

        return geometries_count_in_collection


class Point(Geometry):
    """
    Point Geometry
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiPoint(Geometry):
    """
    MultiPoint Geometry
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class LineString(Geometry, LengthGeometry):
    """
    LineString Geometry
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiLineString(Geometry):
    """
    MultiLineString Geometry
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class Polygon(Geometry):
    """
    Polygon Geometry
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiPolygon(Geometry):
    """
    MultiPolygon Geometry
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class Vertex:
    """
    Simple coordinates
    """
    def __init__(self, x: Union[int, float], y: Union[int, float]) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> Tuple[Union[int, float], Union[int, float]]:
        return str((self.x, self.y))

    def __str__(self):
        return str(self.__repr__())

class Segment:
    """
    Link between two vertex
    """
    def __init__(self, start_vertex, end_vertex):
        self.start = start_vertex
        self.end = end_vertex

    def __repr__(self):
        return '({}, {})'.format(self.start, self.end )


class Bbox:
    """
    Boundary box of a Geometry
    """
    def __init__(self, bbox):
        self.coordinates = bbox
        self.x_min, self.y_min, self.x_max, self.y_max = None, None, None, None
        if bbox:
            (self.x_min, self.y_min, self.x_max, self.y_max ) = bbox


    def __repr__(self):
        return '({}, {}, {}, {})'.format(self.x_min, self.y_min, self.x_max, self.y_max)


if __name__ == '__main__':

    # coordinates
    point_coordinates = [-115.81, 37.24]
    linestring_coordinates = [[8.919, 44.4074], [8.923, 44.4075]]
    polygon_coordinates = [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                           [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]
    multipoint_coordinates = [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]
    multilinestring_coordinates = [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]
    multipolygon_coordinates = [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
                                [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]

    # create Geometries

    # uni part
    point = Point(coordinates=point_coordinates)
    linestring = LineString(coordinates=linestring_coordinates)
    polygon = Polygon(coordinates=polygon_coordinates)

    # multi parts
    multipoint = MultiPoint(coordinates=multipoint_coordinates)
    multilinestring = MultiLineString(coordinates=multilinestring_coordinates)
    multipolygon = MultiPolygon(coordinates=multipolygon_coordinates)

    # set of geometries
    geometries_list = [point, linestring, polygon, multilinestring, multilinestring, multipolygon]
    geometry_collection = GeometryCollection(geometries=geometries_list)

    # create empty Geometries
    point_empty = Point()
    linestring_empty = LineString()
    polygon_empty = Polygon()
    multipoint_empty = MultiPoint()
    multilinestring_empty = MultiLineString()
    multipolygon_empty = MultiPolygon()
    geometries_list_empty = [point_empty, linestring_empty, polygon_empty, multilinestring_empty, multilinestring_empty,
                             multipolygon_empty]
    geometry_collection_empty = GeometryCollection(geometries=geometries_list_empty)


    point_geometry_obj = Geometry(type='Point', coordinates=point_coordinates)
    print(point.type)
    print(point_geometry_obj.type)
    print(point_geometry_obj)
    print(point)
    print(isinstance(point_geometry_obj, Geometry))
    print(isinstance(point, Geometry))
    print(isinstance(point_geometry_obj, Point))
    print(isinstance(point, Point))
    # # check geometry length (or perimeter)
    # multilinestring_length = multilinestring.length()
    #
    # # check geometry area
    # polygon_area = polygon.area()
    #
    # # get geometry bbox
    # geometry_collection_bbox = geometry_collection.bbox()
    #
    # # creating vertex
    # pt_vertex = Vertex(x=point_coordinates[0], y=point_coordinates[1])
    #
    # # get segment from coordinates
    # segment_list = list(coordinates_to_segment(linestring_coordinates))
    #
    # # get vertex from coordinates
    # vertex_list = list(coordinates_to_vertex(multipoint_coordinates))
