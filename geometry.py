def coordinates_to_point(coordinates):
    """
    With geometry coordinates this function return each point individually in iterator
    :param coordinates
    :yield point coordinate
    """

    if isinstance(coordinates[0], (int, float)):
        yield list(coordinates)
    else:
        for inner_coordinates in coordinates:
            for point in coordinates_to_point(inner_coordinates):
                yield point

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

def coordinates_to_bbox_native_geoformat(coordinates):
    """
    This function return boundaries box (bbox) from geometry coordinates.
    It's works with 2 to n-dimensional data.
    (x_min, y_min, n_min, x_max, y_max, n_max)

    """
    # if list is not empty
    if coordinates:
        # loop on each coordinates
        bbox = None
        for i_pt, point in enumerate(coordinates_to_point(coordinates)):
            nb_coord = len(point)
            # create bbox structure
            if bbox is None:
                bbox = point * nb_coord
            else:
                # add min and max value of bbox for other coordinates
                for i_coord, coord in enumerate(point):
                    if coord < bbox[i_coord]:
                        bbox[i_coord] = coord
                    if coord > bbox[i_coord + nb_coord]:
                        bbox[i_coord + nb_coord] = coord

        return tuple(bbox)
    else:
        return ()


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
        self.bbox = None

    def get_bbox(self):
        if self.bbox:
            bbox = self.bbox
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

            self.bbox = bbox

        return bbox

    def __repr__(self):
        return str(self.__dict__)


class GeometryCollection(Geometry):
    """
    GeometryCollection object
    """
    def __init__(self, geometries=None):
        Geometry.__init__(self, self.__class__.__name__, geometries=geometries)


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


class Segment(tuple):
    """
    Link between two vertex
    """
    def _init__(self, start_vertex, end_vertex):
        self.start = start_vertex
        self.end = end_vertex

class Bbox(tuple):
    """
    Boundary box of a Geometry or Geometry Parameter
    """
    def __init__(self, bbox):
        (self.x_min, self.x_max, self.y_min, self.y_max) = bbox




if __name__ == '__main__':

    point_coordinates = [-115.81, 37.24]
    point_bbox = (-115.81, 37.24, -115.81, 37.24)
    linestring_coordinates = [[8.919, 44.4074], [8.923, 44.4075]]

    polygon_coordinates = [[[2.38, 57.322], [23.194, -20.28], [-120.43, 19.15], [2.38, 57.322]],
                           [[-5.21, 23.51], [15.21, -10.81], [-20.51, 1.51], [-5.21, 23.51]]]

    multipoint_coordinates = [[-155.52, 19.61], [-156.22, 20.74], [-157.97, 21.46]]

    multilinestring_coordinates = [[[3.75, 9.25], [-130.95, 1.52]], [[23.15, -34.25], [-1.35, -4.65], [3.45, 77.95]]]

    multipolygon_coordinates = [[[[3.78, 9.28], [-130.91, 1.52], [35.12, 72.234], [3.78, 9.28]]],
                                [[[23.18, -34.29], [-1.31, -4.61], [3.41, 77.91], [23.18, -34.29]]]]

    # create Geometries
    point = Point(coordinates=point_coordinates)
    linestring = LineString(coordinates=linestring_coordinates)
    polygon = Polygon(coordinates=polygon_coordinates)
    multipoint = MultiPoint(coordinates=multipoint_coordinates)
    multilinestring = MultiLineString(coordinates=multilinestring_coordinates)
    multipolygon = MultiPolygon(coordinates=multipolygon_coordinates)
    geometries_list = [point, linestring, polygon, multipoint, multilinestring, multipolygon]
    geometry_collection = GeometryCollection(geometries=geometries_list)

    # create empty Geometries
    point_empty = Point()
    linestring_empty = LineString()
    polygon_empty = Polygon()
    multipoint_empty = MultiPoint()
    multilinestring_empty = MultiLineString()
    multipolygon_empty = MultiPolygon()
    geometries_list_empty = [point_empty, linestring_empty, polygon_empty, multipoint_empty, multilinestring_empty, multipolygon_empty]
    geometry_collection_empty = GeometryCollection(geometries=geometries_list_empty)


    pt_vertex = Vertex(x=point_coordinates[0], y=point_coordinates[1])
    print('pt_vertex', pt_vertex)
    print('point', point)
    print(point_bbox)
    point_bbox_ = Bbox(point_bbox)
    print(point_bbox_)
    print('ici', point_bbox_[0], point_bbox_.x_max)
    print(geometry_collection)
    print(geometry_collection_empty)

    # # add bbox
    # print(geometry_collection.get_bbox())
    #
    # # verify that bbox is created in all geometries
    # print(geometry_collection)
    # print(geometry_collection_empty)
    #

    POINT = {"type": "Point", "coordinates": point_coordinates}
    POINT_EMPTY = {"type": "Point", "coordinates": []}
    MULTIPOINT = {"type": "MultiPoint", "coordinates": multipoint_coordinates}
    MULTIPOINT_EMPTY = {"type": "MultiPoint", "coordinates": []}
    LINESTRING = {"type": "LineString", "coordinates": linestring_coordinates}
    LINESTRING_EMPTY = {"type": "LineString", "coordinates": []}
    MULTILINESTRING = {"type": "MultiLineString", "coordinates": multilinestring_coordinates}
    MULTILINESTRING_EMPTY = {"type": "MultiLineString", "coordinates": []}
    POLYGON = {"type": "Polygon", "coordinates": polygon_coordinates}
    POLYGON_EMPTY = {"type": "Polygon", "coordinates": []}
    MULTIPOLYGON = {"type": "MultiPolygon", "coordinates": multipolygon_coordinates}
    MULTIPOLYGON_EMPTY = {"type": "MultiPolygon", "coordinates": []}
    GEOMETRYCOLLECTION = {"type": "GeometryCollection",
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
    GEOMETRYCOLLECTION_EMPTY = {"type": "GeometryCollection", "geometries": []}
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


    geometries_list = [POINT, POINT_EMPTY, MULTIPOINT, MULTIPOINT_EMPTY, LINESTRING, LINESTRING_EMPTY, MULTILINESTRING,
                       MULTILINESTRING_EMPTY, POLYGON, POLYGON_EMPTY, MULTIPOLYGON, MULTIPOLYGON_EMPTY]
    import time

    iteration = 1000000

    now = time.time()
    for i in range(iteration):
        for geometry in geometries_list:
            coordinates_to_bbox_native_geoformat(geometry['coordinates'])
    print('coordinates_to_bbox', time.time() - now)

    now = time.time()
    for i in range(iteration):
        for geometry in geometries_list:
            coordinates_to_bbox(geometry['coordinates'])
    print('coordinates_to_bbox_2', time.time() - now)
