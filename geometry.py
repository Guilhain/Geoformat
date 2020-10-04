def coordinates_to_point(coordinates):
    """
    With geometry coordinates this function return each point individually in iterator

    :param coordinates: coordinates list
    :return: point coordinate
    """

    if isinstance(coordinates[0], (int, float)):
        yield coordinates
    else:
        for inner_coordinates in coordinates:
            for point in coordinates_to_point(inner_coordinates):
                yield point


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
    It's works with 2 to n-dimensional data.
    (x_min, y_min, n_min, x_max, y_max, n_max)

    """
    # if list is not empty
    if coordinates:
        # loop on each coordinates
        for i_pt, point in enumerate(coordinates_to_point(coordinates)):
            # create empty bbox at first iteration
            if i_pt == 0:
                bbox = [None] * (len(point) * 2)
            # loop on dimension of coordinate
            for i_coord, pt_coord in enumerate(point):
                # add data at first iteration
                if i_pt == 0:
                    bbox[i_coord] = pt_coord

                test_value_min_tuple = (bbox[i_coord], pt_coord)
                bbox[i_coord] = min(value for value in test_value_min_tuple if value is not None)
                test_value_max_tuple = (bbox[i_coord + len(point)], pt_coord)
                bbox[i_coord + len(point)] = max(value for value in test_value_max_tuple if value is not None)

        return tuple(bbox)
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
    def __init__(self, coordinates):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiPoint(Geometry):
    """
    MultiPoint object
    """
    def __init__(self, coordinates):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class LineString(Geometry):
    """
    LineString object
    """
    def __init__(self, coordinates):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiLineString(Geometry):
    """
    MultiLineString object
    """
    def __init__(self, coordinates):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class Polygon(Geometry):
    """
    Polygon object
    """
    def __init__(self, coordinates):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


class MultiPolygon(Geometry):
    """
    MultiPolygon object
    """
    def __init__(self, coordinates):
        Geometry.__init__(self, type=self.__class__.__name__, coordinates=coordinates)


if __name__ == '__main__':

    point_coordinates = [-115.81, 37.24]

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
    point_empty = Point(coordinates=point_coordinates)
    linestring_empty = LineString(coordinates=linestring_coordinates)
    polygon_empty = Polygon(coordinates=polygon_coordinates)
    multipoint_empty = MultiPoint(coordinates=multipoint_coordinates)
    multilinestring_empty = MultiLineString(coordinates=multilinestring_coordinates)
    multipolygon_empty = MultiPolygon(coordinates=multipolygon_coordinates)
    geometries_list_empty = [point_empty, linestring_empty, polygon_empty, multipoint_empty, multilinestring_empty, multipolygon_empty]
    geometry_collection_empty = GeometryCollection(geometries=geometries_list_empty)

    # add bbox
    print(geometry_collection.get_bbox())

    # verify that bbox is created in all geometries
    print(geometry_collection)
    print(geometry_collection_empty)

