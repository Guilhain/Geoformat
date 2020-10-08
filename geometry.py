import copy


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

        multi_coordinates = geometry['coordinates']
        for coordinates in multi_coordinates:
            output_geometry = copy.deepcopy(single_geometry.update_coordinates(coordinates))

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

    geometry_type = geometry.type
    # if input geometry is not an geometry collection
    if geometry_type == 'GeometryCollection':
        geometry_in_collection = copy.deepcopy(geometry)
        if geometry_type_filter and geometry_type not in geometry_type_filter:
            geometry_collection = GeometryCollection
        else:
            geometry_collection = GeometryCollection(geometry_in_collection)

    # if input geometry is a geometry collection
    else:
        # if geometry is not empty
        if geometry.geometries:
            geometry_list = [None] * geometry.geometries_count()
            del_idx = []
            for i_geom, geometry in enumerate(geometry['geometries']):
                geometry_in_collection = copy.deepcopy(geometry)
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
    (vertex_a, vertex_b) = segment
    if distance_type.upper() == 'EUCLIDEAN':
        return euclidean_distance(vertex_a, vertex_b)
    elif distance_type.upper() == 'MANHATTAN':
        return manhattan_distance(vertex_a, vertex_b)
    else:
        print('type of distance : {distance_type} does not exists'.format(distance_type=distance_type))


def geometry_length(geometry, distance_type='EUCLIDEAN'):


    # initialize return
    length = 0

    # transform function to geometry collection
    geometry = geometry_to_geometry_collection(geometry)
    # if geometry is not empty
    if geometry:
        for geometry_in_collection in geometry.geometries:
            # if geometry is not a point or MultiPoint (they are no dimension then no length)
            if 'Point' not in geometry.type:
                # loop over part
                for geometry_part in multi_geometry_to_single_geometry(geometry_in_collection):
                    coordinates_list = geometry_part.coordinates()
                    # if there is coordinates
                    if coordinates_list:
                        # transform coordinates_list to segment and calculate segment lenght
                        for segment in coordinates_to_segment(coordinates_list):
                            # add distance to
                            length += segment_length(segment, distance_type=distance_type)

        return length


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

        self.reset_variable()

    def bbox(self):
        if self.geometry_bbox:
            bbox = self.geometry_bbox
        else:
            if self.type == "GeometryCollection":
                bbox = ()
                for geometry in self.geometries:
                    if bbox:
                        bbox = bbox_union(geometry.get_bbox(), bbox)
                    else:
                        bbox = geometry.get_bbox()
            else:
                bbox = coordinates_to_bbox(self.coordinates)

            self.geometry_bbox = bbox

        return bbox


    def update_coordinates(self, coordinates):
        self.reset_variable()
        self.coordinates = coordinates


    def reset_variable(self):
        """
        When a geometries is created or updated we reset variable that depend of coordinates
        """
        self.geometry_bbox = None


    def __repr__(self):
        return str(self.__dict__)


class GeometryCollection(Geometry):
    """
    GeometryCollection object
    """
    def __init__(self, geometries=None):
        Geometry.__init__(self, self.__class__.__name__, geometries=geometries)
        self.geometries_count = None

    def add_geometry(self, geometry):
        # add geometry
        self.geometries.append(geometry)
        # reset bbox variable if exists
        self.geometry_bbox = None
        self.geometries_count = None

    def geometries_count(self):
        if self.geometries_count:
            geometries_count = self.geometries_count
        else:
            geometries_count = len(self.geometries)
            self.geometries_count = geometries_count

        return geometries_count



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
        self.geometry_length = None

    def length(self):
        """

        """
        if self.geometry_length:
            return self.geometry_length
        else:
            pass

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

    MultiPoint_coordinates = [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]

    MultiLineString_coordinates = [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]

    MultiPolygon_coordinates = [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
                                [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]

    # create Geometries
    point = Point(coordinates=point_coordinates)
    linestring = LineString(coordinates=linestring_coordinates)
    polygon = Polygon(coordinates=polygon_coordinates)
    MultiPoint = MultiPoint(coordinates=MultiPoint_coordinates)
    MultiLineString = MultiLineString(coordinates=MultiLineString_coordinates)
    MultiPolygon = MultiPolygon(coordinates=MultiPolygon_coordinates)
    geometries_list = [point, linestring, polygon, MultiPoint, MultiLineString, MultiPolygon]
    geometry_collection = GeometryCollection(geometries=geometries_list)

    # create empty Geometries
    point_empty = Point()
    linestring_empty = LineString()
    polygon_empty = Polygon()
    MultiPoint_empty = MultiPoint()
    MultiLineString_empty = MultiLineString()
    MultiPolygon_empty = MultiPolygon()
    geometries_list_empty = [point_empty, linestring_empty, polygon_empty, MultiPoint_empty, MultiLineString_empty, MultiPolygon_empty]
    geometry_collection_empty = GeometryCollection(geometries=geometries_list_empty)




    POINT = {"type": "Point", "coordinates": point_coordinates}
    POINT_EMPTY = {"type": "Point", "coordinates": []}
    MultiPoint = {"type": "MultiPoint", "coordinates": MultiPoint_coordinates}
    MultiPoint_EMPTY = {"type": "MultiPoint", "coordinates": []}
    LINESTRING = {"type": "LineString", "coordinates": linestring_coordinates}
    LINESTRING_EMPTY = {"type": "LineString", "coordinates": []}
    MultiLineString = {"type": "MultiLineString", "coordinates": MultiLineString_coordinates}
    MultiLineString_EMPTY = {"type": "MultiLineString", "coordinates": []}
    POLYGON = {"type": "Polygon", "coordinates": polygon_coordinates}
    POLYGON_EMPTY = {"type": "Polygon", "coordinates": []}
    MultiPolygon = {"type": "MultiPolygon", "coordinates": MultiPolygon_coordinates}
    MultiPolygon_EMPTY = {"type": "MultiPolygon", "coordinates": []}
    GeometryCollection = {"type": "GeometryCollection",
                          "geometries": [{"type": "Point", "coordinates": [-115.81, 37.24]},
                                         {"type": "LineString", "coordinates": [[8.919, 44.4074], [8.923, 44.4075]]},
                                         {"type": "Polygon", "coordinates": [
                                             [[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                                             [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]},
                                         {"type": "MultiPoint",
                                          "coordinates": [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]},
                                         {"type": "MultiLineString", "coordinates": [[[3.75, 9.25], [-130.95, 1.52]],
                                                                                     [[23.15, -34.25], [-1.35, -4.65],
                                                                                      [3.45, 77.95]]]},
                                         {"type": "MultiPolygon", "coordinates": [
                                             [[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
                                             [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]}]}
    GeometryCollection_EMPTY = {"type": "GeometryCollection", "geometries": []}
    GEOMETRY_COLLECTION_WITH_EMPTY_GEOMETRIES = {"type": "GeometryCollection",
                                                 "geometries": [{"type": "Point", "coordinates": []},
                                                                {"type": "LineString",
                                                                 "coordinates": [[8.919, 44.4074], [8.923, 44.4075]]},
                                                                {"type": "Polygon", "coordinates": [
                                                                    [[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15],
                                                                     [2.38, 57.322]],
                                                                    [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51],
                                                                     [-5.21, 23.51]]]},
                                                                {"type": "MultiPoint", "coordinates": []},
                                                                {"type": "MultiLineString",
                                                                 "coordinates": [[[3.75, 9.25], [-130.95, 1.52]],
                                                                                 [[23.15, -34.25], [-1.35, -4.65],
                                                                                  [3.45, 77.95]]]},
                                                                {"type": "MultiPolygon", "coordinates": []}]}


    geometries_list = [POINT, POINT_EMPTY, MultiPoint, MultiPoint_EMPTY, LINESTRING, LINESTRING_EMPTY, MultiLineString,
                       MultiLineString_EMPTY, POLYGON, POLYGON_EMPTY, MultiPolygon, MultiPolygon_EMPTY]


    pt_vertex = Vertex(x=point_coordinates[0], y=point_coordinates[1])


    vertex_a_1 = Vertex(0, 0)
    vertex_a_2 = Vertex(0, 1)
    segment_a = Segment(vertex_a_1, vertex_a_2)
    print(segment_a)

    print("coordinates_to_vertex", list(coordinates_to_vertex(linestring_coordinates)))
    print("coordinates_to_segment", list(coordinates_to_segment(linestring_coordinates)))

    geom_coll = GeometryCollection()
    print(geom_coll)
    geom_coll.add_geometry(Point)
    print(geom_coll)
