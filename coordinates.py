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
bbox_coordinates_not_vertex = 'Bbox coordinates must be Vertex'
bbox_nb_coordinates_invalid = 'A bbox can only have two vertex in it (allowed index are 0 or 1)'
bbox_vertex_dimension_invalid = 'Bbox coordinates must have same dimension'
bbox_vertex_position_error = 'Vertex input are incoherent. 1st correspond to x_min, y_min of Bbox, 2nd correspond ' \
                             'to x_max, y_max.'


def add_vertex_to_bbox(bbox, vertex):
    if isinstance(bbox, Bbox) and isinstance(vertex, Vertex):
        if bbox.dimension == vertex.dimension:
            print(vertex)
            for i_coordinate, coordinate in vertex:
                if coordinate < bbox[0][i_coordinate]:
                    bbox[0][i_coordinate] = coordinate
                if coordinate > bbox[1][i_coordinate]:
                    bbox[1][i_coordinate] = coordinate
        else:
            raise Exception(bbox_vertex_dimension_invalid)

    return bbox

class Bbox:

    def __init__(self, xmin_ymin_vertex, xmax_ymax_vertex):
        self.dimension = None
        self._bbox = [None] * 2
        self[0] = Vertex(xmin_ymin_vertex.coordinates)
        self[1] = Vertex(xmax_ymax_vertex.coordinates)

    def check_vertex_order(self, index, vertex):

        # if index is x_min y_min coordinates get in counter_index var the index of x_max y_max Vertex
        if index == 0:
            counter_index = 1
        else:
            counter_index = 0

        # define the boolean return of test
        if counter_index == 0:
            inferior_or_equal = False
        else:
            inferior_or_equal = True

        # loop on each coordinates and verify is vertex
        for i_coordinate, coordinate in enumerate(vertex.coordinates):
            opposite_vertex = self[counter_index]
            if opposite_vertex is not None:
                opposite_vertex_coordinate = opposite_vertex[i_coordinate]
                if (coordinate < opposite_vertex_coordinate) != inferior_or_equal:
                    raise Exception(bbox_vertex_position_error)


            # counter_index = {0: 1,
           #  1: 0,
            #  -1: 0}
        # update Bbox vertex
        else:
            pass
    def __setitem__(self, index, vertex):
        if -2 < index < 2:
            if isinstance(vertex, Vertex):
                if self.dimension is None:
                    self.dimension = vertex.dimension
                else:
                    if self.dimension != vertex.dimension:
                        raise Exception(bbox_vertex_dimension_invalid)

                self.check_vertex_order(index=index, vertex=vertex)
                self._bbox[index] = Vertex(vertex.coordinates)

            else:
                raise Exception(bbox_coordinates_not_vertex)

        else:
            raise Exception(bbox_coordinates_not_vertex)

    def __getitem__(self, item):
        return self._bbox[item]

    def __repr__(self):
        return f'({self.bbox[0][0]}, {self.bbox[0][1]}, {self.bbox[1][0]}, {self.bbox[1][1]})'

    @property
    def bbox(self):
        return self._bbox

    def vertex_checker(self, vertex_list):

        for vertex in vertex_list:
            if isinstance(vertex, Vertex):
                if self.dimension is None:
                    self.dimension = vertex.dimension
                else:
                    if self.dimension != vertex.dimension:
                        raise Exception()
            else:
                raise Exception(bbox_coordinates_not_vertex)

    @property
    def bbox(self):

        return self._bbox

class Vertex:

    def __init__(self, vertex_coordinates):


        if isinstance(vertex_coordinates, (Vertex, list, tuple)):
            # self.coodinate_checker(vertex_coordinates=vertex_coordinates)
            self._vertex = [None] * len(vertex_coordinates)
            for i_coordinate, coordinate in enumerate(vertex_coordinates):
                self._vertex[i_coordinate] = coordinate
        else:
            raise Exception(vertex_coordinates_type_invalid)

        self._dimension = len(self._vertex)

    def __setitem__(self, key, coordinate):
        if isinstance(coordinate, (float, int)):
            self._vertex[key] = coordinate
        else:
            raise Exception(vertex_coordinates_value_type_invalid)

    def __getitem__(self, item):
        return self._vertex[item]

    def __len__(self):

        return len(self._vertex)

    def __repr__(self):
        return f'[{self[0]}, {self[1]}]'


    @property
    def coordinates(self):
        return self._vertex
    @property
    def dimension(self):
        return self._dimension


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
        self._bbox = None

    def __repr__(self):
        return str(self.coordinates)

    def __getitem__(self, item):
        return self._coordinates[item]

    @property
    def coordinates(self):
        return self._coordinates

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

    @property
    def bbox(self):
        if self._bbox is None:
            if self.node_type == 'vertex':
                for i_coordinate, coordinate in enumerate(self):
                    if i_coordinate == 0:
                        # import ipdb; ipdb.set_trace()
                        self._bbox = Bbox(xmin_ymin_vertex=Vertex(coordinate), xmax_ymax_vertex=Vertex(coordinate))
                    else:
                        self._bbox = add_vertex_to_bbox(bbox=self._bbox, vertex=coordinate)
            # if self.node_type is coordinates
            else:
                for i_coordinate, coordinate in enumerate(self):
                    if i_coordinate == 0:
                        self._bbox = coordinate.bbox
                    else:
                        self._bbox = bbox_union(bbox_a=self._bbox, bbox_b=coordinate.bbox)

        return self._bbox




if __name__ == '__main__':

    def scan_coordinates_obj(coordinates_obj):

        print('coordinates', coordinates_obj._coordinates)
        print('nb vertex', coordinates_obj.nb_vertex)
        print('get_nb_vertex', coordinates_obj.get_nb_vertex())
        all_vertex_depth = list(coordinates_obj.get_depth_coordinates(depth=0))
        print('all vertex by depth', len(all_vertex_depth), all_vertex_depth)
        print('dimension', coordinates_obj.dimension)
        print('depth', coordinates_obj.depth)
        print('is ring', coordinates_obj.is_ring())
        print('coordinates are only ring', coordinates_obj.coordinates_are_only_ring())
        print('geometry_type', coordinates_obj.geometry_compatibility())
        print('bbox', coordinates_obj.bbox)


    def check_bbox_and_vertex():
        v1 = Vertex([-10, -10])
        print(v1)
        v1[1] = 20
        print(v1)
        v1[1] = -10
        print(v1)
        v2 = Vertex([10, 10])
        print('before create bbox', v1, v2)
        bbox = Bbox(v1, v2)
        print('bbox', bbox)

        # verify that editing a vertex don't impact bbox
        v1[1] = 30
        print(v1)
        print(bbox)

        bbox[1] = v1

        print(bbox)

        # edit v1
        v1[1] = -30
        print(v1)
        # verify that bbox is not impact
        print(bbox)

        # modify bbox is ok
        bbox[1] = Vertex([-10, 10])
        print(bbox)

        # restore old value
        # modify bbox is ok
        bbox[1] = Vertex([10, 10])
        print(bbox)

        # # ERROR 1 - on x_min and y_min
        # bbox[1] = Vertex([-20, -20])
        # print(bbox)

        # # ERROR 2 - on y_min
        # bbox[1] = Vertex([0, -20])
        # print(bbox)

        # # # ERROR 3 - on x_max and y_max
        # bbox[0] = Vertex([20, 20])
        # print(bbox)

        # # ERROR 4 - on y_max
        # bbox[0] = Vertex([10, 20])
        # print(bbox)

        for i_vertex, vertex in enumerate(bbox):
            print(i_vertex, vertex)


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



    # check_bbox_and_vertex()
    scan_coordinates_obj(coordinates_obj=linestring_coordinates)




