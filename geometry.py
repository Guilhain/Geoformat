import copy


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
                for geometry_part in multi_geometry_to_single_geometry(geometry, bbox=False):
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

    l = [(ring_coordinates[i + 1][0] - ring_coordinates[i][0]) * (
            ring_coordinates[i + 1][1] + ring_coordinates[i][1]) for i in range(nb_edge)]

    if absolute_value:
        return abs(sum(l) / 2)
    else:
        return sum(l) / 2


def multi_geometry_to_single_geometry(geometry):
    """
    Iterator in given geometry and send single geometry (Point, LineString, Polygon) if geometry is a multigeometry.
    Works with GeometryCollection
    """

    if geometry.type == 'GeometryCollection':
        for inside_geometry in geometry.geometries:
            for single_geom in multi_geometry_to_single_geometry(inside_geometry):
                yield single_geom

    elif geometry.type in {'MultiPoint', 'MultiLineString', 'MultiPolygon'}:
        if geometry.type == 'MultiPoint':
            single_geometry = Point()
        elif geometry.type == 'MultiLineString':
            single_geometry = LineString()
        else:
            single_geometry = Polygon()

        multi_coordinates = geometry.coordinates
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
    if geometry.type != 'GeometryCollection':
        geometry_in_collection = copy.deepcopy(geometry)
        if geometry_type_filter and geometry.type not in geometry_type_filter:
            geometry_collection = GeometryCollection
        else:
            geometry_collection = GeometryCollection([geometry_in_collection])

    # if input geometry is a geometry collection
    else:
        # if geometry is not empty
        if geometry.geometries:
            geometry_list = [None] * geometry.geometries_count()
            del_idx = []
            for i_geom, geometry_in_collection in enumerate(geometry.geometries):
                geometry_in_collection = copy.deepcopy(geometry_in_collection)
                write_geometry = True
                if geometry_type_filter:
                    if geometry.type not in geometry_type_filter:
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
    if bbox_a and bbox_b:
        (x_min_a, y_min_a, x_max_a, y_max_a) = bbox_a
        (x_min_b, y_min_b, x_max_b, y_max_b) = bbox_b

        bbox = min(x_min_a, x_min_b), min(y_min_a, y_min_b), max(x_max_a, x_max_b), max(y_max_a, y_max_b)
    elif bbox_a and not bbox_b:
        bbox = bbox_a
    elif bbox_b and not bbox_a:
        bbox = bbox_b
    elif not bbox_a and not bbox_b:
        bbox = ()
    else:
        bbox = None

    return bbox


def coordinates_to_bbox(coordinates):
    """
    This function return boundaries box (bbox) from geometry coordinates.
    (x_min, y_min, n_min, x_max, y_max, n_max)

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
    else:
        return ()


class Geometry:
    """
    Super class of geometry
    """
    def __init__(self, type, coordinates=None, geometries=None):
        self.type = type

        if self.type != 'GeometryCollection':
            self.coordinates = coordinates or []
        else:
            self.geometries = geometries or []

        self.reset_variable_list = []
        self.geometry_bbox = None
        self.reset_variable_list.append('geometry_bbox')
        self.geometry_length = None
        self.reset_variable_list.append('geometry_length')
        self.geometry_area = None
        self.reset_variable_list.append('geometry_area')

    def bbox(self):
        if self.geometry_bbox:
            bbox = self.geometry_bbox
        else:
            if self.type == "GeometryCollection":
                bbox = ()
                for geometry in self.geometries:
                    if bbox:
                        bbox = bbox_union(geometry.bbox(), bbox)
                    else:
                        bbox = geometry.bbox()
            else:
                bbox = coordinates_to_bbox(self.coordinates)

            self.geometry_bbox = bbox

        return bbox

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
                if geometry.geometries:
                    for geometry_in_collection in geometry.geometries:
                        # if geometry is not a point or MultiPoint (they are no dimension then no length)
                        if 'Point' not in geometry.type:
                            # loop over part
                            for geometry_part in multi_geometry_to_single_geometry(geometry_in_collection):
                                coordinates_list = geometry_part.coordinates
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

    def area(self):

        # initialize return
        area = 0

        # transform function to geometry collection
        geometry = geometry_to_geometry_collection(self)
        # if geometry is not empty
        if geometry:
            for geometry_in_collection in geometry.geometries:
                # if geometry_in_collection is not a point or multilinestring (they are no dimension then no length)
                if "Polygon" in geometry_in_collection.type:
                    # loop over part
                    for geometry_part in multi_geometry_to_single_geometry(geometry_in_collection):
                        coordinates_list = geometry_part.coordinates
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

    def update_coordinates(self, coordinates):
        # add coordinates
        self.coordinates = coordinates
        # reset variable
        self.reset_variable(self.reset_variable_list)

    def reset_variable(self, reset_variable_list):
        """
        When a geometries is created or updated we reset variable that depend of coordinates
        """

        for variable in reset_variable_list:
            self.__dict__[variable] = None

    def __repr__(self):
        return str(self.__dict__)


class GeometryCollection(Geometry):
    """
    GeometryCollection object
    """
    def __init__(self, geometries=None):
        Geometry.__init__(self, self.__class__.__name__, geometries=geometries)
        self.geometries_count_in_collection = None

    def add_geometry(self, geometry):
        # add geometry
        self.geometries.append(geometry)
        # reset variable
        self.reset_variable()

    def geometries_count(self):
        if self.geometries_count_in_collection:
            geometries_count_in_collection = self.geometries_count_in_collection
        else:
            geometries_count_in_collection = len(self.geometries)
            self.geometries_count_in_collection = geometries_count_in_collection

        return geometries_count_in_collection


class Point(Geometry):
    """
    Point object
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiPoint(Geometry):
    """
    MultiPoint object
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class LineString(Geometry):
    """
    LineString object
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiLineString(Geometry):
    """
    MultiLineString object
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class Polygon(Geometry):
    """
    Polygon object
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiPolygon(Geometry):
    """
    MultiPolygon object
    """
    def __init__(self, coordinates=None):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class Vertex():
    """
    Simple coordinates
    """
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return '({}, {})'.format(self.x, self.y)


class Segment():
    """
    Link between two vertex
    """
    def __init__(self, start_vertex, end_vertex):
        self.start = start_vertex
        self.end = end_vertex

    def __repr__(self):
        return '({}, {})'.format(self.start, self.end )


class Bbox(tuple):
    """
    Boundary box of a Geometry or Geometry Parameter
    """
    def __init__(self, bbox):
        (self.x_min, self.x_max, self.y_min, self.y_max) = bbox




if __name__ == '__main__':

    point_coordinates = [-115.81, 37.24]
    vertex_bbox = (-115.81, 37.24, -115.81, 37.24)
    linestring_coordinates = [[8.919, 44.4074], [8.923, 44.4075]]

    polygon_coordinates = [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                           [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]

    multilinestring_coordinates = [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]

    multilinestring_coordinates = [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]

    multipolygon_coordinates = [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
                                [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]

    # create Geometries
    point = Point(coordinates=point_coordinates)
    linestring = LineString(coordinates=linestring_coordinates)
    polygon = Polygon(coordinates=polygon_coordinates)
    multilinestring = MultiPoint(coordinates=multilinestring_coordinates)
    multilinestring = MultiLineString(coordinates=multilinestring_coordinates)
    multipolygon = MultiPolygon(coordinates=multipolygon_coordinates)
    geometries_list = [point, linestring, polygon, multilinestring, multilinestring, multipolygon]
    geometry_collection = GeometryCollection(geometries=geometries_list)

    # create empty Geometries
    point_empty = Point()
    linestring_empty = LineString()
    polygon_empty = Polygon()
    multilinestring_empty = MultiPoint()
    multilinestring_empty = MultiLineString()
    multipolygon_empty = MultiPolygon()
    geometries_list_empty = [point_empty, linestring_empty, polygon_empty, multilinestring_empty, multilinestring_empty, multipolygon_empty]
    geometry_collection_empty = GeometryCollection(geometries=geometries_list_empty)

    pt_vertex = Vertex(x=point_coordinates[0], y=point_coordinates[1])

    vertex_a_1 = Vertex(0, 0)
    vertex_a_2 = Vertex(0, 1)
    segment_a = Segment(vertex_a_1, vertex_a_2)

    point = Point(point_coordinates)
    print('0', point)
    point.bbox()
    point.length()
    point.area()
    print('1', point)
    point.update_coordinates(point_coordinates)
    print('2', point)
    point.bbox()
    point.length()
    point.area()
    print('3', point)
    point.update_coordinates([])
    print('4', point)
    print()
    linestring = LineString(linestring_coordinates)
    print('0', linestring)
    linestring.bbox()
    linestring.length()
    linestring.area()
    print('1', linestring)
    linestring.update_coordinates(linestring_coordinates)
    print('2', linestring)
    linestring.bbox()
    linestring.length()
    linestring.area()
    print('3', linestring)
    linestring.update_coordinates([])
    print('4', linestring)
    print()
    polygon = Polygon(polygon_coordinates)
    print('0', polygon)
    polygon.bbox()
    polygon.length()
    polygon.area()
    print('1', polygon)
    polygon.update_coordinates(polygon_coordinates)
    print('2', polygon)
    polygon.bbox()
    polygon.length()
    polygon.area()
    print('3', polygon)
    polygon.update_coordinates([])
    print('4', polygon)
    print()
    multilinestring = MultiPoint(multilinestring_coordinates)
    print('0', multilinestring)
    multilinestring.bbox()
    multilinestring.length()
    multilinestring.area()
    print('1', multilinestring)
    multilinestring.update_coordinates(multilinestring_coordinates)
    print('2', multilinestring)
    multilinestring.bbox()
    multilinestring.length()
    multilinestring.area()
    print('3', multilinestring)
    multilinestring.update_coordinates([])
    print('4', multilinestring)
    print()
    multilinestring = MultiLineString(multilinestring_coordinates)
    print('0', multilinestring)
    multilinestring.bbox()
    multilinestring.length()
    multilinestring.area()
    print('1', multilinestring)
    multilinestring.update_coordinates(multilinestring_coordinates)
    print('2', multilinestring)
    multilinestring.bbox()
    multilinestring.length()
    multilinestring.area()
    print('3', multilinestring)
    multilinestring.update_coordinates([])
    print('4', multilinestring)
    print()
    multipolygon = MultiPolygon(multipolygon_coordinates)
    print('0', multipolygon)
    multipolygon.bbox()
    multipolygon.length()
    multipolygon.area()
    print('1', multipolygon)
    multipolygon.update_coordinates(multipolygon_coordinates)
    print('2', multipolygon)
    multipolygon.bbox()
    multipolygon.length()
    multipolygon.area()
    print('3', multipolygon)
    multipolygon.update_coordinates([])
    print('4', multipolygon)
    print()
    geometry_collection = GeometryCollection(geometries_list)
    print('0', geometry_collection)
    geometry_collection.bbox()
    geometry_collection.length()
    geometry_collection.area()
    print('1', geometry_collection)
    geometry_collection.update_coordinates(geometries_list)
    print('2', geometry_collection)
    geometry_collection.bbox()
    geometry_collection.length()
    geometry_collection.area()
    print('3', geometry_collection)
    geometry_collection.update_coordinates([])
    print('4', geometry_collection)
    print()
    geometry_collection_empty = GeometryCollection(geometries_list_empty)
    print('0', geometry_collection_empty)
    geometry_collection_empty.bbox()
    geometry_collection_empty.length()
    geometry_collection_empty.area()
    print('1', geometry_collection_empty)
    geometry_collection_empty.update_coordinates(geometries_list_empty)
    print('2', geometry_collection_empty)
    geometry_collection_empty.bbox()
    geometry_collection_empty.length()
    geometry_collection_empty.area()
    print('3', geometry_collection_empty)
    geometry_collection_empty.update_coordinates([])
    print('4', geometry_collection_empty)