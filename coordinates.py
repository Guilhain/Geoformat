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
coordinates_dimensions_invalid = 'add Vertex with different dimensions in same Coordinates Object is not allowed'
coordinates_store_vertex_depth_invalid = 'Coordinates object storing Vertex must have depht equal to 0'
coordinates_depth_invalid = 'mixed depth Coordinates at same level of coordinates is not allowed'
coordinates_max_depth = 'maximum depth for Coordinates object is 2'
bbox_coordinates_not_vertex = 'Bbox coordinates must be Vertex'
bbox_nb_coordinates_invalid = 'A bbox can only have two vertex in it (allowed index are 0 or 1)'
bbox_vertex_dimensions_invalid = 'Bbox coordinates must have same dimensions'
bbox_vertex_position_error = 'Vertex input are incoherent. 1st correspond to x_min, y_min of Bbox, 2nd correspond ' \
                             'to x_max, y_max.'

def bbox_union(bbox_a, bbox_b):
    """
    realize union between two given bbox

    :param bbox_a: first bbox
    :param bbox_b: second bbox
    :return: unioned bbox
    """
    if bbox_a and bbox_b:
        ((x_min_a, y_min_a), (x_max_a, y_max_a)) = bbox_a
        ((x_min_b, y_min_b), (x_max_b, y_max_b)) = bbox_b

        bbox = Bbox( Vertex([min(x_min_a, x_min_b), min(y_min_a, y_min_b)]), Vertex([max(x_max_a, x_max_b), max(y_max_a, y_max_b)]))
    elif bbox_a and not bbox_b:
        bbox = bbox_a
    elif bbox_b and not bbox_a:
        bbox = bbox_b
    elif not bbox_a and not bbox_b:
        bbox = ()

    return bbox

def add_vertex_to_bbox(bbox, vertex):
    if isinstance(bbox, Bbox) and isinstance(vertex, Vertex):
        if bbox.dimensions == vertex.dimensions:
            for i_coordinate, coordinate in enumerate(vertex.coordinates):
                if coordinate < bbox[0][i_coordinate]:
                    bbox[0][i_coordinate] = coordinate
                if coordinate > bbox[1][i_coordinate]:
                    bbox[1][i_coordinate] = coordinate
        else:
            raise Exception(bbox_vertex_dimensions_invalid)

    return bbox

class Bbox:

    def __init__(self, xmin_ymin_vertex, xmax_ymax_vertex):
        self.dimensions = None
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

    def __setitem__(self, index, vertex):
        if -2 < index < 2:
            if isinstance(vertex, Vertex):
                if self.dimensions is None:
                    self.dimensions = vertex.dimensions
                else:
                    if self.dimensions != vertex.dimensions:
                        raise Exception(bbox_vertex_dimensions_invalid)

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
                if self.dimensions is None:
                    self.dimensions = vertex.dimensions
                else:
                    if self.dimensions != vertex.dimensions:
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

        self._dimensions = len(self._vertex)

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
    def dimensions(self):
        return self._dimensions

    def coodinate_checker(self, vertex_coordinates):
        for coordinate in vertex_coordinates:
            if not isinstance(coordinate, (float, int)):
                raise Exception(vertex_coordinates_value_type_invalid)

class Coordinates:

    def __init__(self):

        self._coordinates = []
        self._node_type = None
        self._dimensions = None
        self._depth = None
        self._nb_vertex = 0
        self._bbox = None

    def __repr__(self):
        return str(self.coordinates)

    def __getitem__(self, item):
        return self._coordinates[item]

    @property
    def coordinates(self):
        return self._coordinates

    @property
    def depth(self):
        return self._depth

    @property
    def dimensions(self):
        return self._dimensions

    @property
    def nb_vertex(self):
        if self._nb_vertex:
            nb_vertex = 0
            if self._node_type == 'vertex':
                nb_vertex += len(self._coordinates)
            else:
                for coordinate in self._coordinates:
                    nb_vertex += coordinate.nb_vertex
            self._nb_vertex = nb_vertex

        return self._nb_vertex

    @property
    def geometry_compatibility(self):
        geometry_set = set()
        nb_vertex = self._nb_vertex
        if nb_vertex > 0:
            if self._depth == 0:
                if nb_vertex == 1:
                    geometry_set.update(['Point'])
                else:
                    geometry_set.update(['LineString'])
                    geometry_set.update(['MultiPoint'])

            elif self._depth in {1, 2}:
                ring_only = self.coordinates_are_only_ring()
                if self._depth == 1:
                    geometry_set.update(['MutliLineSring'])
                    if ring_only:
                        geometry_set.update(['Polygon'])
                elif self._depth == 2 and ring_only:
                    geometry_set.update(['MultiPolygon'])

        return geometry_set

    @property
    def bbox(self):
        if self._bbox is None:
            if self._node_type == 'vertex':
                for i_coordinate, coordinate in enumerate(self):
                    if i_coordinate == 0:
                        # import ipdb; ipdb.set_trace()
                        self._bbox = Bbox(xmin_ymin_vertex=Vertex(coordinate), xmax_ymax_vertex=Vertex(coordinate))
                    else:
                        self._bbox = add_vertex_to_bbox(bbox=self._bbox, vertex=coordinate)
            # if self._node_type is coordinates
            else:
                for i_coordinate, coordinate in enumerate(self):
                    if i_coordinate == 0:
                        self._bbox = coordinate.bbox
                    else:
                        self._bbox = bbox_union(bbox_a=self._bbox, bbox_b=coordinate.bbox)

        return self._bbox

    def add(self, coordinates_or_vertex):
        if isinstance(coordinates_or_vertex, Vertex):
            self.add_vertex(vertex=coordinates_or_vertex)
        elif isinstance(coordinates_or_vertex, Coordinates):
            self.add_coordinates(coordinates=coordinates_or_vertex)
        else:
            raise Exception(coordinates_add_input_obj_type_invalid)

    def get_depth(self):

        if self._node_type == 'coordinate':
            depth = +1
            self._coordinates[0].get_depth()
        else:
            depth = 0

        return depth

    def add_vertex(self, vertex):
        if self._depth is None:
            self._depth = 0
        self.add_checker(node_type='vertex', dimensions=vertex.dimensions, depth=0)
        self._coordinates.append(Vertex(vertex.coordinates))
        self._nb_vertex += 1

    def add_coordinates(self, coordinates):
        if self._depth is None:
            if coordinates.depth < 2:
                self._depth = coordinates.depth + 1
            else:
                raise Exception(coordinates_max_depth)
        self.add_checker(node_type='coordinates', dimensions=coordinates.dimensions, depth=coordinates.depth)
        self._coordinates.append(coordinates)
        self._nb_vertex += coordinates.nb_vertex

    def add_checker(self, node_type, dimensions, depth):
        self.node_type_checker(node_type=node_type)
        self.dimensions_checker(dimensions=dimensions)
        self.depth_checker(node_type=node_type, depth=depth)

    def node_type_checker(self, node_type):
        if self._node_type is None:
            self._node_type = node_type
        else:
            if self._node_type != node_type:
                raise Exception(coordinates_add_node_type_invalid)

    def dimensions_checker(self, dimensions):
        if self._dimensions is None:
            self._dimensions = dimensions
        else:
            if self._dimensions != dimensions:
                raise Exception(coordinates_dimensions_invalid)

    def depth_checker(self, node_type, depth):
        if node_type == 'vertex':
            if self._depth != 0:
                raise Exception(coordinates_store_vertex_depth_invalid)
        elif node_type == 'coordinates':
            if self._depth != depth + 1:
                raise Exception(coordinates_depth_invalid)

    def is_ring(self):

        ring_result = False
        if self._nb_vertex > 2 and self._depth == 0:
            ring_result = self._coordinates[0]._vertex == self._coordinates[-1]._vertex

        return ring_result

    def coordinates_are_only_ring(self):

        for coordinate in self.get_depth_coordinates(depth=0):
            if coordinate.is_ring() is False:
                return False

        return True

    def get_depth_coordinates(self, depth):
        if self.depth:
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



if __name__ == '__main__':

    def create_hole_polygon():
        def print_info(coordinates):
            print(coordinates.nb_vertex, coordinates.geometry_compatibility, coordinates.is_ring(), coordinates.coordinates_are_only_ring())

        print('first_ring_polygon_coordinates')
        left_down_vertex = Vertex([-10, -10])
        left_up_vertex = Vertex([-10, 10])
        right_down_vertex = Vertex([10, -10])
        right_up_vertex = Vertex([10, 10])


        first_ring_polygon_coordinates = Coordinates()
        print_info(first_ring_polygon_coordinates)
        first_ring_polygon_coordinates.add(left_down_vertex)
        print_info(first_ring_polygon_coordinates)
        first_ring_polygon_coordinates.add(left_up_vertex)
        print_info(first_ring_polygon_coordinates)
        first_ring_polygon_coordinates.add(right_up_vertex)
        print_info(first_ring_polygon_coordinates)
        first_ring_polygon_coordinates.add(right_down_vertex)
        print_info(first_ring_polygon_coordinates)
        first_ring_polygon_coordinates.add(left_down_vertex)
        print_info(first_ring_polygon_coordinates)
        print()

        print('second_ring_hole_left_up_coordinates')
        hole_left_up_left_down_vertex = Vertex([-9, 8])
        hole_left_up_left_up_vertex = Vertex([-9, 9])
        hole_left_up_right_down_vertex = Vertex([-8, 8])
        hole_left_up_right_up_vertex = Vertex([-8, 9])

        second_ring_hole_left_up_coordinates = Coordinates()
        print_info(second_ring_hole_left_up_coordinates)
        second_ring_hole_left_up_coordinates.add(hole_left_up_left_down_vertex)
        print_info(second_ring_hole_left_up_coordinates)
        second_ring_hole_left_up_coordinates.add(hole_left_up_left_up_vertex)
        print_info(second_ring_hole_left_up_coordinates)
        second_ring_hole_left_up_coordinates.add(hole_left_up_right_up_vertex)
        print_info(second_ring_hole_left_up_coordinates)
        second_ring_hole_left_up_coordinates.add(hole_left_up_right_down_vertex)
        print_info(second_ring_hole_left_up_coordinates)
        second_ring_hole_left_up_coordinates.add(hole_left_up_left_down_vertex)
        print_info(second_ring_hole_left_up_coordinates)
        print()


        print('third_ring_hole_right_up_coordinates')
        hole_right_up_left_down = Vertex([8, 8])
        hole_right_up_left_up = Vertex([8, 9])
        hole_right_up_right_down = Vertex([9, 8])
        hole_right_up_right_up = Vertex([9, 9])
        third_ring_hole_right_up_coordinates = Coordinates()
        print_info(third_ring_hole_right_up_coordinates)
        third_ring_hole_right_up_coordinates.add(hole_right_up_left_down)
        print_info(third_ring_hole_right_up_coordinates)
        third_ring_hole_right_up_coordinates.add(hole_right_up_left_up)
        print_info(third_ring_hole_right_up_coordinates)
        third_ring_hole_right_up_coordinates.add(hole_right_up_right_up)
        print_info(third_ring_hole_right_up_coordinates)
        third_ring_hole_right_up_coordinates.add(hole_right_up_right_down)
        print_info(third_ring_hole_right_up_coordinates)
        third_ring_hole_right_up_coordinates.add(hole_right_up_left_down)
        print_info(third_ring_hole_right_up_coordinates)
        print()

        print('fourth_ring_hole_right_down_coordinates')
        hole_right_down_left_down = Vertex([8, -9])
        hole_right_down_left_up = Vertex([8, -8])
        hole_right_down_right_down = Vertex([9, -9])
        hole_right_down_right_up = Vertex([9, -8])

        fourth_ring_hole_right_down_coordinates = Coordinates()
        print_info(fourth_ring_hole_right_down_coordinates)
        fourth_ring_hole_right_down_coordinates.add(hole_right_down_left_down)
        print_info(fourth_ring_hole_right_down_coordinates)
        fourth_ring_hole_right_down_coordinates.add(hole_right_down_left_up)
        print_info(fourth_ring_hole_right_down_coordinates)
        fourth_ring_hole_right_down_coordinates.add(hole_right_down_right_up)
        print_info(fourth_ring_hole_right_down_coordinates)
        fourth_ring_hole_right_down_coordinates.add(hole_right_down_right_down)
        print_info(fourth_ring_hole_right_down_coordinates)
        fourth_ring_hole_right_down_coordinates.add(hole_right_down_left_down)
        print()



        # drawn polygon
        print('polygon_coordinates')
        first_polygon_coordinates = Coordinates()
        print_info(first_polygon_coordinates)
        first_polygon_coordinates.add(first_ring_polygon_coordinates)
        print_info(first_polygon_coordinates)
        first_polygon_coordinates.add(second_ring_hole_left_up_coordinates)
        print_info(first_polygon_coordinates)
        first_polygon_coordinates.add(third_ring_hole_right_up_coordinates)
        print_info(first_polygon_coordinates)
        first_polygon_coordinates.add(fourth_ring_hole_right_down_coordinates)
        print_info(first_polygon_coordinates)

        # create a multi polygon

        second_polygon_left_down_vertex = Vertex([-5, -10])
        second_polygon_left_up_vertex = Vertex([-10, 10])
        second_polygon_right_down_vertex = Vertex([10, -10])
        second_polygon_right_up_vertex = Vertex([10, 10])

        second_polygon_coordinates = Coordinates()

    def scan_coordinates_obj(coordinates_obj):

        print('coordinates', coordinates_obj._coordinates)
        print('nb_vertex', coordinates_obj.nb_vertex)
        all_vertex_depth = list(coordinates_obj.get_depth_coordinates(depth=0))
        print('all vertex by depth', len(all_vertex_depth), all_vertex_depth)
        print('dimensions', coordinates_obj.dimensions)
        print('depth', coordinates_obj.depth)
        print('is ring', coordinates_obj.is_ring())
        print('coordinates are only ring', coordinates_obj.coordinates_are_only_ring())
        print('geometry_type', coordinates_obj.geometry_compatibility)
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


    def create_coordinates():
        # Point
        print('Point')
        point_coordinates = Coordinates()
        point_vertex = Vertex(point_coordinates_list)
        point_coordinates.add(coordinates_or_vertex=point_vertex)
        print('point_coordinates', point_coordinates.geometry_compatibility, point_coordinates)
        print()

        # LineString
        print('LineString')
        linestring_coordinates = Coordinates()
        for i_coordinate, coordinate in enumerate(linestring_coordinates_list):
            linestring_coordinates.add(Vertex(coordinate))
            print('linestring_coordinates', linestring_coordinates.geometry_compatibility, linestring_coordinates)
        print()

        # Polygon
        print('Polygon')
        polygon_coordinates = Coordinates()
        for ring in polygon_coordinates_list:
            ring_coordinate = Coordinates()
            for coordinate in ring:
                ring_coordinate.add(Vertex(coordinate))
                print('ring_coordinate', ring_coordinate.geometry_compatibility, 'polygon_coordinates', polygon_coordinates.geometry_compatibility, polygon_coordinates)
            polygon_coordinates.add(ring_coordinate)
            print('polygon_coordinates', polygon_coordinates.geometry_compatibility, polygon_coordinates)
        print()

        # Multi Point
        print('Point')
        multi_point_coordinates = Coordinates()
        for point in multipoint_coordinates_list:
            multi_point_coordinates.add(Vertex(point))
            print('multi_point_coordinates', multi_point_coordinates.geometry_compatibility, multi_point_coordinates)
        print()

        # MultiLinSstring
        print('MultiLineString')
        multi_linestring_coordinates = Coordinates()
        for linestring in multilinestring_coordinates_list:
            temp_linestring_coordinate = Coordinates()
            for vertex in linestring:
                temp_linestring_coordinate.add(Vertex(vertex))
                print('temp_linestring_coordinate', temp_linestring_coordinate.geometry_compatibility, 'multi_linestring_coordinates', multi_linestring_coordinates.geometry_compatibility, multi_linestring_coordinates)
            multi_linestring_coordinates.add(temp_linestring_coordinate)
            print('multi_linestring_coordinates', multi_linestring_coordinates.geometry_compatibility, multi_linestring_coordinates)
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
                    print('temp_ring_coordinate', multi_polygon_coordinates.geometry_compatibility, 'temp_polygon_coordinate', multi_polygon_coordinates.geometry_compatibility, 'multi_polygon_coordinates', multi_polygon_coordinates.geometry_compatibility, multi_polygon_coordinates)
                temp_polygon_coordinate.add(temp_ring_coordinate)
                print('temp_polygon_coordinate', multi_polygon_coordinates.geometry_compatibility, 'multi_polygon_coordinates', multi_polygon_coordinates.geometry_compatibility, multi_polygon_coordinates)
            multi_polygon_coordinates.add(temp_polygon_coordinate)
            print('multi_polygon_coordinates', multi_polygon_coordinates.geometry_compatibility, multi_polygon_coordinates)
        print()

        return point_coordinates, linestring_coordinates, polygon_coordinates, multi_point_coordinates, multi_linestring_coordinates, multi_polygon_coordinates

    check_bbox_and_vertex()
    point_coordinates, linestring_coordinates, polygon_coordinates, multi_point_coordinates, multi_linestring_coordinates, multi_polygon_coordinates = create_coordinates()
    scan_coordinates_obj(coordinates_obj=multi_polygon_coordinates)
    create_hole_polygon()


    point_a = Vertex([-10, -10])

    point_b = Vertex([0, 0])

    c = Coordinates()
    c.add(point_a)
    c.add(point_b)
    print(c.bbox)

    point_a[0] = 10
    print(point_a)
    print(c)
    print(c.bbox)  # --> ok because Vertex inside Coordinates is independent tat

    c[0][0] = 10
    print(c)
    print(c.bbox)  # --> bug because and update is done on Vertex object inside Coordinates. self._bbox of Coordinates
                   # must be re initialize

    print(c.geometry_compatibility)

