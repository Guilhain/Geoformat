import types
from geoformat.geoprocessing.geoparameters.bbox import (
    bbox_union
)
from tests.data.coordinates import (
    point_coordinates_list,
    linestring_coordinates_list,
    polygon_coordinates_list,
    multipoint_coordinates_list,
    multilinestring_coordinates_list,
    multipolygon_coordinates_list
)

vertex_coordinates_type_invalid = 'vertex coordinates must be list or tuple'
vertex_coordinates_value_type_invalid = 'coordinates value type must be integer or float'
coordinates_add_input_obj_type_invalid = 'coordinates to add must be Coordinate or Vertex objects'
coordinates_add_node_type_invalid = 'coordinates does not allow to mix Coordinates and Vertex to same Coordinate Object'
coordinates_dimension_invalid = 'add Vertex with different dimension in same Coordinates Object is not allowed'
coordinates_store_vertex_depth_invalid = 'Coordinates object storing Vertex must have depht equal to 0'
coordinates_depth_invalid = 'mixed depth Coordinates at same level of coordinates is not allowed'
coordinates_max_depth = 'maximum depth for Coordinates object is 2'

class Vertex:

    def __init__(self, vertex_coordinates):

        if isinstance(vertex_coordinates, (list, tuple)):
            self.coodinate_checker(vertex_coordinates=vertex_coordinates)
            self._vertex = list(vertex_coordinates)
        else:
            raise Exception(vertex_coordinates_type_invalid)

        self.dimension = len(self._vertex)

    def __repr__(self):
        return str(self._vertex)

    def coodinate_checker(self, vertex_coordinates):
        for coordinate in vertex_coordinates:
            if not isinstance(coordinate, (float, int)):
                raise Exception(vertex_coordinates_value_type_invalid)

class Coordinates:

    def __init__(self):

        self._coordinates = []
        self.node_type = None
        self.dimension = None
        self.depth = None
        self.nb_vertex = 0
        self.nb_ring = 0
        self.bbox = None

    def __repr__(self):
        return str(self._coordinates)

    def add(self, coordinates_or_vertex):
        if isinstance(coordinates_or_vertex, Vertex):
            self.add_vertex(vertex=coordinates_or_vertex)
        elif isinstance(coordinates_or_vertex, Coordinates):
            self.add_coordinates(coordinates=coordinates_or_vertex)
        else:
            raise Exception(coordinates_add_input_obj_type_invalid)

    def get_nb_vertex(self):

        nb_vertex = 0
        if self.node_type == 'vertex':
            nb_vertex += len(self._coordinates)
        else:
            for coordinate in self._coordinates:
                nb_vertex += coordinate.get_nb_vertex()

        return nb_vertex

    def get_depth(self):

        if self.node_type == 'coordinate':
            depth = +1
            self._coordinates[0].get_depth()
        else:
            depth = 0

        return depth

    def add_vertex(self, vertex):
        if self.depth is None:
            self.depth = 0
        self.add_checker(node_type='vertex', dimension=vertex.dimension, depth=0)
        self._coordinates.append(vertex)
        # self.bbox = bbox_union(bbox_a=self.bbox, bbox_b=(vertex._vertex + vertex._vertex))
        self.nb_vertex += 1

    def add_coordinates(self, coordinates):
        if self.depth is None:
            if coordinates.depth < 2:
                self.depth = coordinates.depth + 1
            else:
                raise Exception(coordinates_max_depth)
        self.add_checker(node_type='coordinates', dimension=coordinates.dimension, depth=coordinates.depth)
        self._coordinates.append(coordinates)
        self.nb_vertex += coordinates.nb_vertex

    def add_checker(self, node_type, dimension, depth):
        self.node_type_checker(node_type=node_type)
        self.dimension_checker(dimension=dimension)
        self.depth_checker(node_type=node_type, depth=depth)

    def node_type_checker(self, node_type):
        if self.node_type is None:
            self.node_type = node_type
        else:
            if self.node_type != node_type:
                raise Exception(coordinates_add_node_type_invalid)

    def dimension_checker(self, dimension):
        if self.dimension is None:
            self.dimension = dimension
        else:
            if self.dimension != dimension:
                raise Exception(coordinates_dimension_invalid)

    def depth_checker(self, node_type, depth):
        if node_type == 'vertex':
            if self.depth != 0:
                raise Exception(coordinates_store_vertex_depth_invalid)
        elif node_type == 'coordinates':
            if self.depth != depth + 1:
                raise Exception(coordinates_depth_invalid)

    def is_ring(self):

        ring_result = False
        if self.nb_vertex > 2 and self.depth == 0:
            ring_result = self._coordinates[0]._vertex == self._coordinates[-1]._vertex

        return ring_result

    def coordinates_are_only_ring(self):

        for coordinate in self.get_depth_coordinates(depth=0):
            if coordinate.is_ring() is False:
                return False

        return True

    def get_depth_coordinates(self, depth):
        if depth > self.depth:
            raise Exception()
        else:
            if self.depth == depth:
                yield self
            else:
                if self.depth > depth:
                    for coordinate in self._coordinates:
                        for y in coordinate.get_depth_coordinates(depth=depth):
                            yield y
                else:
                    import ipdb; ipdb.set_trace()
                    raise Exception()

    def get_coordinates_node_type(self, node_type):

        if self.node_type == node_type:
            yield self

        for coordinate in self._coordinates:
            if isinstance(coordinate, Coordinates):
                for y in coordinate.get_coordinates_node_type(node_type=node_type):
                    yield y

    def geometry_compatibility(self):
        geometry_set = set()
        nb_vertex = self.nb_vertex
        if nb_vertex > 0:
            if self.depth == 0:
                if nb_vertex == 1:
                    geometry_set.update(['Point'])
                else:
                    geometry_set.update(['LineString'])
                    geometry_set.update(['MultiPoint'])

            elif self.depth in {1, 2}:
                ring_only = self.coordinates_are_only_ring()
                if self.depth == 1:
                    geometry_set.update(['MutliLineSring'])
                    if ring_only:
                        geometry_set.update(['Polygon'])
                elif self.depth == 2 and ring_only:
                    geometry_set.update(['MultiPolygon'])

        return geometry_set




if __name__ == '__main__':

    def scan_coordinates_obj(coordinates_obj):

        print('coordinates', coordinates_obj._coordinates)
        print('nb vertex', coordinates_obj.nb_vertex)
        print('get_nb_vertex', coordinates_obj.get_nb_vertex())
        all_vertex_depth = list(coordinates_obj.get_depth_coordinates(depth=0))
        print('all vertex by depth', len(all_vertex_depth), all_vertex_depth)
        all_vertex_by_type = list(coordinates_obj.get_coordinates_node_type(node_type='vertex'))
        print('all vertex         ', len(all_vertex_by_type), all_vertex_by_type)
        all_coordinates = list(coordinates_obj.get_coordinates_node_type(node_type='coordinates'))
        print('all coordinates    ', len(all_coordinates), all_coordinates)
        print('dimension', coordinates_obj.dimension)
        print('depth', coordinates_obj.depth)
        print('is ring', coordinates_obj.is_ring())
        print('coordinates are only ring', coordinates_obj.coordinates_are_only_ring())
        print('geometry_type', coordinates_obj.geometry_compatibility())

    # Point
    print('Point')
    point_coordinates = Coordinates()
    point_vertex = Vertex(point_coordinates_list)
    point_coordinates.add(coordinates_or_vertex=point_vertex)
    print('point_coordinates', point_coordinates.geometry_compatibility(), point_coordinates)
    print()

    # LineString
    print('LineString')
    linestring_coordinates = Coordinates()
    for i_coordinate, coordinate in enumerate(linestring_coordinates_list):
        linestring_coordinates.add(Vertex(coordinate))
        print('linestring_coordinates', linestring_coordinates.geometry_compatibility(), linestring_coordinates)
    print()

    # Polygon
    print('Polygon')
    polygon_coordinates = Coordinates()
    for ring in polygon_coordinates_list:
        ring_coordinate = Coordinates()
        for coordinate in ring:
            ring_coordinate.add(Vertex(coordinate))
            print('ring_coordinate', ring_coordinate.geometry_compatibility(), 'polygon_coordinates', polygon_coordinates.geometry_compatibility(), polygon_coordinates)
        polygon_coordinates.add(ring_coordinate)
        print('polygon_coordinates', polygon_coordinates.geometry_compatibility(), polygon_coordinates)
    print()

    # Multi Point
    print('Point')
    multi_point_coordinates = Coordinates()
    for point in multipoint_coordinates_list:
        multi_point_coordinates.add(Vertex(point))
        print('multi_point_coordinates', multi_point_coordinates.geometry_compatibility(), multi_point_coordinates)
    print()

    # MultiLinSstring
    print('MultiLineString')
    multi_linestring_coordinates = Coordinates()
    for linestring in multilinestring_coordinates_list:
        temp_linestring_coordinate = Coordinates()
        for vertex in linestring:
            temp_linestring_coordinate.add(Vertex(vertex))
            print('temp_linestring_coordinate', temp_linestring_coordinate.geometry_compatibility(), 'multi_linestring_coordinates', multi_linestring_coordinates.geometry_compatibility(), multi_linestring_coordinates)
        multi_linestring_coordinates.add(temp_linestring_coordinate)
        print('multi_linestring_coordinates', multi_linestring_coordinates.geometry_compatibility(), multi_linestring_coordinates)
    print()

    # Multi Polygon
    print('Multi Polygon')
    multi_polygon_coordinates = Coordinates()
    for polygon in multipolygon_coordinates_list:
        temp_polygon_coordinate = Coordinates()
        for ring in polygon:
            temp_ring_coordinate = Coordinates()
            for vertex in ring:
                temp_ring_coordinate.add(Vertex(vertex))
                print('temp_ring_coordinate', multi_polygon_coordinates.geometry_compatibility(), 'temp_polygon_coordinate', multi_polygon_coordinates.geometry_compatibility(), 'multi_polygon_coordinates', multi_polygon_coordinates.geometry_compatibility(), multi_polygon_coordinates)
            temp_polygon_coordinate.add(temp_ring_coordinate)
            print('temp_polygon_coordinate', multi_polygon_coordinates.geometry_compatibility(), 'multi_polygon_coordinates', multi_polygon_coordinates.geometry_compatibility(), multi_polygon_coordinates)
        multi_polygon_coordinates.add(temp_polygon_coordinate)
        print('multi_polygon_coordinates', multi_polygon_coordinates.geometry_compatibility(), multi_polygon_coordinates)
    print()

    # scan_coordinates_obj(coordinates_obj=multi_polygon_coordinates)

